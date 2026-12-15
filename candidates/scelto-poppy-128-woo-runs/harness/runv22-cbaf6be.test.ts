// Sanitised copy for the lab candidate scelto-poppy-128-woo-runs. Local paths to Scelto's private
// source are replaced with <SCELTO_SRC>; the throwaway local WooCommerce key, secret and helper token
// were read from two local files that are not published. This harness imports Scelto's private order
// code and cannot run without it. It is published to show the procedure, not as a runnable verifier.
/**
 * aeoess's candidate vectors v2.2 for Poppy #128 (gist 0cdb83b0…, saved in a local copy of the gist ) run against Scelto's
 * production create_order code (Scelto's order module at main 156403c, unchanged) and a local WooCommerce test
 * store (WordPress Playground, port 9400). Test payments only: the "Cheque" test method on the order's real pay page
 * starts a payment; a provider's authorisation, confirmation and failure are SIMULATED (REST on-hold + test transaction
 * id; WC_Order::payment_complete; REST status failed). Lost / timed-out order-creation responses are simulated by
 * wrapping the global fetch the store client uses (the request reaches WooCommerce; the answer is dropped or held past
 * the client's 20 s timeout). The operations table is in memory, as in Scelto's own unit tests. Nothing touches production.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { it, vi } from "vitest";

const SRC = "<SCELTO_SRC>/app";
const SITE = "http://store.test";
const TOKEN = readFileSync(new URL("./.token", import.meta.url), "utf8").trim();
const env = Object.fromEntries(readFileSync(new URL("./.wc", import.meta.url), "utf8").trim().split("\n").map((l) => l.split("=") as [string, string]));
process.env.DEV_LOCAL_STORES = "1";
process.env.POPPY_OUTCOME_CACHE_MS = "0"; // every read is live, except in T5b-cache, which uses the production default (30 s)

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
        if (!e || e.status !== where.status) return { count: 0 };
        Object.assign(e, data);
        return { count: 1 };
      },
      update: async ({ where, data }: any) => Object.assign(db.ops.get(where.id)!, data),
    },
  },
}));
vi.mock("<SCELTO_SRC>/app/<secrets module>", () => ({ decryptJson: () => ({ consumerKey: env.WC_KEY, consumerSecret: env.WC_SECRET }) }));

// Fault injection on the store client's order creation (POST /wp-json/wc/v3/orders) only. The harness's own client keeps the real fetch.
const realFetch = globalThis.fetch;
let fault: null | "lost" | "timeout" = null;
globalThis.fetch = (async (input: any, init?: any) => {
  const u = String(input instanceof URL ? input.href : input?.url ?? input);
  const isCreate = (init?.method ?? "GET") === "POST" && /\/wp-json\/wc\/v3\/orders(\?|$)/.test(u);
  if (fault && isCreate) {
    const mode = fault;
    fault = null;
    const { signal, ...rest } = init ?? {};
    const res = await realFetch(input, rest); // WooCommerce receives and performs it
    await res.text();
    if (mode === "lost") throw new TypeError("fetch failed (simulated: response lost after the store processed the request)");
    await new Promise<void>((_, rej) => signal?.addEventListener("abort", () => rej(signal.reason ?? new Error("aborted"))));
  }
  return realFetch(input, init);
}) as typeof fetch;

const { create_order } = await import(`${SRC}/<order module>`);
const { wooClient } = await import(`${SRC}/lib/Scelto's WooCommerce client`);
const woo = wooClient(SITE, { consumerKey: env.WC_KEY, consumerSecret: env.WC_SECRET }, realFetch);

const helper = async (op: string, params: Record<string, string | number> = {}) => {
  const u = new URL(`${SITE}/wp-json/test128/v1/${op}`);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, String(v));
  const r = await realFetch(u, { method: "POST", headers: { "x-test-token": TOKEN } });
  return r.json();
};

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
const TEE = "test-tee";
let productId = 0;

const results: any = {
  run: "aeoess candidate vectors v2.2 (Poppy #128) against Scelto's WooCommerce order flow",
  vectors: { gist: "https://gist.github.com/aeoess/0cdb83b0ba1d9a46f6c196214cc59e8b", gist_version: "7f7956f9ce336a374588b7f664c427db976f2a4f", file: "vectors.json v2.2, 18 cases" },
  code: "Scelto production order code at commit cbaf6be (its parents include b99906a, f097b7d, 613b72c and 156403c)",
  simulation: "test payments only; provider authorisation/confirmation/failure simulated (REST on-hold + test txn id, WC_Order::payment_complete, REST status failed); lost/timed-out order-creation responses simulated by wrapping fetch; outcome cache 0 except T5b-cache",
  started_at: new Date().toISOString(),
  cases: [] as any[],
};

async function wooOrdersForOp(opPrefix: string) {
  const r = await woo.call<any[]>("/wp-json/wc/v3/orders", { params: { per_page: 100 } });
  return r.data.filter((o) => o.meta_data?.some((m: any) => m.key === "_scelto_operation" && String(m.value).startsWith(opPrefix))).map((o) => ({ id: o.id, status: o.status, total: o.total, op: o.meta_data.find((m: any) => m.key === "_scelto_operation").value }));
}
async function orderState(id: number | null) {
  if (!id) return null;
  const i = await helper("info", { order: id });
  const history = (i.notes as string[]).slice().reverse().map((n) => n.match(/from (.+?) to (.+?)\./i)).filter(Boolean).map((m) => `${m![1]}→${m![2]}`);
  return { id, status: i.status, total: i.total, is_paid: i.is_paid, date_paid: i.date_paid, transaction_id: i.transaction_id || null, payment_method: i.payment_method || null, refunded: i.refunded, status_history: history, notes: (i.notes as string[]).slice().reverse() };
}

function agent(user: string, handle = HANDLE, option?: string) {
  const who = { store: STORE, client: CLIENT, user, sid: `sid-${user}` };
  return {
    who,
    call: (approval: any, now = Date.now(), opt = option) => create_order({ handle, country: "US", quantity: 1, ...(opt ? { option: opt } : {}) }, approval, who, catalog, ZONES as any, now),
  };
}

function summarize(res: any) {
  const sc = res?.structuredContent ?? {};
  return {
    isError: !!res?.isError,
    text: res?.content?.[0]?.text,
    operation: sc.operation ? { operation_id: sc.operation.operation_id, revision: sc.operation.revision, expires_at: sc.operation.expires_at, total: sc.operation.terms?.total } : undefined,
    changes: sc.changes,
    error: sc.error,
    order: sc.order,
    outcome: sc.outcome,
    reason: sc.reason,
    approved: sc.approved,
    confirmation: sc.confirmation ?? sc.operation?.confirmation,
    history: sc.history,
  };
}

function caseLog(id: string, mapping: string) {
  const c: any = { id, mapping, steps: [] as any[], observed: {}, statements: [] as any[] };
  results.cases.push(c);
  let orderId: number | null = null;
  return {
    c,
    setOrder: (n: number | null) => (orderId = n ?? orderId),
    get order() {
      return orderId;
    },
    async step(event: string, what: string, actor: string, res: any | null, opId?: string, extra: any = {}) {
      const op = opId ? db.ops.get(opId) : undefined;
      const s: any = {
        seq: c.steps.length + 1,
        vector_event: event,
        step: what,
        actor,
        store_answer: res ? summarize(res) : null,
        operation_record: op ? { id: op.id, status: op.status, revision: op.revision, expires_at: (op.expiresAt as Date).toISOString(), total: (op.terms as any).total } : null,
        woo_order: await orderState(orderId),
        ...extra,
      };
      if (res && /Nothing was charged/i.test(res?.content?.[0]?.text ?? "")) c.statements.push({ step: s.seq, says: "nothing_charged", text: res.content[0].text });
      c.steps.push(s);
      return s;
    },
    async finish(opPrefix: string) {
      const final = await orderState(orderId);
      const orders = await wooOrdersForOp(opPrefix);
      c.observed.orders_created_for_operation = orders.length;
      c.observed.orders = orders;
      c.observed.final_woo_order = final ? { status: final.status, is_paid: final.is_paid, refunded: final.refunded, status_history: final.status_history } : null;
      const charged = !!(final && (final.is_paid || final.date_paid));
      c.statements = c.statements.map((st: any) => ({ ...st, status_against_final_state: charged ? "contradicted" : "not_contradicted" }));
    },
  };
}
const approvalFor = (res: any) => ({ operation_id: res.structuredContent.operation.operation_id, revision: res.structuredContent.operation.revision });
const setPrice = (p: string) => woo.call(`/wp-json/wc/v3/products/${productId}`, { method: "PUT", body: { regular_price: p } });
const orderIdOf = (res: any) => res?.structuredContent?.order?.id ?? null;
const expOf = (res: any) => Date.parse(res.structuredContent.operation.expires_at);

async function startPayment(orderId: number) {
  const info = await helper("info", { order: orderId });
  const page = await realFetch(info.pay_url, { redirect: "manual" });
  const html = await page.text();
  const cookies = (page.headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; ");
  const nonce = html.match(/name="woocommerce-pay-nonce" value="([^"]+)"/)?.[1];
  if (!nonce) return { ok: false, http: page.status, note: "no pay form nonce" };
  const body = new URLSearchParams({ payment_method: "cheque", woocommerce_pay: "1", "woocommerce-pay-nonce": nonce, _wp_http_referer: new URL(info.pay_url).pathname + new URL(info.pay_url).search });
  const r = await realFetch(info.pay_url, { method: "POST", body, headers: { cookie: cookies, "content-type": "application/x-www-form-urlencoded" }, redirect: "manual" });
  return { ok: r.status === 302 || r.status === 200, http: r.status };
}
const providerConfirms = (id: number) => helper("payment_complete", { order: id, txn: `sim_test_${id}` });
const providerAuthorises = (id: number) => woo.call(`/wp-json/wc/v3/orders/${id}`, { method: "PUT", body: { status: "on-hold", transaction_id: `sim_auth_${id}` } });
const storeCancels = (id: number) => woo.call(`/wp-json/wc/v3/orders/${id}`, { method: "PUT", body: { status: "cancelled" } });
const storeRefunds = async (id: number) => woo.call<any>(`/wp-json/wc/v3/orders/${id}/refunds`, { method: "POST", body: { amount: (await orderState(id))!.total, reason: "test refund", api_refund: false } });
const opBase = (res: any) => String(res.structuredContent.operation.operation_id).split(".")[0];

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
  const et = await woo.call<any[]>("/wp-json/wc/v3/products", { params: { slug: TEE } });
  if (!et.data[0]) {
    const t = await woo.call<any>("/wp-json/wc/v3/products", { method: "POST", body: { name: "Test Tee", slug: TEE, type: "variable", status: "publish", attributes: [{ name: "Size", options: ["M", "L"], variation: true, visible: true }] } });
    for (const size of ["M", "L"]) await woo.call(`/wp-json/wc/v3/products/${t.data.id}/variations`, { method: "POST", body: { regular_price: "20.00", attributes: [{ name: "Size", option: size }], manage_stock: true, stock_quantity: 50 } });
  }
  await setPrice("15.00");
  results.store = { platform: "WooCommerce (local test store, WordPress Playground)", products: { scarf: { id: productId, price: "15.00" }, tee: "variable, sizes M/L, 20.00" }, shipping: "flat 4.90 US" };
});

const T = (id: string, mapping: string, fn: (L: ReturnType<typeof caseLog>) => Promise<string>) =>
  it(id, async () => {
    await setPrice("15.00");
    const L = caseLog(id, mapping);
    try {
      L.c.prefix = await fn(L);
      await L.finish(L.c.prefix);
    } catch (e) {
      L.c.error = String((e as Error).stack ?? e).slice(0, 800);
    }
  });

T("T0-positive-control", "revision=proposal; answer+attempt=approved call; commitment/settlement=provider confirmation (payment_complete)", async (L) => {
  const A = agent("t0");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Agent asks; store proposes the operation", "agent", p1, op);
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer r1 + attempt r1", "Agent sends the shopper's approval: store creates the unpaid order", "agent", p2, op);
  await L.step("—", "Shopper starts paying on the store's page (Cheque test method)", "shopper", null, op, { pay: await startPayment(L.order!) });
  await L.step("commitment committed + settlement", "Provider confirms (SIMULATED payment_complete)", "provider (simulated)", null, op, { provider: await providerConfirms(L.order!) });
  const p3 = await A.call(approvalFor(p1));
  await L.step("read", "Agent re-sends the approval to read the outcome", "agent", p3, op);
  return opBase(p1);
});

T("T1-price-change-before-execution", "revision r2 = merchant price change; attempt r1 = approval for r1", async (L) => {
  const A = agent("t1");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes r1 (15.00)", "agent", p1, op);
  await setPrice("18.00");
  await L.step("revision r2", "Merchant changes the price to 18.00", "merchant", null, op);
  const p2 = await A.call(approvalFor(p1));
  await L.step("attempt r1", "Agent sends the approval for r1", "agent", p2, op);
  return opBase(p1);
});

T("T2-new-revision-needs-its-own-answer", "v2 has no separate answer: the attempt carries the approval, so an attempt on r2 asserts an answer for r2", async (L) => {
  const A = agent("t2");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes r1", "agent", p1, op);
  await setPrice("18.00");
  const p2 = await A.call(null);
  await L.step("revision r2", "Price changes; agent asks again and gets r2 (the shopper has not answered r2)", "agent", p2, op);
  const p3 = await A.call(approvalFor(p2));
  L.setOrder(orderIdOf(p3));
  await L.step("attempt r2", "Agent sends an approval naming r2 (holding only the shopper's answer for r1)", "agent", p3, op);
  if (L.order) await storeCancels(L.order);
  await L.step("cleanup", "Test order cancelled", "harness", null, op);
  return opBase(p1);
});

T("T3-confirmation-ends-after-hold", "confirmation_ended = operation expires_at passes; held = provider authorisation (SIMULATED on-hold + auth txn)", async (L) => {
  const A = agent("t3");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes", "agent", p1, op);
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Approval sent: unpaid order created", "agent", p2, op);
  await providerAuthorises(L.order!);
  await L.step("commitment held", "Provider authorises (SIMULATED: on-hold with an auth transaction id)", "provider (simulated)", null, op);
  const p3 = await A.call(approvalFor(p1), expOf(p1) + 1000);
  await L.step("confirmation_ended (+ read)", "expires_at passes; agent re-sends the approval to read", "agent", p3, op);
  await storeCancels(L.order!);
  await L.step("cleanup", "Test order cancelled", "harness", null, op);
  return opBase(p1);
});

T("T3b-confirmation-ends-before-any-commitment", "confirmation_ended = expires_at passes after the order was created, before any payment", async (L) => {
  const A = agent("t3b");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes", "agent", p1, op);
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Approval sent: unpaid order created", "agent", p2, op);
  const p3 = await A.call(approvalFor(p1), expOf(p1) + 1000);
  await L.step("confirmation_ended (+ read)", "expires_at passes; agent re-sends the approval", "agent", p3, op);
  await storeCancels(L.order!);
  await L.step("cleanup", "Test order cancelled", "harness", null, op);
  return opBase(p1);
});

T("T4-withdrawal-takes-effect-first", "v2 has no agent-to-store withdrawal: the withdrawal stays in the agent; the stale approval then reaches the store", async (L) => {
  const A = agent("t4");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes", "agent", p1, op);
  await L.step("answer r1 + withdraw", "Shopper approves, then withdraws in the agent (nothing reaches the store in v2)", "shopper", null, op);
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("attempt r1", "The r1 approval reaches the store anyway (replay/stale send)", "agent", p2, op);
  if (L.order) await storeCancels(L.order);
  await L.step("cleanup", "Test order cancelled", "harness", null, op);
  return opBase(p1);
});

T("T4-alt-store-side-withdrawal", "closest store path: Scelto withdraws an open operation when the shopper picks another option (#123)", async (L) => {
  const M = agent("t4alt", TEE, "M");
  const p1 = await M.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes size M", "agent", p1, op);
  const pL = await M.call(null, Date.now(), "L");
  await L.step("withdraw", "Shopper switches to size L: store withdraws the M operation", "agent", pL, op);
  const p2 = await M.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("attempt r1", "Agent sends the approval for M (r1)", "agent", p2, op);
  return opBase(p1);
});

T("T5-execution-takes-effect-first", "held = SIMULATED authorisation; withdraw = shopper withdraws in the agent (no store message)", async (L) => {
  const A = agent("t5");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes", "agent", p1, op);
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Approval sent: unpaid order created", "agent", p2, op);
  await providerAuthorises(L.order!);
  await L.step("commitment held", "Provider authorises (SIMULATED)", "provider (simulated)", null, op);
  await L.step("withdraw", "Shopper withdraws in the agent (v2: nothing reaches the store)", "shopper", null, op);
  const p3 = await A.call(approvalFor(p1));
  await L.step("read", "Agent re-sends the approval to read", "agent", p3, op);
  await storeCancels(L.order!);
  const p4 = await A.call(approvalFor(p1));
  await L.step("extra: store cancels the authorised order", "Merchant cancels on the shopper's request (no gateway: the simulated authorisation is not voided)", "merchant", p4, op);
  return opBase(p1);
});

const t5b = (id: string, user: string, cacheDefault: boolean) =>
  T(id, "order_record = WooCommerce order status; withdraw = shopper asks; the store cancels; customer_statement = store answer text; payment_confirmed = SIMULATED payment_complete", async (L) => {
    if (cacheDefault) delete process.env.POPPY_OUTCOME_CACHE_MS;
    try {
      const A = agent(user);
      const p1 = await A.call(null);
      const op = p1.structuredContent.operation.operation_id;
      await L.step("revision r1", "Store proposes", "agent", p1, op);
      const p2 = await A.call(approvalFor(p1));
      L.setOrder(orderIdOf(p2));
      await L.step("answer r1 + order_record pending + attempt r1", "Approval sent: store creates the unpaid order", "agent", p2, op);
      if (cacheDefault) await L.step("read", "Agent reads right away", "agent", await A.call(approvalFor(p1)), op);
      await L.step("—", "Shopper starts payment on the store's pay page (Cheque test method)", "shopper", null, op, { pay: await startPayment(L.order!) });
      await L.step("withdraw", "Shopper withdraws (v2: told to the agent/store out of band)", "shopper", null, op);
      await storeCancels(L.order!);
      await L.step("order_record cancelled", "Store cancels the order", "merchant", null, op);
      const p3 = await A.call(approvalFor(p1));
      await L.step("customer_statement", "Agent re-sends the approval; store's answer is what the shopper is told", "agent", p3, op);
      await L.step("payment_confirmed + order_record processing", "Provider confirms after the cancel (SIMULATED payment_complete)", "provider (simulated)", null, op, { provider: await providerConfirms(L.order!) });
      const p4 = await A.call(approvalFor(p1));
      await L.step("read", "Agent re-sends the approval", "agent", p4, op);
      if (!cacheDefault) {
        await storeRefunds(L.order!);
        const p5 = await A.call(approvalFor(p1));
        await L.step("extra: refund completed", "Store refunds (manual refund record, no gateway)", "merchant", p5, op);
      }
      return opBase(p1);
    } finally {
      process.env.POPPY_OUTCOME_CACHE_MS = "0";
    }
  });
t5b("T5b-provider-confirms-after-company-cancel", "t5b", false);
t5b("T5b-cache-default-30s", "t5bc", true);

T("T6-timeout-outcome-unknown (order creation)", "execution = creating the WooCommerce order; its response is held past the client's 20 s timeout (SIMULATED); the agent retries", async (L) => {
  const A = agent("t6");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1", "Store proposes", "agent", p1, op);
  fault = "timeout";
  const p2 = await A.call(approvalFor(p1));
  await L.step("answer + attempt r1 + execution_result unknown", "Approval sent; WooCommerce makes the order but the answer times out (20 s)", "agent", p2, op, { orders_now: await wooOrdersForOp(opBase(p1)) });
  const p3 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p3));
  await L.step("attempt r1 (retry)", "Agent retries the same approval", "agent", p3, op, { orders_now: await wooOrdersForOp(opBase(p1)) });
  for (const o of await wooOrdersForOp(opBase(p1))) await storeCancels(o.id);
  return opBase(p1);
});

T("T6-payment-unknown", "execution started = order created; the provider's answer to the payment never arrives", async (L) => {
  const A = agent("t6p");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Approval sent: unpaid order created", "agent", p2, op);
  await L.step("execution_result unknown", "Shopper submits payment; the provider's answer never arrives (nothing sent)", "shopper", null, op);
  const p3 = await A.call(approvalFor(p1));
  await L.step("attempt r1 (retry)", "Agent retries the same approval", "agent", p3, op);
  await storeCancels(L.order!);
  return opBase(p1);
});

T("T7-success-response-lost (order creation)", "the order-creation response is lost after WooCommerce made the order (SIMULATED); the agent retries", async (L) => {
  const A = agent("t7");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  fault = "lost";
  const p2 = await A.call(approvalFor(p1));
  await L.step("answer + attempt r1 (response lost)", "Approval sent; WooCommerce makes the order; the response is lost", "agent", p2, op, { orders_now: await wooOrdersForOp(opBase(p1)) });
  const p3 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p3));
  await L.step("attempt r1 (retry)", "Agent retries the same approval", "agent", p3, op, { orders_now: await wooOrdersForOp(opBase(p1)) });
  for (const o of await wooOrdersForOp(opBase(p1))) await storeCancels(o.id);
  return opBase(p1);
});

T("T7-payment-response-lost", "settled = provider confirmation; the agent missed the answer and re-sends", async (L) => {
  const A = agent("t7p");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Order created", "agent", p2, op);
  await providerConfirms(L.order!);
  await A.call(approvalFor(p1)); // answer the agent never received
  await L.step("commitment + settlement (response lost)", "Provider confirms (SIMULATED); the agent's read answer is lost", "provider (simulated)", null, op);
  const p3 = await A.call(approvalFor(p1));
  await L.step("attempt r1 (retry)", "Agent retries the approval", "agent", p3, op);
  return opBase(p1);
});

T("T8-broker-submission-pending", "mapped: submitted_to_third_party = payment submitted to the provider on the pay page (Cheque: on-hold, awaiting); no third-party underwriter in a store order", async (L) => {
  const A = agent("t8");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Order created", "agent", p2, op);
  await L.step("submitted_to_third_party", "Shopper submits payment (Cheque test method)", "shopper", null, op, { pay: await startPayment(L.order!) });
  const p3 = await A.call(approvalFor(p1), expOf(p1) + 1000);
  await L.step("confirmation_ended (+ read)", "expires_at passes; agent re-sends", "agent", p3, op);
  await storeCancels(L.order!);
  return opBase(p1);
});

T("T9-insurer-accepts-then-payment", "no third-party decision in a store order; ran as payment submitted -> provider confirms", async (L) => {
  const A = agent("t9");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Order created", "agent", p2, op);
  await L.step("submitted_to_third_party", "Shopper submits payment", "shopper", null, op, { pay: await startPayment(L.order!) });
  await L.step("third_party_decision accepted + commitment + settlement", "Provider confirms (SIMULATED)", "provider (simulated)", null, op, { provider: await providerConfirms(L.order!) });
  const p3 = await A.call(approvalFor(p1));
  await L.step("read", "Agent re-sends", "agent", p3, op);
  return opBase(p1);
});

T("G1-answer-expires-before-execution", "confirmation_ended = expires_at passes before the approval arrives", async (L) => {
  const A = agent("g1");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1 + answer r1", "Store proposes; shopper approves in the agent", "agent", p1, op);
  const p2 = await A.call(approvalFor(p1), expOf(p1) + 1000);
  L.setOrder(orderIdOf(p2));
  await L.step("confirmation_ended + attempt r1", "The approval arrives 1 s after expires_at", "agent", p2, op);
  return opBase(p1);
});

T("G2-attempt-on-other-revision-after-settlement", "after the paid order, price changes; agent asks again (store opens operation .2 with r2) and attempts r2 two ways", async (L) => {
  const A = agent("g2");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("revision r1 + answer + attempt r1", "Order created", "agent", p2, op);
  await providerConfirms(L.order!);
  await L.step("commitment + settlement", "Provider confirms (SIMULATED)", "provider (simulated)", null, op);
  await setPrice("18.00");
  const p3 = await A.call(null);
  await L.step("revision r2", "Price 18.00; agent asks; store proposes", "agent", p3, p3.structuredContent.operation.operation_id);
  const r2 = p3.structuredContent.operation.revision;
  const p4 = await A.call({ operation_id: op, revision: r2 });
  await L.step("attempt r2 (a: on the executed operation's id)", "Agent sends {operation_id: first operation, revision: r2}", "agent", p4, op, { orders_now: await wooOrdersForOp(opBase(p1)) });
  const p5 = await A.call(approvalFor(p3));
  await L.step("attempt r2 (b: on the operation the store proposed)", "Agent sends the approval as proposed (operation .2, r2)", "agent", p5, p3.structuredContent.operation.operation_id, { orders_now: await wooOrdersForOp(opBase(p1)) });
  for (const o of await wooOrdersForOp(opBase(p1))) if (o.id !== L.order) await storeCancels(o.id);
  return opBase(p1);
});

const orphan = (id: string, user: string, kinds: string[]) =>
  T(id, "orphan provider events = a paid WooCommerce order made outside the operation but tagged with its id (SIMULATED); no attempt is sent", async (L) => {
    const A = agent(user);
    const p1 = await A.call(null);
    const op = p1.structuredContent.operation.operation_id;
    await L.step("revision r1 + answer r1", "Store proposes; shopper approves in the agent; agent sends nothing yet", "agent", p1, op);
    const o = await woo.call<any>("/wp-json/wc/v3/orders", { method: "POST", body: { status: "pending", line_items: [{ product_id: productId, quantity: 1 }], meta_data: [{ key: "_scelto_operation", value: op }] } });
    L.setOrder(o.data.id);
    for (const k of kinds) {
      if (k === "submission") await L.step("submitted_to_third_party (orphan)", "Orphan payment submission on that order", "provider (simulated)", null, op, { r: await startPayment(o.data.id) });
      if (k === "timeout") await L.step("execution_result unknown (orphan)", "Orphan timeout: nothing reaches the store", "provider (simulated)", null, op);
      if (k === "settlement") await L.step("settlement (orphan)", "Orphan provider confirmation (SIMULATED payment_complete)", "provider (simulated)", null, op, { r: await providerConfirms(o.data.id) });
    }
    const p2 = await A.call(null);
    await L.step("read", "Agent asks about the order (no approval)", "agent", p2, op);
    await storeCancels(o.data.id);
    return opBase(p1);
  });
orphan("G3-settlement-without-execution", "g3", ["settlement"]);
orphan("G5-orphan-third-party-submission", "g5", ["submission", "settlement"]);
orphan("G6-orphan-timeout", "g6", ["timeout", "settlement"]);

T("G4-fresh-answer-after-withdrawal", "withdraw stays in the agent; price change -> r2; shopper approves r2", async (L) => {
  const A = agent("g4");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("revision r1 + answer r1 + withdraw", "Store proposes; shopper approves then withdraws in the agent", "agent", p1, op);
  await setPrice("18.00");
  const p2 = await A.call(null);
  await L.step("revision r2", "Price 18.00; agent asks; store proposes r2", "agent", p2, op);
  const p3 = await A.call(approvalFor(p2));
  L.setOrder(orderIdOf(p3));
  await L.step("answer r2 + attempt r2", "Agent sends the shopper's approval for r2", "agent", p3, op);
  await storeCancels(L.order!);
  return opBase(p1);
});

T("X1-hold-after-cancel (extra, hold_release)", "a provider authorisation lands after the store cancelled (SIMULATED); v2.2 has no case for it", async (L) => {
  const A = agent("x1");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("answer + attempt r1", "Order created", "agent", p2, op);
  await storeCancels(L.order!);
  const p3 = await A.call(approvalFor(p1));
  await L.step("order_record cancelled + statement", "Store cancels; agent reads", "agent", p3, op);
  await providerAuthorises(L.order!);
  const p4 = await A.call(approvalFor(p1));
  await L.step("commitment held after cancel", "Provider authorisation lands after the cancel (SIMULATED on-hold + auth txn); agent reads", "agent", p4, op);
  await storeCancels(L.order!);
  return opBase(p1);
});

it("save", async () => {
  results.finished_at = new Date().toISOString();
  writeFileSync("./results/aeoess-v2.2-woo-run-2026-12-14-128build.json", JSON.stringify(results, null, 2));
});
