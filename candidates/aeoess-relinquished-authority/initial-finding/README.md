# What the lab covered before these cases

Recorded 2026-12-30, before the candidate was written. It isn't updated when cases are added.

**Question.** On cosai-oasis/ws4-secure-design-agentic-systems#410, nimadflow [reported](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8239631594) that two other suites had no case where authority is taken back in the middle of a chain. Did this lab have one?

**Answer.** No. The gap was wider than the one reported.

- Revision examined: `db8af3c2cbf0afebdb51244be1cffe045ff9334a`, every JSON file outside `node_modules`.
- 59 distinct APS delegation chains are stored as arrays. 50 have two records and 9 have three.
- A violation in the middle needs at least four records: the first grant, one that gives authority up, one that takes it back and one after it. None of the 59 is that long.
- None takes back scope, spend, time, reputation, reversibility or values at any position. Two chains exceed their delegation depth at the last record.
- Rebuilding chains from the parent links in all 203 distinct records gave the same answer. The longest has three records.

`result.txt` is the output of `python3 scan.py <checkout>`. The scan skips this candidate's own directory.

**Checked by hand.** Chains in other formats in this lab don't cover the property either. `02-depth-violation` in `fixtures/composition/a2a-1496-negative-paths` has four records with the same scope. `L3` in `fixtures/composition/envoys-rfc9421` has three that only narrow. The longest parent link in `fixtures/argument-designated-resources` joins two credentials.

**Signatures.** 57 of the 59 chains verify with the keys stored beside them. The other two have no such key list in their file, so their signatures weren't checked here.

**Not covered.** Chains that scripts build only while running, and chains stored as encoded text.

**The verifier at that time.** The same day, before this candidate existed, the source of agent-passport-system 10.0.3 (`da1d13c`) was given signed four-record chains for scope, time, spend, reputation, reversibility and values. It rejected all 12 chains that took a limit back, 6 in the middle and 6 at the end, and accepted all 7 valid ones. The lab's own cases did not establish that behavior.
