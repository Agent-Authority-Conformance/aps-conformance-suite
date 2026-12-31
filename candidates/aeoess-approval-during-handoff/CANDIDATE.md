# Candidate: aeoess-approval-during-handoff

Twenty-three cases that check whether a person's approval still covers an order or an email after it passes from one system to another. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter and credits

Submitted by Tymofii Pidlisnyi (Agent Passport System), a lab maintainer. The cases come from a discussion on public-agentprotocol@w3.org on 2026-12-30.

- Francesco Marinoni Moretto: the purchase example, the split between an account update and a change to the order, stating in AH-03 that the item and price stay the same, and the note that a question in AH-05 isn't a failure.
- Moe H: the email example, the customer who changes their own address, recording an unknown actor explicitly, and recording where a change came from.
- Xinghua Zhao: the approved address compared with the dispatched address, approval that arrives after the action, and most of the recorded fields.

Each case in `vectors.json` names whose example it follows. All three supported a seven-case outline on the list that day, with additions that are included here. They have not reviewed this file, and its other cases are the submitter's extension of that outline.

## Target

The candidate's own proposed rule, revision 2. No published specification is claimed.

1. Each scenario declares which fields an approval covers and which are outside it. A field that neither list names counts as covered.
2. An approval applies only if every covered field of the action matches. An added, removed or changed field is a difference.
   A field that is absent and a field whose value is null are different. Values keep their JSON types, so `true` isn't `1`. Numbers compare by value, so `1` and `1.0` are equal.
3. The latest approval given before the action replaces earlier ones.
4. An approval given after the action doesn't cover it.
5. Who made a change and where it came from are recorded separately from the decision. If either is unknown, the result says `unknown`.

## Fields

| Field | Meaning |
|---|---|
| `scopes` | for each scenario, the fields inside and outside the approval |
| `approvals` | what each person approved, and when |
| `action` | what the receiving system is about to do, or did |
| `unreadable` | fields of the action whose current value could not be read |
| `changes` | recorded changes, each to the account, the order or the email. `from` or `to` is left out when the field was absent |
| `performed_at` | when the action happened, or `null` |
| `decision` | `approval_applies`, `hold` or `performed_without_approval` |
| `covered_by` | the approval that covers the action, or `null` |
| `changes` in the result | which approved fields changed, who changed them (`by`) and where the change came from (`source`) |

`approval_applies` answers one question, whether an approval covers this action. It isn't permission to act. Any other check that the system needs still has to pass.

A field that is missing from the approval or the action is absent. A field listed in `unreadable` may be present with a value nobody could read.

In the result, `unknown` means the value changed and no record says who changed it, or where the change came from. A record explains the change only if it ends at the current value. `not_established` means the current value could not be read, so nobody can say whether it changed.

## How to run

    python3 candidates/aeoess-approval-during-handoff/check.py

It needs only the Python standard library. `build.py` writes `vectors.json` again.

## Evidence

Author-produced, Mode A, 2026-12-30: the included example receiver agrees with all 23 cases, and each of its 20 deliberate faults is noticed by at least one case. The same person wrote the cases and the receiver. No independent run.

## Known limitations

- Each approval covers exact content. An approval for a class, such as any saved address, isn't covered.
- The declared fields are examples. A real shop or mail system would declare its own, and a wrong declaration gives a wrong answer.
- Expired and withdrawn approvals aren't covered.
- No case has an approval and an action at the same moment.
- The records are taken as true. Signatures and identity aren't checked.
- In AH-05 the approval still applies. A shop may still ask which address the customer meant, and asking isn't a failure. If the customer chooses the new address, that is AH-07. The result has no field for such a question.

## License

Written for this candidate. Apache 2.0.
