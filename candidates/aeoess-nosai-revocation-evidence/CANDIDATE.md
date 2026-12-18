# Candidate: aeoess-nosai-revocation-evidence

Thirteen cases on what revocation evidence lets a third party establish, plus a three-step follow-up to one of them. They were written by participants of [NOSAI-Federation/community discussion 2](https://github.com/NOSAI-Federation/community/discussions/2). This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and adds nothing to the lab's schema, failure classes or verifier behavior.

## Submitter

Tymofii Pidlisnyi (Agent Passport System) assembled the case map. The cases are the work of these contributors.

| contributor | contribution |
|---|---|
| Valentyn Rukhaylo (altrudev) | Expected results for all thirteen cases, fixtures for C, C-unordered and F2, the two recorded runs behind C-control, F and F2 |
| Pavlo Tvardovskyi (pipavlo82, ReceiptOS) | Signed timelines for A, B and D, new E3 notices, the inputs as arranged for E1 to E3, the three-step follow-up |
| Takao Sato (Poke-nushi, VATE) | The signed notices behind E1 and E2, the VATE readers, the follow-up's first description |

## Normative target

The expected results in `altrudev/revocation-evidence` at the commit below. They are the group's working expectations and not a published specification. Claim and result names belong to the sources.

## Source

| source | commit | license |
|---|---|---|
| [altrudev/revocation-evidence](https://github.com/altrudev/revocation-evidence/tree/72ec35b4207719eb6c628b92e34112a842b3f276/nosai) | `72ec35b4207719eb6c628b92e34112a842b3f276` | MIT |
| [pipavlo82/receiptos-verify](https://github.com/pipavlo82/receiptos-verify/tree/26625c62b913e57c58ac8ae980bd91f6d2469aff/research/nosai-revocation-v1) | `26625c62b913e57c58ac8ae980bd91f6d2469aff` | Apache-2.0 |
| [Poke-nushi/Verifiable-Agent-Trust-Envelope](https://github.com/Poke-nushi/Verifiable-Agent-Trust-Envelope/tree/0e40d3e7dcfe21c39d0cdc5c6a05701617c23df9) | `0e40d3e7dcfe21c39d0cdc5c6a05701617c23df9` | Apache-2.0 |

Nothing is copied here. `vectors.json` gives the path and SHA-256 of every file a case uses.

## License

This file and `vectors.json` are Apache-2.0. The linked files keep their own licenses.

## What the cases test

| case | situation | question |
|---|---|---|
| A | Work admitted and finished before the revocation | Is it left alone? |
| B | Admission after the revocation, no evidence of notice | Is it left unclassified? |
| C | Signed acknowledgment at log entry 41, admission at 42 | Is admission after notice established? |
| C-unordered | The same two records with nothing that orders them | Is the order left open? |
| C-control | Recorded run in which the approver refused two calls after the revocation | What do two refusals establish? |
| D | Admitted before the revocation, finished after it | Is it recognized as work in flight? |
| E1 | The manifest lists a notice that is missing | Is the history refused? |
| E2-consecutive, E2-sparse | The same notices under two numbering rules | Does the gap count only where the rule says so? |
| E3-notice3-only, E3-manifest-retained | The same replaced notice, with and without the original manifest kept by the reviewer | Can the replacement be detected? |
| F | Two effects after the revocation through a second approver | Does a complete log at one approver hide them? |
| F2 | The gate's own receipts for the same run | When was the work behind F admitted? |

**E3 follow-up.** It starts from `E3-manifest-retained`, which stays unchanged. Step 1 runs it as supplied. Step 2 uses the retained manifest as the input. Step 3 also restores the original signed notice 2. Step 3 checks that `first_revocation_sha256` equals the retained digest of notice 2 in the observation for notice 3 and in the `same-spki` lookup result.

## How to run

Fetch the files named in `vectors.json` at their commits and compare each SHA-256. Give the system under test only `evaluator_inputs`. Files under `reviewer_only` belong to the person checking the result. In both E3 cases the evaluator receives identical files, so a difference between the two results did not come from the supplied evidence. The expected files are public, so a run is blind only if the runner has not read them.

## Evidence

- Author-produced, 2026-12-15, cases A, B, D and E1 to E3 (eight comparisons). Reported by Pavlo Tvardovskyi, who wrote the comparison code and several of the fixtures ([comment](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20435454)).
- Author-produced, 2026-12-16, the five E cases and two controls on macOS, 14 outputs identical to Pavlo Tvardovskyi's. Reported by Takao Sato, who wrote the readers ([comment](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20438747)).
- Author-produced, 2026-12-16, the E3 follow-up on macOS and Linux. Reported by the same two people ([macOS](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20439343), [Linux](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20439522)).
- Author-produced, Mode B, 2026-12-15, C and C-unordered. Tymofii Pidlisnyi wrote a separate reader with the expected results already known ([comment](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20432603)).
- Author-produced, Mode B, 2026-12-16, the F2 gate excerpt only, meaning signatures, chain and final hash. Same runner and same condition ([comment](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20442087)).
- No APS implementation has been run on these cases.

## Changes after review

Valentyn Rukhaylo changed two expected results after the review of revision 0.1. The pin moved from `fc5e3009` to `72ec35b4`. The other files are unchanged between the two commits ([comment](https://github.com/NOSAI-Federation/community/discussions/2#discussioncomment-20449882)).

1. `C-unordered.expected.json` now gives `in_flight: unknown`. It gave `no`. The supplied records do not order the admission against the revocation or the acknowledgment.
2. `C-control.expected.json` now separates two findings. `refused_by_approver` is established by Umbrella's signed log. `enforced_by_gate` is not established, because a second approver was still on the gate and Umbrella answered first. Revision 0.1 pinned a file that gave `revocation_enforced: established`.

## Open: source reassessment of 17 December

On 17 December Valentyn Rukhaylo revised his published interpretation of both recorded runs ([REAL-RUN.md at `52333fbe`](https://github.com/altrudev/revocation-evidence/blob/52333fbeb54764ff754ea36eaaede190a083df1e/REAL-RUN.md)). In each run the revocation time was recorded only by the phone that signed it, without an independent witness to that time. The revised run files give `revocation_issued: NOT_ESTABLISHED (time_not_witnessed)` for both runs. For the run behind F and F2 they also give `no_effect_after_revocation: NOT_ESTABLISHED (effect_not_orderable)`.

The case files pinned here at `72ec35b` predate that reassessment and remain unchanged at the source's current head, `4051c93`:

- F and F2 retain `revocation_issued: established` and `no_effect_after_revocation: contradicted`. F2 also retains its earlier `post_revocation_admission_without_notice` classification and its `must_not` assertion that both calls were admitted after revocation.
- C-control retains `revocation_issued: established`.

This note records the discrepancy without changing the candidate's pinned fixtures or expected results. The affected historical expectations must not be presented as agreement with the source's revised interpretation. Once the source case files are updated, the next candidate revision will pin them and document the changed expectations. The original files remain in the candidate's history.

## Known limitations

- A, B, D, C, C-unordered and the E cases are synthetic and use test keys. C-control, F and F2 come from two recorded runs of one setup.
- F2 gives 8 whole receipts and 55 redacted entries. Inside a run of redacted entries the hashes can be checked only against the full log, which its owner keeps.
- The digest conflict in E3 shows that the histories differ. It does not show which one is authoritative.
