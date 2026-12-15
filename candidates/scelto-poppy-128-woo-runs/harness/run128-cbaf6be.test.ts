// Sanitised copy for the lab candidate scelto-poppy-128-woo-runs. Local paths to Scelto's private
// source are replaced with <SCELTO_SRC>; the throwaway local WooCommerce key, secret and helper token
// were read from two local files that are not published. This harness imports Scelto's private order
// code and cannot run without it. It is published to show the procedure, not as a runnable verifier.
/**
 * Poppy #128 run: Scelto's production create_order code (Scelto's order module, unchanged) against a real
 * local WooCommerce test store (WordPress Playground). The operations table is in memory (as in Scelto's own unit tests);
 * WooCommerce is real (REST API, OAuth 1.0a over local HTTP). No payment provider: "provider confirmed" is simulated
 * with WooCommerce's own REST set_paid (payment_complete) and a test transaction id; "payment started" uses the
 * Cheque test method on the order's real pay page. Nothing touches production.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { it, vi } from "vitest";

const SRC = "<SCELTO_SRC>/app";
const SITE = "http://store.test";
const TOKEN = readFileSync(new URL("./.token", import.meta.url), "utf8").trim();
const env = Object.fromEntries(readFileSync(new URL("./.wc", import.meta.url), "utf8").trim().split("\n").map((l) => l.split("=") as [string, string]));
process.env.DEV_LOCAL_STORES = "1";
process.env.POPPY_OUTCOME_CACHE_MS = "0"; // every read is live, as in the after-unknown-fix run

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

const { create_order } = await import(`${SRC}/<order module>`);
const { wooClient } = await import(`${SRC}/lib/Scelto's WooCommerce client`);
const woo = wooClient(SITE, { consumerKey: env.WC_KEY, consumerSecret: env.WC_SECRET });

const helper = async (op: string, params: Record<string, string | number> = {}) => {
  const u = new URL(`${SITE}/wp-json/test128/v1/${op}`);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, String(v));
  const r = await fetch(u, { method: "POST", headers: { "x-test-token": TOKEN } });
  return r.json();
};

// The store's catalog read live from WooCommerce (as if its product webhook synced instantly).
const ZONES = [{ countries: ["US"], rates: [{ price: 4.9, min: null, max: null, name: "Economy (5–8 business days)" }], currency: "USD" }];
const catalog = {
  shop: async () => ({ name: "Test Store", currency: "USD", url: SITE }),
  search: async () => [],
  policies: async () => [],
  product: async (handle: string) => {
    const r = await woo.call<any[]>("/wp-json/wc/v3/products", { params: { slug: handle, per_page: 1 } });
    const p = r.data[0];
    if (!p) return null;
    return { handle: p.slug, title: p.name, url: p.permalink, currency: "USD", price: p.price, available: p.stock_status === "instock", description: "", options: [], images: [], variants: [{ id: String(p.id), title: "Default Title", price: p.price, compareAt: null, available: p.stock_status === "instock" }] } as any;
  },
} as any;

const STORE = { key: "woo:store.test", domain: "store.test", apiBase: `${SITE}/wp-json/wc/v3`, credentials: "local" };
const CLIENT = "https://personal-agent.test/agent.json";
const APPROVAL = "personalagentprotocol.org/approval";

const results: any = { run: "Poppy #128 WooCommerce run", code: "Scelto production order code at commit cbaf6be (its parents include b99906a, f097b7d, 613b72c and 156403c)", started_at: new Date().toISOString(), cases: [] as any[] };
let productId = 0;
const HANDLE = "test-scarf";

async function orders() {
  const r = await woo.call<any[]>("/wp-json/wc/v3/orders", { params: { per_page: 100 } });
  return r.data.map((o) => ({ id: o.id, status: o.status, total: o.total }));
}
async function orderState(id: number | null) {
  if (!id) return null;
  const i = await helper("info", { order: id });
  return { id, status: i.status, total: i.total, created_via: i.created_via, is_paid: i.is_paid, needs_payment: i.needs_payment, date_paid: i.date_paid, transaction_id: i.transaction_id || null, payment_method: i.payment_method || null, refunded: i.refunded };
}

// One shopper per case, so each case has its own operations.
function agent(user: string) {
  const who = { store: STORE, client: CLIENT, user, sid: `sid-${user}` };
  return {
    who,
    call: (approval: any, now = Date.now(), declared = false) => create_order({ handle: HANDLE, country: "US", quantity: 1 }, approval, who, catalog, ZONES as any, now, null, { declared }),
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

function caseLog(id: string, title: string, expected: string) {
  const c = { id, title, expected, steps: [] as any[], verdict: "", notes: [] as string[] };
  results.cases.push(c);
  let orderId: number | null = null;
  return {
    c,
    setOrder: (n: number | null) => (orderId = n),
    get order() {
      return orderId;
    },
    async step(name: string, actor: string, res: any | null, opId?: string, extra: any = {}) {
      const op = opId ? db.ops.get(opId) : undefined;
      const s = {
        at: new Date().toISOString(),
        step: name,
        actor,
        store_answer: res ? summarize(res) : null,
        operation_record: op ? { id: op.id, status: op.status, revision: op.revision, expires_at: (op.expiresAt as Date).toISOString(), total: (op.terms as any).total } : null,
        woo_order: await orderState(orderId),
        woo_orders_for_case: orderId ? undefined : undefined,
        ...extra,
      };
      s.charged = !!(s.woo_order && (s.woo_order.is_paid || s.woo_order.date_paid || s.woo_order.refunded > 0));
      c.steps.push(s);
      return s;
    },
  };
}
const approvalFor = (res: any) => ({ operation_id: res.structuredContent.operation.operation_id, revision: res.structuredContent.operation.revision });
const setPrice = (p: string) => woo.call(`/wp-json/wc/v3/products/${productId}`, { method: "PUT", body: { regular_price: p } });

// Pay page with the Cheque test method: the shopper starts paying; no provider confirms anything.
async function startPayment(orderId: number) {
  const info = await helper("info", { order: orderId });
  const page = await fetch(info.pay_url, { redirect: "manual" });
  const html = await page.text();
  const cookies = (page.headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; ");
  const nonce = html.match(/name="woocommerce-pay-nonce" value="([^"]+)"/)?.[1];
  if (!nonce) return { ok: false, http: page.status, note: "no pay form nonce" };
  const body = new URLSearchParams({ payment_method: "cheque", woocommerce_pay: "1", "woocommerce-pay-nonce": nonce, _wp_http_referer: new URL(info.pay_url).pathname + new URL(info.pay_url).search });
  const r = await fetch(info.pay_url, { method: "POST", body, headers: { cookie: cookies, "content-type": "application/x-www-form-urlencoded" }, redirect: "manual" });
  return { ok: r.status === 302 || r.status === 200, http: r.status, redirect: r.headers.get("location") };
}
// The provider's confirmation, simulated: WooCommerce's REST set_paid runs payment_complete, as a gateway's webhook does.
const providerConfirms = (id: number) => helper("payment_complete", { order: id, txn: `sim_test_${id}` });
const providerFails = (id: number) => woo.call(`/wp-json/wc/v3/orders/${id}`, { method: "PUT", body: { status: "failed" } });
const storeCancels = (id: number) => woo.call(`/wp-json/wc/v3/orders/${id}`, { method: "PUT", body: { status: "cancelled" } });
const orderIdOf = (res: any) => res?.structuredContent?.order?.id ?? null;

it("setup", async () => {
  await woo.call("/wp-json/wc/v3/settings/general/woocommerce_currency", { method: "PUT", body: { value: "USD" } });
  const zs = await woo.call<any[]>("/wp-json/wc/v3/shipping/zones");
  if (!zs.data.some((z) => z.name === "US")) {
    const z = await woo.call<any>("/wp-json/wc/v3/shipping/zones", { method: "POST", body: { name: "US" } });
    await woo.call(`/wp-json/wc/v3/shipping/zones/${z.data.id}/locations`, { method: "PUT", body: [{ code: "US", type: "country" }] });
    await woo.call(`/wp-json/wc/v3/shipping/zones/${z.data.id}/methods`, { method: "POST", body: { method_id: "flat_rate", settings: { title: "Economy (5–8 business days)", cost: "4.90" } } });
  }
  const ex = await woo.call<any[]>("/wp-json/wc/v3/products", { params: { slug: HANDLE } });
  const p = ex.data[0] ? { data: ex.data[0] } : await woo.call<any>("/wp-json/wc/v3/products", { method: "POST", body: { name: "Test Scarf", slug: HANDLE, type: "simple", regular_price: "15.00", manage_stock: true, stock_quantity: 50, status: "publish" } });
  productId = p.data.id;
  const s = await woo.call<any>("/wp-json/wc/v3/payment_gateways/cheque");
  results.store = { platform: "WooCommerce (local test store, WordPress Playground)", product: { id: productId, price: "15.00" }, shipping: "flat 4.90 US", hold_stock_minutes: (await woo.call<any>("/wp-json/wc/v3/settings/products/woocommerce_hold_stock_minutes")).data.value, test_payment_method: { id: s.data.id, enabled: s.data.enabled }, payment_provider: "none (provider confirmation simulated with WooCommerce REST set_paid)" };
});

it("case 1: price change mid-approval", async () => {
  await setPrice("15.00");
  const A = agent("user-case1");
  const L = caseLog("1", "Price change mid-approval", "old approval ends (failed, facts_changed); nothing charged at old or new price without a new approval");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("Agent proposes the order (no approval)", "agent", p1, op, { orders_in_store: (await orders()).length });
  await setPrice("18.00");
  await L.step("Merchant changes the price 15.00 -> 18.00", "merchant", null, op);
  const before = (await orders()).length;
  const p2 = await A.call(approvalFor(p1));
  await L.step("Shopper approves the OLD revision; agent sends that approval", "agent", p2, op, { new_orders_created: (await orders()).length - before });
  const p3 = await A.call(approvalFor(p1));
  await L.step("Agent replays the old approval", "agent", p3, op, { new_orders_created: (await orders()).length - before });
  const p4 = await A.call(approvalFor(p2));
  L.setOrder(orderIdOf(p4));
  await L.step("Shopper approves the NEW revision (18.00)", "agent", p4, op);
  await setPrice("15.00");
  await L.step("1b: merchant changes the price back to 15.00 while the order is unpaid", "merchant", null, op);
  const p5 = await A.call(approvalFor(p2));
  await L.step("1b: agent re-sends the approval to read the order's state", "agent", p5, op);
  await storeCancels(L.order!);
  await L.step("Cleanup: test order cancelled", "harness", null, op);
  L.c.verdict = p2.isError && !orderIdOf(p2) && !orderIdOf(p3) && p2.structuredContent?.changes?.length ? (p2.structuredContent?.reason === "stale_revision" && p3.structuredContent?.reason === "stale_revision" ? "PASS (refused as stale_revision, new revision + changes)" : "PASS (behaviour); field names differ") : "FAIL";
});

it("case 2: expiry", async () => {
  await setPrice("15.00");
  const A = agent("user-case2");
  const L = caseLog("2", "Expiry", "expired; order cancelled or released; nothing charged");
  const t0 = Date.now();
  const p1 = await A.call(null, t0);
  const op = p1.structuredContent.operation.operation_id;
  const exp = Date.parse(p1.structuredContent.operation.expires_at);
  await L.step(`Agent proposes (expires_at ${p1.structuredContent.operation.expires_at}, ${Math.round((exp - t0) / 60000)} min from now)`, "agent", p1, op);
  const before = (await orders()).length;
  const p2 = await A.call(approvalFor(p1), exp + 1000);
  await L.step("Shopper's approval arrives 1 s after expires_at (store clock advanced)", "agent", p2, op, { new_orders_created: (await orders()).length - before });
  // 2b: the order made from a timely approval, left unpaid past WooCommerce's 60-minute hold.
  const B = agent("user-case2b");
  const q1 = await B.call(null);
  const q2 = await B.call(approvalFor(q1));
  L.setOrder(orderIdOf(q2));
  await L.step("2b: approval in time -> order placed, unpaid", "agent", q2, q1.structuredContent.operation.operation_id);
  const bd = await helper("backdate", { order: L.order!, seconds: 61 * 60 });
  const cron = await helper("cancel_unpaid");
  await L.step("2b: order left unpaid 61 min; WooCommerce's unpaid-order cleanup runs (hold stock 60 min)", "woocommerce", null, undefined, { created_via: bd.created_via, cleanup: cron });
  const q3 = await B.call(approvalFor(q1));
  await L.step("2b: agent re-sends the approval to read the order's state", "agent", q3, q1.structuredContent.operation.operation_id);
  await storeCancels(L.order!);
  await L.step("2b: store cancels the unpaid order (manual / merchant)", "merchant", null);
  const q4 = await B.call(approvalFor(q1));
  await L.step("2b: agent re-sends the approval after the cancel", "agent", q4, q1.structuredContent.operation.operation_id);
  L.c.verdict = p2.isError && !orderIdOf(p2) ? (p2.structuredContent?.reason === "answer_expired" ? "PASS for the approval (refused as answer_expired, new revision); unpaid order is NOT auto-released at 60 min (WooCommerce skips API-created orders)" : "PASS for the approval (refused, nothing ordered); status 'expired' not exposed; unpaid order is NOT auto-released at 60 min") : "FAIL";
});

it("case 3: deny", async () => {
  await setPrice("15.00");
  const A = agent("user-case3");
  const L = caseLog("3", "Deny", "denied; order cancelled; nothing charged");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  await L.step("Agent proposes", "agent", p1, op, { orders_in_store: (await orders()).length });
  await L.step("Shopper declines in the agent's UI (Operations v2 sends the store nothing)", "shopper", null, op);
  const before = (await orders()).length;
  const p2 = await A.call(null, Date.now() + 10 * 60_000);
  await L.step("Agent asks again 10 min later without an approval", "agent", p2, op, { new_orders_created: (await orders()).length - before });
  const exp = Date.parse(p2.structuredContent.operation.expires_at);
  const p3 = await A.call(approvalFor(p1), exp + 1000);
  await L.step("A late approval for the declined revision after it expired", "agent", p3, op, { new_orders_created: (await orders()).length - before });
  L.c.verdict = !orderIdOf(p2) && !orderIdOf(p3) ? "PASS (no order, nothing charged); status 'denied' not exposed — the store never learns of the decline" : "FAIL";
});

it("case 4a: withdrawal during payment, before the provider confirms", async () => {
  await setPrice("15.00");
  const A = agent("user-case4a");
  const L = caseLog("4a", "Withdrawal during payment, before provider confirms", "cancelled, no charge");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("Shopper approves -> order placed with pay link", "agent", p2, op);
  const pay = await startPayment(L.order!);
  await L.step("Shopper starts payment on the store's pay page (Cheque test method; no provider confirmation)", "shopper", null, op, { pay_page: pay });
  const p3 = await A.call(approvalFor(p1));
  await L.step("Shopper withdraws; agent re-sends the approval (v2 has no withdraw for a performed operation)", "agent", p3, op);
  await storeCancels(L.order!);
  await L.step("Store cancels the order on the shopper's withdrawal (via WooCommerce)", "merchant", null, op);
  const p4 = await A.call(approvalFor(p1));
  await L.step("Agent re-sends the approval to read the outcome", "agent", p4, op);
  const st = await orderState(L.order!);
  const late = await providerConfirms(L.order!);
  await L.step("4a-late: the provider's confirmation arrives AFTER the cancel (SIMULATED: WC_Order::payment_complete, as a gateway webhook calls it)", "provider (simulated)", null, op, { payment_complete: late });
  const p5 = await A.call(approvalFor(p1));
  await L.step("4a-late: agent re-sends the approval", "agent", p5, op);
  L.c.verdict = st?.status === "cancelled" && !st.is_paid ? "PASS (cancelled, no charge); withdrawal has no protocol path — the store had to cancel it itself" : "FAIL";
});

it("case 4b: withdrawal after the provider confirmed", async () => {
  await setPrice("15.00");
  const A = agent("user-case4b");
  const L = caseLog("4b", "Withdrawal after provider confirmed", "order stands (processing); withdrawal can only lead to a refund");
  const p1 = await A.call(null);
  const op = p1.structuredContent.operation.operation_id;
  const p2 = await A.call(approvalFor(p1));
  L.setOrder(orderIdOf(p2));
  await L.step("Shopper approves -> order placed with pay link", "agent", p2, op);
  const pay = await startPayment(L.order!);
  await L.step("Shopper starts payment (Cheque test method)", "shopper", null, op, { pay_page: pay });
  const pc = await providerConfirms(L.order!);
  await L.step("Provider confirms (SIMULATED: WC_Order::payment_complete with a test transaction id, as a gateway webhook calls it)", "provider (simulated)", null, op, { payment_complete: pc });
  const p3 = await A.call(approvalFor(p1));
  await L.step("Shopper withdraws; agent re-sends the approval", "agent", p3, op);
  const ref = await woo.call<any>(`/wp-json/wc/v3/orders/${L.order}/refunds`, { method: "POST", body: { amount: (await orderState(L.order!))!.total, reason: "Shopper withdrew after payment (test)", api_refund: false } });
  await L.step("Store refunds (manual refund record, no gateway call)", "merchant", null, op, { refund_id: ref.data.id });
  const p4 = await A.call(approvalFor(p1));
  await L.step("Agent re-sends the approval to read the outcome", "agent", p4, op);
  const s3 = L.c.steps[2]?.woo_order;
  L.c.verdict = s3?.status === "processing" && s3?.is_paid && p4.structuredContent?.outcome?.status === "refunded" ? "PASS (processing after confirmation; withdrawal only via refund)" : "CHECK";
});

it("case 5: timeout, outcome unknown", async () => {
  await setPrice("15.00");
  const L = caseLog("5", "Payment timeout, outcome unknown", "order stays pending payment until the provider's webhook settles it");
  for (const [sfx, settle] of [["a", "success"], ["b", "failure"]] as const) {
    const A = agent(`user-case5${sfx}`);
    const p1 = await A.call(null);
    const op = p1.structuredContent.operation.operation_id;
    const p2 = await A.call(approvalFor(p1));
    L.setOrder(orderIdOf(p2));
    await L.step(`5${sfx}: shopper approves -> order placed`, "agent", p2, op);
    await L.step(`5${sfx}: shopper submits payment; the provider's answer never arrives (no callback sent)`, "shopper", null, op);
    await helper("backdate", { order: L.order!, seconds: 61 * 60 });
    const cron = await helper("cancel_unpaid");
    const p3 = await A.call(approvalFor(p1));
    await L.step(`5${sfx}: 61 min later, WooCommerce cleanup ran; agent re-sends the approval`, "agent", p3, op, { cleanup: cron });
    const pc = settle === "success" ? await providerConfirms(L.order!) : (await providerFails(L.order!), { status: "failed via REST" });
    await L.step(`5${sfx}: provider webhook settles it: ${settle} (SIMULATED: ${settle === "success" ? "WC_Order::payment_complete" : "status failed via WooCommerce REST"})`, "provider (simulated)", null, op, { provider: pc });
    const p4 = await A.call(approvalFor(p1));
    await L.step(`5${sfx}: agent re-sends the approval to read the outcome`, "agent", p4, op);
  }
  const st = L.c.steps.filter((s: any) => s.step.includes("61 min")).map((s: any) => s.woo_order?.status);
  L.c.verdict = st.every((s: string) => s === "pending") ? "PASS (stays pending until settled)" : "FAIL";
});

// Store-page confirmation (Draft 1.1 #confirmation, on Scelto's #74 store-page approval): on only for these cases. The
// verifier's evidence is SIMULATED by recording it on the operation as the evidence endpoint does after checking it.
const ASSURE = (on: boolean) => {
  if (on) {
    process.env.POPPY_APPROVAL_ASSURANCE = STORE.key;
    process.env.POPPY_ASSURANCE_VERIFIERS = JSON.stringify([{ iss: "https://verifier.test", jwks_uri: "https://verifier.test/jwks.json", start_url: "https://verifier.test/start", test: true }]);
    process.env.POPPY_ASSURANCE_MIN = "0";
  } else for (const k of ["POPPY_APPROVAL_ASSURANCE", "POPPY_ASSURANCE_VERIFIERS", "POPPY_ASSURANCE_MIN"]) delete process.env[k];
};
const evidenceIn = (id: string) => {
  const op = db.ops.get(id)!;
  op.assurance = { ...(op.assurance as object), evidence: { iss: "https://verifier.test", jti: `att_${id.slice(-6)}`, acr: "https://facesign.ai/approval-assurance/acr/affirmed", iat: Math.floor(Date.now() / 1000), accepted_at: new Date().toISOString(), jwt: "(simulated)" } };
};

it("case C1: store-page confirmation, pending -> done -> order", async () => {
  await setPrice("15.00");
  ASSURE(true);
  try {
    const A = agent("user-caseC1");
    const L = caseLog("C1", "Store-page confirmation: pending, then done", "pending until the shopper answers on the store's page; done (record, no claims) once they have; then the order");
    const p1 = await A.call(null, Date.now(), true);
    const op = p1.structuredContent.operation.operation_id;
    await L.step("Agent proposes; the store asks the shopper on its own page", "agent", p1, op);
    const p2 = await A.call(approvalFor(p1), Date.now(), true);
    await L.step("Agent sends the approval before the shopper answered", "agent", p2, op);
    evidenceIn(op);
    await L.step("Shopper confirms on the store's page (SIMULATED verifier evidence recorded)", "shopper", null, op);
    const p3 = await A.call(approvalFor(p1), Date.now(), true);
    L.setOrder(orderIdOf(p3));
    await L.step("Agent sends the approval again", "agent", p3, op);
    await storeCancels(L.order!);
    await L.step("Cleanup: test order cancelled", "harness", null, op);
    L.c.verdict = p1.structuredContent.operation.confirmation?.status === "pending" && p2.structuredContent?.operation?.confirmation?.status === "pending" && p3.structuredContent?.confirmation?.status === "done" && orderIdOf(p3) ? "PASS (pending -> done with record; one order)" : "FAIL";
  } finally {
    ASSURE(false);
  }
});

it("case C2: store-page confirmation, price change after the shopper confirmed", async () => {
  await setPrice("15.00");
  ASSURE(true);
  try {
    const A = agent("user-caseC2");
    const L = caseLog("C2", "Store-page confirmation: facts changed", "the confirmation ends as failed / facts_changed; nothing ordered; the new revision has its own confirmation");
    const p1 = await A.call(null, Date.now(), true);
    const op = p1.structuredContent.operation.operation_id;
    await L.step("Agent proposes; the store asks the shopper on its own page", "agent", p1, op);
    evidenceIn(op);
    await L.step("Shopper confirms on the store's page (SIMULATED verifier evidence recorded)", "shopper", null, op);
    await setPrice("18.00");
    await L.step("Merchant changes the price 15.00 -> 18.00", "merchant", null, op);
    const before = (await orders()).length;
    const p2 = await A.call(approvalFor(p1), Date.now(), true);
    await L.step("Agent sends the approval for the confirmed (old) revision", "agent", p2, op, { new_orders_created: (await orders()).length - before });
    L.c.verdict = p2.structuredContent?.approved?.confirmation?.status === "failed" && p2.structuredContent?.approved?.confirmation?.reason === "facts_changed" && p2.structuredContent?.operation?.confirmation?.status === "pending" && !orderIdOf(p2) ? "PASS (failed / facts_changed, nothing ordered, new revision pending)" : "FAIL";
    await setPrice("15.00");
  } finally {
    ASSURE(false);
  }
});

it("case C3: store-page confirmation, no answer before expires_at", async () => {
  await setPrice("15.00");
  ASSURE(true);
  try {
    const A = agent("user-caseC3");
    const L = caseLog("C3", "Store-page confirmation: expired", "the confirmation ends as expired; nothing ordered");
    const p1 = await A.call(null, Date.now(), true);
    const op = p1.structuredContent.operation.operation_id;
    await L.step("Agent proposes; the store asks the shopper on its own page", "agent", p1, op);
    const exp = Date.parse(p1.structuredContent.operation.expires_at);
    const before = (await orders()).length;
    const p2 = await A.call(approvalFor(p1), exp + 1000, true);
    await L.step("Agent sends the approval 1 s after expires_at; the shopper never answered", "agent", p2, op, { new_orders_created: (await orders()).length - before });
    L.c.verdict = p2.structuredContent?.reason === "answer_expired" && p2.structuredContent?.approved?.confirmation?.status === "expired" && !orderIdOf(p2) ? "PASS (answer_expired; confirmation expired; nothing ordered)" : "FAIL";
  } finally {
    ASSURE(false);
  }
});

it("save", async () => {
  results.finished_at = new Date().toISOString();
  results.final_orders = await orders();
  writeFileSync("./results/128-woo-run-2026-12-14-128build.json", JSON.stringify(results, null, 2));
});
