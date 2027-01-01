# Candidate: aeoess-approver-authority

Forty-four cases that check whether the person who approved an action was entitled to approve it. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter and credits

Submitted by Tymofii Pidlisnyi (Agent Passport System), a lab maintainer.

Xinghua Zhao ran the `aeoess-approval-during-handoff` candidate at commit `48f3ad7` and pointed out on public-agentprotocol@w3.org on 2026-12-31 that it never checks who approved. Replacing the approver with a stranger gives the same result. AA-01 to AA-15 answer that finding.

That candidate asks whether the approved content is still the same. This one asks who approved it. It is separate, so the version Xinghua ran stays as it was. The order example follows Francesco Marinoni Moretto's.

Revision 3 adds AA-16 to AA-36, after comments on the same list on 2026-12-31.

- Chris Hopley ran revision 2, wrote a separate reader from this file and found five defects that no case noticed, plus four inputs that the text didn't settle. AA-16 to AA-26 answer them.
- Xinghua Zhao proposed wording for times, amounts and limits. Rules 6 and 7 follow part of it.
- Seunghyun (Minik) Kim described an approver who is unknown and one who is known but not entitled as different results, and proposed a policy field for a right that ends after the approval.
- Moe Hurwitz (Clearly Applied AI) asked for a manager who moved and a manager whose right was withdrawn as separate cases, and for the reason for a hold to be recorded.
- Chris Hopley ran revision 3 with a second reader and pointed out on 2026-12-31 that rule 4 named fewer situations than the included receiver holds for, and that no case showed the difference. Revision 4 corrects the rule and adds AA-37 and AA-38. AA-39 to AA-44 cover the time limits of that rule. The receiver's results are unchanged.
- AA-33 to AA-36 are the submitter's own additions, and nobody on the list has discussed them.
- On the two questions that revision 2 left open, Minik, Xinghua and Moe would hold in both unless a policy says otherwise. Francesco agreed on the second and didn't comment on the first. Chris took no position.

None of them has reviewed revision 4.

## Target

The candidate's own proposed rule, revision 4. No published specification is claimed.

1. An approval counts only if a record says that the approver's account could approve this kind of action, for this amount, at the time the approval was given.
2. The account decides, not the name.
3. If the record doesn't say who approved, the approver is `not_established`. The same applies when no recorded right covers the approval and the list may be incomplete, even if the account has other rights on it. If the list is complete, the approver is `not_entitled`. Both hold the action, but the reasons stay separate.
4. An approval that doesn't count cannot replace an earlier approval that does.

   Hold the action if another approval names different content, its approver's status is `not_established` and either of the following applies:

   - The record does not establish when that approval was given.
   - It was given at or after the latest approval that counts, but before the action or, if the action has not happened, before the check.

   This applies regardless of why the approver's authority could not be established.
5. The latest approval that counts must match the action exactly.
   Two approvals can carry the same time. The order of the records in a list doesn't show which came last, so every one of the latest approvals must match. If only some do, the action is held.
6. An approval counts only if it was given before the action, or before the check when nothing has happened yet. At the same moment, the record doesn't show which came first, so it doesn't count.
   Times are compared as moments, not as text. A time without an offset doesn't name one moment and establishes nothing.
   A right begins at `from` and has already ended at `until`.
7. The limit applies to the approved amount. If a right has a limit and the approval doesn't state an amount, or if the record doesn't state the limit, the approver is `not_established`. A right without a limit says `none`, and then the amount doesn't affect whether the approver is entitled.
   The order itself still has to be complete. If the approval or the action lacks a required field, or gives it as `null`, no approval applies.
8. The approver must still have the right when the action happens. A policy may say that approvals already given still stand. If no policy is recorded, the action is held, whether the right was withdrawn or the person moved.

## Fields

| Field | Meaning |
|---|---|
| `kind`, `action` | what the system is about to do, or did |
| `required` | the fields that the approval and the action must both state |
| `approvals` | the account and name of each approver, when they approved, and what |
| `rights` | which accounts may approve which kinds of action, up to what amount, from when and until when. `none` means that there is no such limit, and `null` means that the record doesn't say. `end_reason` is `withdrawn` or `moved` |
| `approvals_outlive_right` | `true` if a policy says that approvals already given still stand, or `null` if no policy is recorded |
| `rights_complete` | whether `rights` holds every right to approve, for every account |
| `performed_at` | when the action happened, or `null` |
| `decision` | `approval_applies`, `hold` or `performed_without_approval` |
| `reason` | why no approval applies: `no_entitled_approval`, `not_given_in_time`, `incomplete`, `content_differs`, `order_not_established`, `right_ended` or `unidentified_later_approval`. `null` when one applies |
| `covered_by` | the approval that covers the action, or `null`. If several with the same time do, the one with the lowest `id` |
| `approvers` | for each approval, whether the approver was entitled when giving it: `entitled`, `not_entitled` or `not_established` |

## How to run

    python3 candidates/aeoess-approver-authority/check.py

It needs only the Python standard library. `build.py` writes `vectors.json` again.

## Evidence

Author-produced, Mode A, 2027-01-01: the included example receiver agrees with all 44 cases, and each of its 41 deliberate faults is noticed by at least one case. Putting the approvals or the rights in another order changes no result. The included receiver and expected results were written together. Independent implementations are welcome.

Chris Hopley reported a run of revision 2 at `d33151f` on public-agentprotocol@w3.org on 2026-12-31, with 15 of 15 cases and 16 of 16 faults. His separate reader agreed on all 15 decisions: https://github.com/chopmob-cloud/algovoi-approver-authority-reader/tree/192c7814cfb83aa80deceb068f00408ce0aa0ce5. The decisions of those 15 cases are the same in revision 4.

He reported a run of revision 3 at `fdb819b` on the same list on 2026-12-31. A new reader, written from this file before he opened `check.py`, agreed on all 36 cases: https://github.com/chopmob-cloud/algovoi-approver-authority-reader/tree/0299eefc685a517111b12ca9ed2a99b88747d6d0. No independent run of revision 4 has been reported.

Four faults never change the decision. They change only the reason or an approver's status, so a system that compares decisions alone won't notice them.

## Known limitations

- The records are taken as true. Nothing checks that the person behind an account is who the record says, or that the list of rights is genuine.
- A later approval replaces an earlier one even when both say the same. If the later approver then loses the right, the order is held although the earlier approval may still be good.
- One approver is enough in every case. Actions that need two approvers aren't covered.
- Someone still has to decide who follows up on a held action and by when. The result doesn't record that.
- Withdrawn approvals and people who pass their right to approve to someone else aren't covered.

## License

Written for this candidate. Apache 2.0.
