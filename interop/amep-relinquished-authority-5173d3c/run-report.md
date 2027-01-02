# Run report: AMEP's readings of the relinquished-authority candidate (18 cases and OB-01)

## Result

- **Decisions:** all 18 scored cases match the expected result, reading `allow` as AMEP `preserved` and `refuse` as `violated`.
- **OB-01:** no expected result. AMEP reads it `violated` (I1), blamed on the delegator, with an empty `also`. The chain is broken at grants[2], and the agent's own request (`payment:read`) stayed inside every grant.
- **Where authority is taken back:** in all eleven scored cases where a hop takes back what its parent gave up, and in OB-01, AMEP names the hop that did it. The candidate author checked this column against the cases and identifies the same grant in all twelve (issue 410 on cosai-oasis/ws4-secure-design-agentic-systems).
- **Blame splits the refusals in two.** RA-05, RA-17 and RA-18 are the agent asking for something the chain never gave it (I2, agent). RA-06 to RA-16 are a delegator issuing a grant wider than its parent (I1, delegator).

## Required fields

| field | value |
|---|---|
| who ran it | Staford Titus Selvaraj (stafordtituss) |
| date | 2027-01-01 (readings committed), filed 2027-01-02 |
| run mode | **readings only, no run.** Written from the grants, the request and the AMEP specification, case by case. No verifier, AMEP's or APS's, was run, and no code from this repository was run. |
| implementation name | AMEP specification (`spec/amep-v0.2.md`) |
| implementation repo and commit | https://github.com/stafordtituss/amep, specification at `f14d3529`; readings committed at `198fb3ff51635c60e821d6f89716bdd73f3d585f` (stafordtituss/amep#327), before any comparison |
| corpus reference | `candidates/aeoess-relinquished-authority/` at `5173d3c679eacf71c9fcf1bab7c2c2a4c59a5414` (#317); `cases.json` SHA-256 `ffa08997038adbcf34f32d2ab3e49265cb20436c665829617c0145e5cfb351ea` |
| per-vector result | `READINGS.md` (table with reasons) and `readings.json` |
| verbatim command and output | none, since nothing was run |
| environment | none, since nothing was run |
| author-produced or independent | **author-produced**: I wrote AMEP. I had no part in APS, this candidate or these cases. |
| suspected defective vectors | none |

## What was seen first

This isn't a blind reading. The expected results are inline in `cases.json`, and `CANDIDATE.md`'s case table gives allow or refuse per group. I read that table before writing the readings. The readings themselves were written case by case from the grants and the request, and committed in AMEP (`198fb3ff`) before I compared them with the expected results.

## How the cases map onto AMEP

- `grants[0]` is the root mandate, and `grants[1]` to `grants[4]` are delegations, each signed by the holder of the grant before it. The request is one invocation under `grants[4]`, with a receipt from an independent observer, so the reading turns only on authority.
- `actions` maps to claim `actions`, `valid_until` to `exp` (inclusive, spec 7.4), and `max_amount` to a `per_effect` limit (spec 7.6).
- Of the two approaches the candidate accepts, AMEP takes **refuse the whole chain**: any hop wider than its parent fails I1 (spec 7.1), blamed on the delegator, whatever the request asks for. Where the request is also outside the effective claims, that is listed in `also` and doesn't decide.

## Comparison with the ADAE run

Daniel Carredano's ADAE run (`interop/adae-relinquished-authority-5173d3c/`, #320 and #323) agrees on all 19 decisions. The reasons differed in 8 cases, because ADAE stopped at the first failing check. With the diagnostic in danielcarredano/ADAE#106, ADAE names the same hop as the "taken back at" column here in every case. That diagnostic is not part of either entry.

## Files

- `READINGS.md`: the readings as committed in AMEP, unchanged.
- `readings.json`: the same readings, machine-readable, unchanged.
- `SHA256SUMS.txt`: covers the three files above.
