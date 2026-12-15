# Runs: scelto-poppy-128-woo-runs

All runs are author-produced, Mode A. The runner wrote the implementation under test, the harness, the store rows and the mapping of the aeoess v2.2 cases, and judged every verdict. These records are not independent and do not establish conformance for any implementation.

## Environment

- macOS, arm64, one machine. Node 22, vitest 5.1.2 (as printed by the run log). Each run is one vitest file.
- WordPress Playground CLI 2.0.22, PHP 8.3, WordPress latest at run time (resolved to 7.2), WooCommerce latest from wordpress.org at run time (version not recorded). Booted from `harness/blueprint.json` on a loopback port, with `harness/mu-plugins/test128.php` loaded. The WooCommerce REST API is called over HTTP with a throwaway local key.
- Cheque enabled as the only payment method. No payment provider.
- The operations table is in memory (a mock with the same shape as Scelto's unit tests). The order code under test is imported from a checkout of Scelto's private repository at the listed commit.
- The agent is called directly with a test Personal Agent identity (`https://personal-agent.test/agent.json`), one user per case. Session signing is not exercised.
- `POPPY_OUTCOME_CACHE_MS`: the outcome cache was added in `156403c`. Runs 03, 04, 06, 08 and 09 set it to 0, so every read is live, except the T5b-cache case in runs 03, 04 and 08. Run 05 uses the production default (30 s). Run 02 does not record the setting. Run 01 predates the cache.

## Runs

Times are UTC on 2026-12-14. "Harness" names the published, sanitised file. Where the file that drove the run differed from it, the difference is stated.

| run | file | code under test | harness | started | finished | cases |
|---|---|---|---|---|---|---|
| 01 | `runs/01-scelto-rows-bce1c0e.json` | `bce1c0e`, before the fixes | `harness/run128.test.ts` | 03:03:28 | 03:03:52 | rows 1 to 5 (6) |
| 02 | `runs/02-scelto-rows-156403c.json` | `156403c` (not recorded in the file; see CANDIDATE.md) | same file as run 01 | 03:09:16 | 03:09:41 | rows 1 to 5 (6) |
| 03 | `runs/03-aeoess-v2.2-156403c.json` | `156403c` | `harness/runv22.test.ts` | 08:58:01 | 08:59:30 | v2.2, 18 cases + extras (23) |
| 04 | `runs/04-aeoess-v2.2-613b72c-raw.json` | `613b72c` | `runv22.test.ts` with only the code label and output path changed | 09:08:20 | 09:09:50 | as run 03, raw |
| 05 | `runs/05-scelto-rows-613b72c-default-cache.json` | `613b72c`, 30 s outcome cache | `run128.test.ts` with only the output path changed | 09:09:59 | 09:10:28 | rows 1 to 5 (6) |
| 06 | `runs/06-scelto-rows-613b72c.json` | `613b72c` | as run 05 | 09:12:06 | 09:12:31 | rows 1 to 5 (6) |
| 07 | `runs/07-paid-order-unknown-outcome-b99906a.json` | working tree committed as `b99906a` | `harness/runpaid-unknown.test.ts` | 14:38:22 | 14:40:02 | C0, P1 to P7 (8) |
| 08 | `runs/08-aeoess-v2.2-cbaf6be.json` | `cbaf6be` | `harness/runv22-cbaf6be.test.ts` | 14:45:57 | 14:47:29 | as run 03 (23) |
| 09 | `runs/09-scelto-rows-cbaf6be.json` | `cbaf6be` | `harness/run128-cbaf6be.test.ts` | 14:48:20 | 14:48:52 | rows 1 to 5 + C1 to C3 (9) |

Vitest exit for runs 08 and 09, from the kept logs: 1 file passed, 25 tests and 11 tests passed. The tests record results; a passing test does not mean a matching verdict. Logs for runs 01 to 07 were not kept.

## Results: Scelto rows

| row | 01 `bce1c0e` | 02 `156403c` | 06 `613b72c` | 09 `cbaf6be` |
|---|---|---|---|---|
| 1 price change | PASS on behaviour; no reason code, a replayed stale approval gets no change list | PASS | PASS | PASS, refused as `stale_revision` with a new revision and `changes` |
| 2 expiry | PARTIAL: late approval refused, but read as a fresh proposal, not expired; API-created unpaid orders are not released by WooCommerce's 60-minute cleanup | PASS for the approval | PASS for the approval | PASS for the approval, refused as `answer_expired`; unpaid order still not auto-released |
| 3 deny | PASS on outcome; a decline never reaches the store on v2 | PASS | PASS | PASS |
| 4a withdrawal before confirmation | PASS on the main path. **Finding (4a-late):** the late confirmation made the order paid; the answer said "cancelled before payment. Nothing was charged" | PASS: "was paid after it had been cancelled: 19.90 USD was charged. The store should refund it", `late_payment: true` | PASS | PASS |
| 4b withdrawal after confirmation | PASS for the order. **Finding:** after the refund the answer still said "paid" | PASS: "paid and then refunded" | PASS (run 05 with the 30 s cache: the read right after the refund still said "paid"; recorded as CHECK) | PASS |
| 5 provider never answers | PASS | PASS | PASS | PASS |
| C1 confirmation pending, then done | | | | PASS |
| C2 confirmation, facts changed | | | | PASS against the draft (see the superseded expectation in CANDIDATE.md) |
| C3 confirmation expired | | | | PASS |

## Results: aeoess v2.2

Verdict vocabulary is the runner's: MATCH, PARTLY MATCH, DIFFERS, NOT APPLICABLE, NOTE, GAP. Run 04 wrote no verdicts; the T6 and T7 order-creation entries for it were checked by hand.

| case | 03 `156403c` | 04 `613b72c` | 08 `cbaf6be` |
|---|---|---|---|
| T0 | MATCH | | MATCH |
| T1 | MATCH, no reason code | | MATCH, `stale_revision` |
| T2 | NOT APPLICABLE | | NOT APPLICABLE |
| T3 | DIFFERS: hold not visible to the agent | | MATCH: `payment: held` |
| T3b | MATCH | | MATCH |
| T4 | NOT APPLICABLE | | NOT APPLICABLE |
| T4-alt (extra) | MATCH, refused `withdrawn` | | MATCH |
| T5 | DIFFERS: hold not visible; the withdrawal never reaches the store | | PARTLY MATCH: hold visible; a cancel while held sets `hold_release_required`; the withdrawal still never reaches the store |
| T5b | MATCH; `late_payment` dropped after the refund; no history | | MATCH; `late_payment` kept after the refund; `history[]` returned |
| T5b-cache (extra) | NOTE: up to 30 s of "waiting for payment" after a change | | NOTE, unchanged |
| T6 order creation | DIFFERS: "Nothing was ordered", the retry made a second order | one order; "may have created the order"; retry adopts it | MATCH |
| T6 payment | MATCH (partly): pending, never "nothing charged" | | MATCH (partly) |
| T7 order creation | DIFFERS: as T6 | one order; retry adopts it | MATCH |
| T7 payment | MATCH | | MATCH |
| T8 | NOT APPLICABLE | | NOT APPLICABLE |
| T9 | NOT APPLICABLE | | NOT APPLICABLE |
| G1 | MATCH, no explicit expired reason | | MATCH, `answer_expired` |
| G2 | DIFFERS: replayed the first order | | MATCH, `operation_already_executed` |
| G3 | DIFFERS: inconsistency not recorded | | DIFFERS, unchanged |
| G4 | MATCH | | MATCH |
| G5 | DIFFERS: as G3 | | DIFFERS, unchanged |
| G6 | DIFFERS: as G3 | | DIFFERS, unchanged |
| X1 (extra) | GAP: an authorisation after the cancel was not flagged | | MATCH: `hold_release_required` |

The reference checker in the gist, `python3 -I check.py --mutants` on our copy at the pinned revision, printed `18/18 cases match` and `17/17 v2.1 cases carried over unchanged` and caught all 17 mutants (exit 0). That run checks the cases against their own reference model, not our store.

## Results: agent-paid rows (run 07)

All checks in C0 and P1 to P7 held: no reversal while the order may exist, one charge, a retry adopts the one order, refund only once no order exists after `SETTLE_MS` (300 s, passed on the clock), void (not refund) for an authorisation whose order never appeared.

## Digests

Published files are pinned in `CHECKSUMS.sha256`. Before sanitising, the files Scelto keeps had these digests:

| published as | sha256 of the unsanitised file |
|---|---|
| runs/01 | `7c9185eb1694c26f1bf3e569d2b58c8fb69d920dfbaa3c62dfe4d4696a567a4d` |
| runs/02 | `75ed20b77cbaf77f08810bcb77e36725d8bde8d3e80ae9ac7f257d6279b08928` |
| runs/03 | `8c82984816047578f3030e6e7444d92e2934e9a4e5d7f231fc7ddc7c266cf241` |
| runs/04 | `2fc38f8d06de8a760b9e8d4ee08efb35d496801f73c07dabcaad510abe5e3127` |
| runs/05 | `087a8010459f9f8c3cb0f7b8b538e9fcbb40b6ff6f825fc7f82a94cbb0e2d36d` |
| runs/06 | `ba0cd64c4c671428b8f9cda8e6858137e1e91e9c320ccc3bddc95986ccd5751f` |
| runs/07 | `6fed39f0d7356d30363a9ee064ef1b4d6a802b154decac7d57e20843b68a111e` |
| runs/08 | `5fbc5470ffebf8b340a83b89961ff3b5c1432e15db1ab6beafd342a537748be6` |
| runs/09 | `af4bb299640b32f1cde894beb206817a40394aaed458ea0ba7264c38a32d852c` |
| harness/run128.test.ts (runs 01, 02) | `f18180add9aa3a9262116400afd459ba9c159233972e04cae9a4a39c579bbc4f` |
| run128 variant (runs 05, 06) | `cea098073982d35ecf54da40c028286c9d336e38f11b5953cc5a9c5358ad0ab8` |
| harness/run128-cbaf6be.test.ts | `6f9b4a0dc00dbd84582c1947893eb3b1e1e56de068f026558afab8dadfc08c16` |
| harness/runv22.test.ts (run 03) | `8a5fcec343239af07d05ca33db4a5f31b141caa7ff91ef7631017d4de01c5b49` |
| runv22 variant (run 04) | `5a13196210fdece0f63e175f95c6bbce56ce534627ae341c644212e0ff7e894e` |
| harness/runv22-cbaf6be.test.ts | `420f31efed30afbfaa469a97dec318c7b0f39f663efb6a77c4dc4b5795da6be6` |
| harness/runpaid-unknown.test.ts | `c0b2336055aac71a9ad02118bc69163ef5f8c9efb4c3cb5a56bce98f1c18a4cd` |
| harness/blueprint.json | `9f7bdda4fbed2dc229c4def30439f7834fbf0a4b62170075b974b5b68c7ffee5` |
| harness/mu-plugins/test128.php | `2efdf86e387500a986c7f107ab2875838710729f0cc52d2a17219db18d7bbbb5` |

These are the files as kept after the runs. They establish byte identity with a copy Scelto may share later, not what ran.
