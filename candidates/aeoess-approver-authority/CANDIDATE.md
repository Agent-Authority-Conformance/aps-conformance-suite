# Candidate: aeoess-approver-authority

Fifteen cases that check whether the person who approved an action was entitled to approve it. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter and credits

Submitted by Tymofii Pidlisnyi (Agent Passport System), a lab maintainer.

Xinghua Zhao ran the `aeoess-approval-during-handoff` candidate at commit `48f3ad7` and pointed out on public-agentprotocol@w3.org on 2026-12-31 that it never checks who approved. Replacing the approver with a stranger gives the same result. These cases answer that finding. Xinghua has not reviewed them.

That candidate asks whether the approved content is still the same. This one asks who approved it. It is separate, so the version Xinghua ran stays as it was. The order example follows Francesco Marinoni Moretto's.

## Target

The candidate's own proposed rule, revision 2. No published specification is claimed. The rule applies to the 15 scored cases. It doesn't settle the two open questions below.

1. An approval counts only if a record says that the approver's account could approve this kind of action, for this amount, at the time the approval was given.
2. The account decides, not the name.
3. If the record doesn't say who approved, the approver is `not_established`. The same applies when no recorded right covers the approval and the list may be incomplete, even if the account has other rights on it. If the list is complete, the approver is `not_entitled`. Both hold the action, but the reasons stay separate.
4. An approval that doesn't count can't replace an earlier one that does.
5. The latest approval that counts must match the action exactly.

## Fields

| Field | Meaning |
|---|---|
| `kind`, `action` | what the system is about to do, or did |
| `approvals` | the account and name of each approver, when they approved, and what |
| `rights` | which accounts may approve which kinds of action, up to what amount, from when and until when |
| `rights_complete` | whether `rights` holds every right to approve, for every account |
| `performed_at` | when the action happened, or `null` |
| `decision` | `approval_applies`, `hold` or `performed_without_approval` |
| `covered_by` | the approval that covers the action, or `null` |
| `approvers` | for each approval, `entitled`, `not_entitled` or `not_established` |

## Open questions

Two situations have no expected result, because reasonable systems differ. They are left out of the score until they have been discussed. Rules 1 and 4 would suggest an answer to each, but those rules were written for the scored cases only. The example receiver prints what it would do, and that isn't a proposed answer.

- OQ-01: the manager had the right when approving, and lost it before the order is placed. Does the approval still count?
- OQ-02: someone unknown approves another address after the customer approved the first one, and the order keeps the first. If the unknown person was the customer, the first approval was replaced. Should the system hold?

## How to run

    python3 candidates/aeoess-approver-authority/check.py

It needs only the Python standard library. `build.py` writes `vectors.json` again.

## Evidence

Author-produced, Mode A, 2026-12-30: the included example receiver agrees with all 15 cases, and each of its 16 deliberate faults is noticed by at least one case. The same person wrote the cases and the receiver. No independent run.

Three faults never change the decision. They only confuse `not_entitled` with `not_established`, so a system that compares decisions alone won't notice them.

## Known limitations

- The records are taken as true. Nothing checks that the person behind an account is who the record says, or that the list of rights is genuine.
- One approver is enough in every case. Actions that need two approvers aren't covered.
- Withdrawn approvals and people who pass their right to approve to someone else aren't covered.

## License

Written for this candidate. Apache 2.0.
