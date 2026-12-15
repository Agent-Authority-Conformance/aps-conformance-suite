# Candidate: scelto-poppy-128-woo-runs

Runs of a store's order code against the approval and transaction cases discussed in personal-agent-protocol#128: Scelto's own WooCommerce rows, and the candidate transition cases v2.2 by Tymofii Pidlisnyi (Agent Passport System). The record keeps the original findings, the fixes, and the reruns after each fix, with their limits. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and adds nothing to the lab's schema, failure classes or verifier behavior.

## Submitter

Daniel, Scelto (GitHub `getscelto`). Scelto wrote the store rows, the harness, the mapping of the v2.2 cases to store events, the implementation under test and every verdict in this directory. The v2.2 cases and their reference checker are Tymofii Pidlisnyi's work. He added the late-payment finding from our first run to them as T5b, with credit, and asked for these runs to be recorded here ([comment 7706135099](https://github.com/personal-agent-protocol/personal-agent-protocol/issues/128#issuecomment-7706135099)).

## Normative target

- The `operations` extension, version 2, as defined in Poppy 0.3: [`content/versions/0.3/extensions/operations.mdx`](https://github.com/personal-agent-protocol/personal-agent-protocol/blob/cf1434d7d2ac38484842b1f938cc4b066ed49400/content/versions/0.3/extensions/operations.mdx) (last commit touching the file `cf1434d`, sha256 `fe41e0f9...b614db`). In this version the approval travels with the attempt, and there is no answer, decline or withdrawal message to the Company.
- The field set proposed in #128 for a Company's own confirmation step (status, `reason: facts_changed`, `record`) and the refusal reasons `stale_revision`, `answer_expired` and `operation_already_executed`, as drafted by Scelto at [`getscelto/personal-agent-protocol@0de09f6`](https://github.com/getscelto/personal-agent-protocol/commit/0de09f60ffd9d7fb17177248e32103507611e50f). This is draft text, not adopted text. Rows C1 to C3 and the refusal reasons in runs 08 and 09 follow it.
- The candidate transition cases v2.2 for #128, [gist 0cdb83b0](https://gist.github.com/aeoess/0cdb83b0ba1d9a46f6c196214cc59e8b) at revision `7f7956f9ce336a374588b7f664c427db976f2a4f`, labelled by their author "not PAP conformance cases". File digests are in `vectors.json`. The expected results for the store rows are Scelto's own and are not shared conformance expectations.

## Source

- Implementation under test: Scelto's production order code (Operations v2 `create_order` on WooCommerce), in a private repository. Pinned by commit: `bce1c0e` (before the fixes), `156403c`, `613b72c`, `b99906a`, `f097b7d`, `cbaf6be`. The commits form one line, each the ancestor of the next. No private source is included. The code cannot be inspected or rerun by a third party, which is the main limit of this record.
- Harness: `harness/`, sanitised copies of the vitest files that drove each run, the Playground blueprint and the local test-only mu-plugin. Local paths to the private source are replaced with `<SCELTO_SRC>`, and the throwaway local API key, secret and helper token with placeholders. The harness imports the private code and does not run without it.
- Results: `runs/`, the result files as written by the harness, sanitised as listed under "Redactions".

## License

Every file in this directory is Apache-2.0, contributed by Scelto. Nothing from the v2.2 gist is copied here, because the gist carries no license statement. Case ids from the gist are cited by name.

## What the cases test

Scelto's store rows (`vectors.json`, `scelto_rows`):

| row | question | expected (Scelto's) |
|---|---|---|
| 1 | price changes after the proposal, then the old approval arrives | refused; nothing ordered or charged at either price without a new approval; an order keeps its approved total |
| 2 | approval 1 s after `expires_at`; unpaid order left 61 min | late approval refused; nothing charged |
| 3 | shopper declines in the agent | no order, nothing charged |
| 4a | withdrawal during payment, store cancels; then (4a-late) the provider confirms after the cancel | cancelled, nothing charged; a late confirmation must be reported as a charge after cancel, not as "nothing was charged" |
| 4b | withdrawal after the provider confirmed | order stands; only a refund undoes it; reported as refunded |
| 5 | the provider's answer never arrives | order stays pending until settled |
| C1 to C3 | store-page confirmation: pending then done, facts changed, expired | as the draft field set |

The aeoess v2.2 cases (T0 to T9, G1 to G6, 18 cases including T5b) were each mapped to store events by the runner. The mapping is in `vectors.json` (`aeoess_v2_2.mapping`). T2, T4, T8 and T9 do not apply to a store order on Operations v2. Three runner extras were added: T4-alt (store-side withdrawal), T5b-cache (production cache setting) and X1 (an authorisation that lands after a cancel). T6 and T7 were each run twice, once for order creation and once for payment.

Supplementary rows P1 to P7 (run 07) cover the agent-paid path, where the payment is taken before the order is created.

## Findings, fixes and reruns

| finding | first seen | fix | rerun |
|---|---|---|---|
| A provider confirmation after a withdrawal-driven cancel made the order paid (WooCommerce accepts `payment_complete` on a cancelled order), while the store's answer still said "cancelled, nothing was charged". Row 4a-late, "row six" in #128, T5b in v2.2 | run 01, `bce1c0e` | `156403c`: re-read the outcome until it is final; report a late payment as a charge the store should refund; report refunds | run 02: "was paid after it had been cancelled: 19.90 USD was charged. The store should refund it" with `late_payment: true`; T5b MATCH in run 03 |
| After a refund, the answer still said "paid" (row 4b) | run 01 | `156403c` | run 02: "was paid and then refunded" |
| A lost or timed-out response to the order-creation request made the store say "nothing was ordered" and reset the operation, so the retry created a second order (T6 and T7, order creation) | run 03, `156403c` | `613b72c`: an order creation with no known outcome is unknown, reconciled by operation, never a second order | run 04: "may have created the order", retry adopts the one order; runs 06 and 08 |
| Same failure class on the agent-paid path, where the payment comes first: a payment must not be reversed while its order may exist | checked after the `613b72c` fix | `b99906a`: never reverse a payment while its order may exist | run 07: 8/8 rows as expected |
| Held payment not visible (T3, T5); no explicit refusal reasons (T1, G1); an attempt naming another revision of an executed operation replayed the first order (G2); the late-payment flag was dropped after a refund; no status history; an authorisation after a cancel was not flagged (X1) | run 03 | `f097b7d` and `cbaf6be`: confirmation status, explicit refusal reasons, held payments, kept conflicts and history | run 08: T1, T3, G1, G2 and X1 MATCH; T5b keeps `late_payment` after the refund and returns `history[]`; T5 partly |

Still open after run 08: G3, G5 and G6 (an order tagged with the operation but made outside it is not recorded as an inconsistency); T5 and T4 (Operations v2 has no withdrawal message); the 30 s outcome cache (T5b-cache, run 05).

## How to run

The runs cannot be repeated without Scelto's private code. What a third party can do:

1. Recompute the v2.2 reference checker on the gist at the pinned revision: `python3 -I check.py --mutants`. On our copy (sha256 as in `vectors.json`), Python 3.9.6, macOS arm64, 2026-12-15: `18/18 cases match`, `17/17 v2.1 cases carried over unchanged`, every mutant caught, exit 0. This checks the cases and their checker, not our store.
2. Stand up the same store with `harness/blueprint.json` in WordPress Playground, after replacing the placeholder key and secret, and add `harness/mu-plugins/test128.php` with a local token. Any store implementation can then be driven through the steps in `vectors.json`.
3. Ask Scelto to run your cases on the test store (hello@getscelto.com).

## Evidence

Author-produced only, Mode A. The runner wrote the implementation under test, the harness, the store rows and the mapping of the v2.2 cases, and judged every verdict. The v2.2 cases were written by someone else, but the record is not independent, because the implementation that supplies the outcome and the code that judges it are both the runner's. Run-by-run details, environment, commands and digests are in `RUNS.md`.

- 2026-12-14, runs 01 to 09, as listed in `RUNS.md`. Reported in #128: [original rows](https://github.com/personal-agent-protocol/personal-agent-protocol/issues/128#issuecomment-7687097298), [v2.2 results](https://github.com/personal-agent-protocol/personal-agent-protocol/issues/128#issuecomment-7702397033), [rerun](https://github.com/personal-agent-protocol/personal-agent-protocol/issues/128#issuecomment-7703123886).

No independent run yet.

## Known limitations

- **The test store.** WooCommerce in WordPress Playground, local and disposable. WooCommerce was the latest release from wordpress.org at run time; its exact version was not recorded. One store, one currency (USD), one or two products, flat shipping.
- **Test payments only.** No payment provider, no card and no money. "Payment started" is the order's real pay page submitted with the Cheque offline method. The provider's authorisation, confirmation and failure are simulated with the calls a gateway webhook makes. Hold detection from real gateway records (Stripe, WooPayments, PayPal, Square) is covered only by Scelto's unit tests, not by these runs.
- **Simulated callbacks and evidence.** Lost and timed-out responses are simulated by wrapping the client's fetch. Expiry is simulated by passing `expires_at + 1 s` as the clock, and WooCommerce's unpaid-order cleanup by backdating the order 61 minutes. For C1 to C3, the verifier's evidence is recorded on the operation as the evidence endpoint does after its checks. No verifier is contacted, so nothing about the shopper's identity is established.
- **In-memory operations table.** The production database is not touched. Session signing is not exercised, because it sits in the route before the order code.
- **One run per case.** No repetition and no timing distribution. A case that passed once is reported as passing once.
- **Outcome cache.** The store caches an order's outcome for 30 s in production. Runs set the cache to 0, so every read is live, except T5b-cache (run 08) and run 05, which use the production default. With the cache on, a read within 30 s of a pending read can still say "waiting for payment" after a cancel or a late payment, and in run 05 the read right after a refund still said "paid". It never says "nothing was charged" from the cache, because lapsed outcomes are not cached.
- **Unrecorded code label.** Run 02 does not record its commit in the file. It started 19 s after `156403c` was committed, and no other commit came between. Run 07 ran on the working tree that was committed as `b99906a` about two minutes after the run started. Its identity with `b99906a` is the runner's statement.
- **Run 04 is raw.** No per-case verdicts were written. The runner checked T6 and T7 by hand: one order each, and the answer says the outcome is unknown.
- **Superseded expectation.** C2 expects a confirmed revision to end as `failed` / `facts_changed` when the price changes after the shopper confirmed. After the run, #128 settled that an answered confirmation stays final and a later attempt on it is refused with `stale_revision`. C2 is kept as run. A rerun under the settled wording would be a new record.
- **Mapping is the runner's.** The v2.2 cases are abstract. Which store event stands for "commitment", "settlement" or "withdrawal" is our reading, and a different reading can change a verdict.
- **Not reproducible by others.** The implementation is private. The verdicts rest on the runner's statement and the published result files.

## Redactions

The result files and the harness are published with these changes, and nothing else:

- the local store address (loopback IP and port) is replaced with `store.test`, keeping the URL scheme;
- WooCommerce order keys in pay and order-received links are replaced with `wc_order_REDACTED`;
- the token in store-page approval links is replaced with `REDACTED`;
- the test store's site name is replaced with `Test Store`;
- private repository, branch and worktree names, private file paths and function names are replaced with neutral descriptions, and code labels with "Scelto production order code at commit ...";
- in the harness, the local test API key and secret, the helper's token and absolute local paths are replaced with placeholders, and the two local files that held them are not published.

Digests of the unsanitised result files, kept by Scelto, are listed in `RUNS.md`, so a copy shared later can be matched to this record.
