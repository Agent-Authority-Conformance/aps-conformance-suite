// Sanitised copy for the lab candidate scelto-poppy-128-woo-runs. Local paths to Scelto's private
// source are replaced with <SCELTO_SRC>; the throwaway local WooCommerce key, secret and helper token
// were read from two local files that are not published. This harness imports Scelto's private order
// code and cannot run without it. It is published to show the procedure, not as a runnable verifier.
/**
 * The paid path of Scelto's create_order (Scelto's order module + poppy-payments.server.ts, branch
 * fix-poppy-paid-unknown) against a real local WooCommerce test store (WordPress Playground, port 9400): what happens
 * to the shopper's payment when creating the order fails after the charge. TEST PAYMENTS ONLY: the Payment Provider
 * (its keys and signed mandate) and the processor (charge / void / refund, idempotent per key) are in-memory test
 * doubles; no real card, processor or money is involved. Order-creation faults are simulated by wrapping the global
 * fetch the store client uses: "timeout" (WooCommerce makes the order, the answer is held past the client's 20 s
 * timeout), "lost" (made, answer dropped), "5xx" (not forwarded: a 502 with no order), "4xx" (not forwarded: a 400 with
 * no order), "4xx_after_save" (made, then answered 400, as a set_paid failure after the save would), and the order
 * list (the lookup) being down. Later asks pass a clock past SETTLE_MS instead of waiting. The operations table and the
 * payments ledger are in memory. Nothing touches production.
 */
import { generateKeyPairSync, sign } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { it, vi } from "vitest";

const SRC = "<SCELTO_SRC>/app";
const SITE = "http://store.test";
const env = Object.fromEntries(readFileSync(new URL("./.wc", import.meta.url), "utf8").trim().split("\n").map((l) => l.split("=") as [string, string]));
process.env.DEV_LOCAL_STORES = "1";
process.env.POPPY_OUTCOME_CACHE_MS = "0";

const db = vi.hoisted(() => ({ ops: new Map<string, Record<string, unknown>>() }));
vi.mock("<SCELTO_SRC>/app/<db module>", () => ({
  default: {
    poppyOperation: {
      findMany: async ({ where }: any) => [...db.ops.values()].filter((o) => o.id === where.OR[0].id || String(o.id).startsWith(where.OR[1].id.startsWith)).map((o) => ({ id: o.id, status: o.status })),
      findUnique: async ({ where }: any) => (db.ops.get(where.id) ? { ...db.ops.get(where.id) } : null),
      upsert: async ({ where, create, update }: any) => {
        const e = db.ops.get(where.id);
        db.ops.set(where.id, e ? { ...e, ...update } : { status: "proposed", ...create });
      },
      updateMany: async ({ where, data }: any) => {
        if (typeof where.id === "object") {
          const hit = [...db.ops.values()].filter((o) => o.id !== where.id.not && o.status === where.status && o.store === where.store && o.client === where.client && o.user === where.user && (o.terms as any).handle === where.terms?.equals);
          hit.forEach((o) => Object.assign(o, data));
          return { count: hit.length };
        }
        const e = db.ops.get(where.id);
        if (!e || (typeof where.status === "object" ? !where.status.in.includes(e.status) : e.status !== where.status)) return { count: 0 };
        Object.assign(e, data);
        return { count: 1 };
      },
      update: async ({ where, data }: any) => Object.assign(db.ops.get(where.id)!, data),
    },
  },
}));
vi.mock("<SCELTO_SRC>/app/<secrets module>", () => ({ decryptJson: () => ({ consumerKey: env.WC_KEY, consumerSecret: env.WC_SECRET }) }));

// Fault injection on the store client's order creation (POST /orders) and order list (GET /orders); the harness's own client keeps the real fetch.
const realFetch = globalThis.fetch;
type Fault = null | "timeout" | "lost" | "5xx" | "4xx" | "4xx_after_save";
let fault: Fault = null;
let listDown = false;
globalThis.fetch = (async (input: any, init?: any) => {
  const u = String(input instanceof URL ? input.href : input?.url ?? input);
  const isOrders = /\/wp-json\/wc\/v3\/orders(\?|$)/.test(u);
  const method = init?.method ?? "GET";
  if (isOrders && method === "GET" && listDown) throw new TypeError("fetch failed (simulated: order list unreachable)");
  if (fault && isOrders && method === "POST") {
    const mode = fault;
    fault = null;
    if (mode === "5xx") return new Response(JSON.stringify({ code: "simulated", message: "Bad gateway (simulated, not forwarded)" }), { status: 502, headers: { "content-type": "application/json" } });
    if (mode === "4xx") return new Response(JSON.stringify({ code: "woocommerce_rest_invalid", message: "Refused (simulated, not forwarded)" }), { status: 400, headers: { "content-type": "application/json" } });
    const { signal, ...rest } = init ?? {};
    const res = await realFetch(input, rest); // WooCommerce receives and performs it
    await res.text();
    if (mode === "4xx_after_save") return new Response(JSON.stringify({ code: "woocommerce_rest_cannot_pay", message: "Refused after save (simulated)" }), { status: 400, headers: { "content-type": "application/json" } });
    if (mode === "lost") throw new TypeError("fetch failed (simulated: response lost after the store processed the request)");
    await new Promise<void>((_, rej) => signal?.addEventListener("abort", () => rej(signal.reason ?? new Error("aborted"))));
  }
  return realFetch(input, init);
}) as typeof fetch;

const { create_order, SETTLE_MS } = await import(`${SRC}/<order module>`);
const P = await import(`${SRC}/lib/poppy-payments.server.ts`);
const { wooClient } = await import(`${SRC}/lib/Scelto's WooCommerce client`);
const woo = wooClient(SITE, { consumerKey: env.WC_KEY, consumerSecret: env.WC_SECRET }, realFetch);

const ZONES = [{ countries: ["US"], rates: [{ price: 4.9, min: null, max: null, name: "Economy (5–8 business days)" }], currency: "USD" }];
const catalog = {
  shop: async () => ({ name: "Test Store", currency: "USD", url: SITE }),
  search: async () => [],
  policies: async () => [],
  product: async (handle: string) => {
    const r = await woo.call<any[]>("/wp-json/wc/v3/products", { params: { slug: handle, per_page: 1 } });
    const p = r.data[0];
    if (!p) return null;
    const variants =
      p.type === "variable"
        ? (await woo.call<any[]>(`/wp-json/wc/v3/products/${p.id}/variations`, { params: { per_page: 20 } })).data.map((v) => ({ id: String(v.id), title: v.attributes.map((a: any) => a.option).join(" / "), price: v.price, compareAt: null, available: v.stock_status === "instock" }))
        : [{ id: String(p.id), title: "Default Title", price: p.price, compareAt: null, available: p.stock_status === "instock" }];
    return { handle: p.slug, title: p.name, url: p.permalink, currency: "USD", price: p.price, available: true, description: "", options: [], images: [], variants } as any;
  },
} as any;

const STORE = { key: "woo:store.test", domain: "store.test", apiBase: `${SITE}/wp-json/wc/v3`, credentials: "local" };
const CLIENT = "https://personal-agent.test/agent.json";
const HANDLE = "test-scarf";
let productId = 0;

// ---- Test Payment Provider (keys served from its poppy.json) and test processor: no real money.
const provider = generateKeyPairSync("ec", { namedCurve: "P-256" });
const b64 = (o: object) => Buffer.from(JSON.stringify(o)).toString("base64url");
const jws = (header: object, payload: object) => {
  const signed = `${b64(header)}.${b64(payload)}`;
  return `${signed}.${sign("sha256", Buffer.from(signed), { key: provider.privateKey, dsaEncoding: "ieee-p1363" }).toString("base64url")}`;
};
const docs: Record<string, unknown> = {
  "https://pay.test/.well-known/poppy.json": { protocol_version: "1.0", extensions: { [P.PAYMENTS_EXT]: { version: "1", role: "provider", attestation_jwks_uri: "https://pay.test/.well-known/payments-jwks.json" } } },
  "https://pay.test/.well-known/payments-jwks.json": { keys: [{ ...provider.publicKey.export({ format: "jwk" }), kid: "pk1" }] },
};
const fetcher = (async (u: URL | string) => new Response(docs[String(u)] ? JSON.stringify(docs[String(u)]) : "nope", { status: docs[String(u)] ? 200 : 404 })) as unknown as typeof fetch;

function testProcessor(mode: "captured" | "authorised") {
  const rail = new Map<string, any>();
  const p = {
    charges: 0,
    voids: [] as string[],
    refunds: [] as string[],
    async charge(r: { key: string }) {
      p.charges++;
      if (rail.has(r.key)) return rail.get(r.key);
      const res = { status: mode, rail_reference: `test_ch_${rail.size + 1}` };
      rail.set(r.key, res);
      return res;
    },
    async lookup(key: string) {
      return rail.get(key) ?? null;
    },
    async void(ref: string) {
      p.voids.push(ref);
    },
    async refund(ref: string) {
      p.refunds.push(ref);
    },
  };
  return p;
}
function memoryLedger() {
  const rows = new Map<string, any>();
  const closed = ["declined", "voided", "refunded"];
  return {
    rows,
    byOperation: async (store: string, op: string) => rows.get(P.slotId(store, op)) ?? null,
    byCredential: async (prov: string, cred: string) => [...rows.values()].find((r) => r.provider === prov && r.credentialId === cred) ?? null,
    claim: async (r: any) => {
      const e = rows.get(r.id);
      if (e && !closed.includes(e.status)) return false;
      rows.set(r.id, { ...r });
      return true;
    },
    update: async (id: string, patch: any) => void Object.assign(rows.get(id)!, patch),
    unresolved: async () => [...rows.values()].filter((r) => r.status === "processing" || r.status === "pending"),
  };
}

let credSeq = 0;
function testPayment(op: any, now: number) {
  const cred = `test_pc_${Date.now()}_${++credSeq}`;
  const amount = { amount: op.terms.total, currency: op.terms.currency };
  const claims = { iss: "https://pay.test", sub: "pairwise_test", aud: STORE.domain, client_id: CLIENT, operation_id: op.operation_id, revision: op.revision, operation_hash: P.operationHash(op), amount, credential_id: cred, basis: "user_presence", mandate_id: null, iat: Math.floor(now / 1000) - 60, exp: Math.floor(now / 1000) + 1800 };
  return {
    credential_id: cred,
    method: "card_network_token",
    payload: { token: "test_tok", cryptogram: "test_cry" },
    bound_to: { payee_domain: STORE.domain, operation_id: op.operation_id, revision: op.revision, amount },
    expires_at: new Date(now + 40 * 60_000).toISOString(),
    mandate: jws({ alg: "ES256", typ: "JWT", kid: "pk1" }, claims),
  };
}

const results: any = {
  run: "Scelto paid create_order: order creation failing after the charge, against a local WooCommerce store",
  code: "Scelto production order code, working tree committed as b99906a about two minutes after this run started",
  simulation: "TEST PAYMENTS ONLY (in-memory test provider + processor, no real money); order-creation faults simulated by wrapping fetch; later asks use a clock past SETTLE_MS",
  settle_ms: SETTLE_MS,
  started_at: new Date().toISOString(),
  cases: [] as any[],
};

async function wooOrdersForOp(op: string) {
  const r = await woo.call<any[]>("/wp-json/wc/v3/orders", { params: { per_page: 100 } });
  return r.data.filter((o) => o.meta_data?.some((m: any) => m.key === "_scelto_operation" && String(m.value) === op)).map((o) => ({ id: o.id, status: o.status, total: o.total, transaction_id: o.transaction_id, date_paid: o.date_paid }));
}
const summarize = (res: any) => {
  const sc = res?.structuredContent ?? {};
  return { isError: !!res?.isError, text: res?.content?.[0]?.text, error: sc.error, order: sc.order, outcome: sc.outcome, payment: sc.payment ? { status: sc.payment.status, action_status: sc.payment.action_status, rail_reference: sc.payment.rail_reference, remedy: sc.payment.remedy } : undefined };
};

/** One shopper: proposes, then approves and pays with `f` on the order's creation; `ask` sends the same approval (and payment) later. */
async function shopper(user: string, mode: "captured" | "authorised" = "captured") {
  const processor = testProcessor(mode);
  const ledger = memoryLedger();
  const rt = P.paymentsRuntime(STORE.key, { env: { POPPY_PAYMENTS: STORE.key, POPPY_PAYMENT_PROVIDERS: "pay.test" }, processor: processor as any, ledger: ledger as any, fetcher, publicOnly: false })!;
  const who = { store: STORE, client: CLIENT, user, sid: `sid-${user}` };
  const t0 = Date.now();
  const proposal: any = await create_order({ handle: HANDLE, country: "US", quantity: 1 }, null, who, catalog, ZONES as any, t0);
  const op = proposal.structuredContent.operation;
  const approval = { operation_id: op.operation_id, revision: op.revision };
  const pmt = testPayment(op, t0);
  const ask = (at: number, withPayment = true) => create_order({ handle: HANDLE, country: "US", quantity: 1 }, approval, who, catalog, ZONES as any, at, { payment: withPayment ? pmt : null, rt }) as Promise<any>;
  return { op: op.operation_id as string, t0, ask, processor, ledger };
}

function caseLog(id: string, expectation: string) {
  const c: any = { id, expectation, steps: [] as any[] };
  results.cases.push(c);
  return {
    c,
    async step(what: string, res: any, s: Awaited<ReturnType<typeof shopper>>) {
      c.steps.push({
        seq: c.steps.length + 1,
        step: what,
        store_answer: res ? summarize(res) : null,
        operation_status: db.ops.get(s.op)?.status,
        payment_record: (() => {
          const r = [...s.ledger.rows.values()][0];
          return r ? { status: r.status, action_status: r.actionStatus, rail_reference: r.railReference, order_ref: r.orderRef } : null;
        })(),
        processor: { charges: s.processor.charges, refunds: [...s.processor.refunds], voids: [...s.processor.voids] },
        woo_orders_for_operation: await wooOrdersForOp(s.op),
      });
    },
    check(name: string, ok: boolean) {
      (c.checks ??= []).push({ name, ok });
    },
  };
}
const T = (id: string, expectation: string, fn: (L: ReturnType<typeof caseLog>) => Promise<void>) =>
  it(id, async () => {
    const L = caseLog(id, expectation);
    try {
      await fn(L);
    } catch (e) {
      L.c.error = String((e as Error).stack ?? e).slice(0, 800);
    } finally {
      fault = null;
      listDown = false;
    }
  });
const cancelAll = async (op: string) => {
  for (const o of await wooOrdersForOp(op)) await woo.call(`/wp-json/wc/v3/orders/${o.id}`, { method: "PUT", body: { status: "cancelled" } });
};

it("setup", async () => {
  await woo.call("/wp-json/wc/v3/settings/general/woocommerce_currency", { method: "PUT", body: { value: "USD" } });
  const zs = await woo.call<any[]>("/wp-json/wc/v3/shipping/zones");
  if (!zs.data.some((z) => z.name === "US")) {
    const z = await woo.call<any>("/wp-json/wc/v3/shipping/zones", { method: "POST", body: { name: "US" } });
    await woo.call(`/wp-json/wc/v3/shipping/zones/${z.data.id}/locations`, { method: "PUT", body: [{ code: "US", type: "country" }] });
    await woo.call(`/wp-json/wc/v3/shipping/zones/${z.data.id}/methods`, { method: "POST", body: { method_id: "flat_rate", settings: { title: "Economy (5–8 business days)", cost: "4.90" } } });
  }
  const ex = await woo.call<any[]>("/wp-json/wc/v3/products", { params: { slug: HANDLE } });
  const p = ex.data[0] ? { data: ex.data[0] } : await woo.call<any>("/wp-json/wc/v3/products", { method: "POST", body: { name: "Test Scarf", slug: HANDLE, type: "simple", regular_price: "15.00", manage_stock: true, stock_quantity: 200, status: "publish" } });
  productId = p.data.id;
  results.store = { platform: "WooCommerce (local test store, WordPress Playground)", product: { id: productId, price: "15.00" }, shipping: "flat 4.90 US" };
});

T("C0-control", "charge, then one paid order; no reversal", async (L) => {
  const s = await shopper("c0");
  const r = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay", r, s);
  const orders = await wooOrdersForOp(s.op);
  L.check("one order, processing, paid with the test charge", orders.length === 1 && orders[0].status === "processing" && orders[0].transaction_id === "test_ch_1");
  L.check("no reversal", !s.processor.refunds.length && !s.processor.voids.length);
  await cancelAll(s.op);
});

T("P1-timeout-after-create", "WooCommerce makes the order, its answer times out (20 s): charge kept, agent told it's unknown; retry adopts the order", async (L) => {
  const s = await shopper("p1");
  fault = "timeout";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; creation answer times out", r1, s);
  L.check("unknown, not 'nothing ordered'", r1.structuredContent?.error === "outcome_unknown" && !/Nothing was ordered/.test(r1.content[0].text));
  L.check("no reversal on the unknown", !s.processor.refunds.length);
  const r2 = await s.ask(Date.now());
  await L.step("retry", r2, s);
  const orders = await wooOrdersForOp(s.op);
  L.check("retry adopts the one order with its payment", r2.structuredContent?.order?.id === orders[0]?.id && r2.structuredContent?.payment?.action_status === "completed" && orders.length === 1);
  const r3 = await s.ask(Date.now() + SETTLE_MS + 60_000);
  await L.step("asked again past SETTLE_MS", r3, s);
  L.check("never reversed, one charge", !s.processor.refunds.length && s.processor.charges === 1);
  await cancelAll(s.op);
});

T("P2-lost-answer-after-create", "made, answer dropped: same as P1", async (L) => {
  const s = await shopper("p2");
  fault = "lost";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; creation answer lost", r1, s);
  const r2 = await s.ask(s.t0 + 40_000);
  await L.step("retry", r2, s);
  const orders = await wooOrdersForOp(s.op);
  L.check("adopted, one order, no reversal", orders.length === 1 && r2.structuredContent?.order?.id === orders[0].id && !s.processor.refunds.length);
  await cancelAll(s.op);
});

T("P3-5xx-no-order", "502 and no order: unknown, charge kept until SETTLE_MS; then refunded once, however often asked", async (L) => {
  const s = await shopper("p3");
  fault = "5xx";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; 502, no order", r1, s);
  const r2 = await s.ask(s.t0 + 90_000);
  await L.step("retry before SETTLE_MS", r2, s);
  L.check("still unknown, no reversal before SETTLE_MS", r2.structuredContent?.error === "outcome_unknown" && !s.processor.refunds.length);
  const r3 = await s.ask(s.t0 + 30_000 + SETTLE_MS + 1_000);
  await L.step("retry past SETTLE_MS", r3, s);
  L.check("refunded and said so", r3.structuredContent?.payment?.status === "refunded" && /Nothing was ordered/.test(r3.content[0].text));
  const r4 = await s.ask(s.t0 + 30_000 + SETTLE_MS + 2_000);
  const r5 = await s.ask(s.t0 + 30_000 + SETTLE_MS + 3_000);
  await L.step("asked twice more", r5, s);
  L.check("one refund, one charge, no order", s.processor.refunds.length === 1 && s.processor.charges === 1 && (await wooOrdersForOp(s.op)).length === 0 && r4.structuredContent?.payment?.status === "refunded");
});

T("P4-4xx-no-order", "refused (400) and no order: the store is checked, then refunded at once", async (L) => {
  const s = await shopper("p4");
  fault = "4xx";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; 400, no order", r1, s);
  L.check("refunded, nothing ordered", r1.structuredContent?.payment?.status === "refunded" && /Nothing was ordered/.test(r1.content[0].text) && (await wooOrdersForOp(s.op)).length === 0);
});

T("P5-4xx-after-save", "WooCommerce saves the order, then answers 400 (as a set_paid failure after the save): adopted, never refunded", async (L) => {
  const s = await shopper("p5");
  fault = "4xx_after_save";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; order saved, then 400", r1, s);
  const orders = await wooOrdersForOp(s.op);
  L.check("adopted with its payment, no refund", orders.length === 1 && r1.structuredContent?.order?.id === orders[0].id && r1.structuredContent?.payment?.action_status === "completed" && !s.processor.refunds.length);
  await cancelAll(s.op);
});

T("P6-lookup-down", "answer lost and the order list unreachable: never reversed while it can't be read; adopted once readable", async (L) => {
  const s = await shopper("p6");
  fault = "lost";
  const r1 = await s.ask(s.t0 + 30_000);
  await L.step("approve + pay; creation answer lost", r1, s);
  listDown = true;
  const r2 = await s.ask(s.t0 + 30_000 + SETTLE_MS + 1_000);
  await L.step("retry past SETTLE_MS with the order list down", r2, s);
  L.check("unknown, no reversal", r2.structuredContent?.error === "outcome_unknown" && !s.processor.refunds.length);
  listDown = false;
  const r3 = await s.ask(s.t0 + 30_000 + SETTLE_MS + 2_000);
  await L.step("retry with the order list back", r3, s);
  L.check("adopted, no reversal", r3.structuredContent?.payment?.action_status === "completed" && !s.processor.refunds.length && (await wooOrdersForOp(s.op)).length === 1);
  await cancelAll(s.op);
});

T("P7-authorised-5xx", "an authorisation (on-hold) whose order never appeared: voided after SETTLE_MS, never refunded", async (L) => {
  const s = await shopper("p7", "authorised");
  fault = "5xx";
  await L.step("approve + pay; 502, no order", await s.ask(s.t0 + 30_000), s);
  const r = await s.ask(s.t0 + 30_000 + SETTLE_MS + 1_000);
  await L.step("retry past SETTLE_MS", r, s);
  L.check("voided once", s.processor.voids.length === 1 && !s.processor.refunds.length && r.structuredContent?.payment?.status === "voided");
});

it("save", async () => {
  results.finished_at = new Date().toISOString();
  results.summary = results.cases.map((c: any) => ({ id: c.id, error: c.error, checks: c.checks, all_ok: !c.error && (c.checks ?? []).every((k: any) => k.ok) }));
  writeFileSync("./results/paid-unknown-woo-run-2026-12-14-raw.json", JSON.stringify(results, null, 2));
  console.log(JSON.stringify(results.summary, null, 1));
});
