# Chains that scripts build, chains stored as encoded text, and a direct check

Recorded 2026-12-30, after `initial-finding/`, which left these two out. Same revision, `db8af3c`.

**Answer.** Neither adds a chain where authority is given up and taken back.

**Built while running.** In a throwaway copy, the installed APS packages were changed to log every delegation record and chain they were given, and the lab's own scripts that use them were run.

- 14,680 chain checks: 12,348 in TypeScript (agent-passport-system 8.0.1) and 2,332 in Python (5.0.1, or 4.0.0 where a script needs that version).
- 115 distinct chains in the main run, 106 of two records and 9 of three. The scripts rerun on Python 4.0.0 used chains of two and three records.
- None is longer than three records. None takes back scope, spend, time, reputation, reversibility or values.

**Stored as encoded text.** Every tracked file was searched for JSON inside strings, hex and base64, including the parts of signed tokens, decoded up to four levels deep.

- `candidates/moltycel-aae-vectors` and `interop/aae-envelope/moltycel-format`: 13 chains as signed tokens, 10 of two grants and 3 of three. The three-grant chains only narrow, or keep the same actions while the amount goes down.
- `candidates/silentpartnercoding-wimse-agent-mandate`: at most three grants. In `01-root-broader-than-powers` the middle grant allows 200000.00 where the first allows 100000.00. That exceeds the first grant, so nothing was given up and taken back.
- `fixtures/cross-stack/token-exchange-attenuation-v0`: actor chains of up to three, but authority is compared between two tokens only.

**A direct check.** nimadflow's changed verifier compares the last grant with the one before it, and every earlier grant with the first. In a throwaway copy of this revision, the chain verifier in the installed agent-passport-system 8.0.1 was changed the same way. The lab's own `npm test` still passed, exit 0, the same as without the change. So the tests at this revision don't notice that defect.

**Not covered.** Chains that a script builds and checks with its own code, without calling an APS package or storing them. The contents of three zipped log files under `interop/` weren't searched either.
