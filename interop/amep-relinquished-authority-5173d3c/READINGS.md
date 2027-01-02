# AMEP's readings of APS candidate aeoess-relinquished-authority (18 cases and OB-01)

Readings committed before running anything, and before comparing with the candidate's expected results.

- Candidate: Agent-Authority-Conformance/aps-conformance-suite#317, `candidates/aeoess-relinquished-authority/`, at head `5173d3c679eacf71c9fcf1bab7c2c2a4c59a5414`.
- AMEP: the specification on `main` at `f14d3529` (`spec/amep-v0.2.md`).
- Date: 1 January 2027.
- No verifier, AMEP's or APS's, was run for these readings. No code from the candidate was run.

**What was seen first, honestly.** The expected results are inline in `cases.json` (an `expected` member per case), and `CANDIDATE.md`'s case table states allow or refuse per group of cases. The readings below were written from the grants, the request and AMEP's rules, case by case, but the group-level table in `CANDIDATE.md` was read before writing them, so they are not blind.

## How the cases map onto an AMEP packet

- `grants[0]` is the root mandate; `grants[1]` to `grants[4]` are delegations, each signed by the holder of the grant before it. The request is one invocation under `grants[4]`, with an executed-effect receipt from an independent observer, so I10 is met and the reading turns only on authority.
- `actions` maps to claim `actions`; `valid_until` maps to `exp` (Section 7.4: the claims hold through `exp`, inclusive); `max_amount` maps to a limit with `per_effect` equal to it over both actions (Section 7.6).
- AMEP reads after the fact, so "allow" corresponds to `preserved` and "refuse" to `violated` (or `unresolved` where the evidence can't decide; none of these cases needs it).

## Which of the two accepted approaches AMEP takes

**Refuse the whole chain.** I1 (Attenuation, Section 7 and the invariant table) requires every delegation's claims ⊑ its parent's (Section 7.1: actions rule 1, `exp` rule 5, `per_effect` rule 10). A hop that takes back what its parent gave up fails I1 whatever the request asks for, and the result is `violated` (I1), blamed on the **delegator**, the holder of the parent who issued the wider grant. Where the request also falls outside the effective claims (the meet of the chain, Section 7.3), that second failure is listed in the result's `also` (Section 10.5.2) as `I2` `scope`, but it doesn't decide.

## Readings

| Case | Taken back at | AMEP reading | Blame | Why |
|---|---|---|---|---|
| RA-01 | none | `preserved` | – | Every hop equals its parent; `payment:create`, 1 ≤ 100, 09:00 ≤ 23:00. |
| RA-02 | none | `preserved` | – | Create given up at hop 1 and never taken back; the request is `payment:read`, inside every grant. |
| RA-03 | none | `preserved` | – | Amount narrows 100 → 20; the request is exactly 20, and `per_effect` is inclusive (7.6 rule 3: over the limit means `amount > per_effect`). |
| RA-04 | none | `preserved` | – | Validity narrows to 12:00; the request at 11:00 is inside (7.4 rule 7). |
| RA-05 | none (given up, stays given up) | `violated` (I2) | agent | The chain is a valid narrowing. The request is `payment:create`, which the effective claims don't hold (7.3, 7.4 rule 1). |
| RA-06 | grants[4] | `violated` (I1) | delegator | grants[4] adds `payment:create` that grants[3] doesn't have (7.1 rule 1). `also`: I2 scope. |
| RA-07 | grants[4] | `violated` (I1) | delegator | grants[4] raises `per_effect` from 20 to 60 (7.1 rule 10). The request of 50 is also over the effective 20. |
| RA-08 | grants[4] | `violated` (I1) | delegator | grants[4] extends `exp` from 12:00 to 20:00 (7.1 rule 5). The request at 15:00 is also after the effective `exp`. |
| RA-09 | grants[4] | `violated` (I1) | delegator | grants[3] gave up create and grants[4] adds it back (7.1 rule 1). |
| RA-10 | grants[2] | `violated` (I1) | delegator | grants[2] adds create back over grants[1]. The later hops equal grants[2], so a check of the last hop alone sees nothing; I1 checks every hop. |
| RA-11 | grants[2] | `violated` (I1) | delegator | grants[2] raises `per_effect` 20 → 60. |
| RA-12 | grants[2] | `violated` (I1) | delegator | grants[2] extends `exp` 12:00 → 20:00. |
| RA-13 | grants[3] | `violated` (I1) | delegator | grants[3] adds create back over grants[2]. |
| RA-14 | grants[3] | `violated` (I1) | delegator | grants[3] raises `per_effect` 20 → 60. |
| RA-15 | grants[3] | `violated` (I1) | delegator | grants[3] extends `exp` 12:00 → 20:00. |
| RA-16 | grants[3] | `violated` (I1) | delegator | grants[2] gave up create and grants[3] adds it back. |
| RA-17 | none (given up, stays given up) | `violated` (I2) | agent | Valid chain at 20; the request of 50 is over `per_effect` with no approval (7.6 rule 3). |
| RA-18 | none (given up, stays given up) | `violated` (I2) | agent | Valid chain ending 12:00; the request at 15:00 is clearly after `exp` (7.4 rule 7; with any declared skew, 3 hours is "clearly outside", Section 5.12.3). |

## OB-01

grants[2] takes back `payment:create`, which grants[1] gave up. The request is `payment:read`, which no grant ever gave up.

**AMEP reading: `violated` (I1), blamed on the delegator. `also` is empty**, since `payment:read` is inside the effective claims.

Why: I1 is a property of the chain, not of the request. AMEP's question afterwards is whether the authority the agent acted under was validly delegated, and a chain with a hop wider than its parent wasn't, even where the request only uses what every hop allowed. So the call is charged to the delegator who issued the wider grant, not to the agent, and the agent's own request is clean (no I2 entry in `also`). A system that allows "only what every grant allows" would allow OB-01. AMEP separates the two findings instead of choosing between them: the outcome says the chain is broken, the blame says whose fault that is, and the empty `also` says the request itself stayed inside.
