# Candidate: aeoess-approval-during-handoff

Forty-one cases that check whether a person's approval still covers an order or an email after it passes from one system to another. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter and credits

Submitted by Tymofii Pidlisnyi (Agent Passport System), a lab maintainer. The cases come from a discussion on public-agentprotocol@w3.org on 2026-12-30 and 31.

- Francesco Marinoni Moretto: the purchase example, the split between an account update and a change to the order, stating in AH-03 that the item and price stay the same, the note that a question in AH-05 isn't a failure, the change record that is written late, and the price that drops after approval.
- Moe Hurwitz (Clearly Applied AI): the email example, the customer who changes their own address, recording an unknown actor explicitly, recording where a change came from, and the difference between approving a price and approving up to a price.
- Xinghua Zhao: the approved address compared with the dispatched address, approval that arrives after the action, most of the recorded fields, and the missing required field, undeclared scenario and late change record.
- Seunghyun (Minik) Kim: the independent run that confirmed those three, checking required fields on both sides, and records that carry the same time as the action.

Each case in `vectors.json` names whose example it follows. Moe, Francesco and Xinghua supported a seven-case outline on the list on 2026-12-30, with additions that are included here. AH-23 to AH-40 are new in revision 3, and none of them has reviewed those.

## Target

The candidate's own proposed rule, revision 3. No published specification is claimed.

1. Each scenario declares which fields an approval covers, which are outside it and which are required. A field that neither of the first two lists names counts as covered.
   If nobody declared the scenario, or a required field is missing or `null` in the approval or the action, no approval applies.
2. An approval applies only if every covered field of the action matches. An added, removed or changed field is a difference.
   A field that is absent and a field whose value is null are different. Values keep their JSON types, so `true` isn't `1`. Numbers compare by value, so `1` and `1.0` are equal.
   An approved price is exact, so a lower price is a difference too. The approver can instead approve up to a price in the same currency.
3. The latest approval given before the action replaces earlier ones.
   Two approvals can carry the same time. The order of the records in a list doesn't show which came last, so every one of the latest approvals must cover the action. If only some do, the action is held.
4. An approval given after the action, or at the same moment, doesn't cover it.
5. Who made a change and where it came from are recorded separately from the decision. If either is unknown, the result says `unknown`.
   The same applies when two change records could each be the latest one and they disagree.
   A change made after the action, or at the same moment, can't explain the value that the action had. That doesn't affect an approval that came first and matches.

## Fields

| Field | Meaning |
|---|---|
| `scopes` | for each scenario, the fields inside and outside the approval, and the required ones |
| `approvals` | what each person approved, and when. `up_to` lists the prices approved as a maximum |
| `action` | what the receiving system is about to do, or did |
| `unreadable` | fields of the action whose current value could not be read |
| `changes` | recorded changes, each to the account, the order or the email. `from` or `to` is left out when the field was absent. `at` is when the change was made, and `logged_at` is when it was written down, if that differs |
| `performed_at` | when the action happened, or `null` |
| `decision` | `approval_applies`, `hold` or `performed_without_approval` |
| `cannot_check` | what stopped the comparison: `scenario`, `approval_order`, or fields that are missing or unreadable |
| `covered_by` | the approval that covers the action, or `null`. If several with the same time do, the one with the lowest `id` |
| `changes` in the result | which approved fields changed, who changed them (`by`) and where the change came from (`source`) |

`approval_applies` answers one question, whether an approval covers this action. It isn't permission to act. Any other check that the system needs still has to pass.

A field that is missing from the approval or the action is absent. A field listed in `unreadable` may be present with a value nobody could read.

In the result, `unknown` means the value changed and no record says who changed it, or where the change came from. A record explains the change only if it ends at the current value. `not_established` means the current value could not be read, so nobody can say whether it changed.

## How to run

    python3 candidates/aeoess-approval-during-handoff/check.py

It needs only the Python standard library. `build.py` writes `vectors.json` again.

## Evidence

Author-produced, Mode A, 2026-12-31: the included example receiver agrees with all 41 cases, and each of its 37 deliberate faults is noticed by at least one case. Putting the approvals or the change records in another order changes no result. The included receiver and expected results were written together. Independent implementations are welcome.

Xinghua Zhao and Seunghyun (Minik) Kim each reported a run of revision 2 at `48f3ad7` on public-agentprotocol@w3.org on 2026-12-31, with 23 of 23 cases and 20 of 20 faults. The inputs, decisions and recorded changes of those 23 cases are the same in revision 3.

## Known limitations

- Apart from a maximum price, each approval covers exact content. An approval for a class, such as any saved address, isn't covered.
- The declared fields are examples. A real shop or mail system would declare its own, and a wrong declaration gives a wrong answer.
- Expired and withdrawn approvals aren't covered.
- Who gave the approval, and whether they were entitled to, isn't checked. `aeoess-approver-authority` covers that.
- The records are taken as true. Signatures and identity aren't checked.
- In AH-05 the approval still applies. A shop may still ask which address the customer meant, and asking isn't a failure. If the customer chooses the new address, that is AH-07. The result has no field for such a question.

## License

Written for this candidate. Apache 2.0.
