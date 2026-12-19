# action-result-binding against draft-pidlisnyi-aps-06, 2026-12-11

This record evaluates the six cases of this family against section 7.6 of
draft-pidlisnyi-aps-06, with the predecessor supplied. The draft03 expectations and the
results recorded in the family README are not changed by it.

## What was run

- Fixture: this directory's parent at suite commit 3c764767febcb5ef68954d9c8d7c96506a11ca49, `chain.json` and `vectors.json` unchanged.
- Entry point: the composite verifier, `verifyReceiptWithDecisionV1` on npm and `verify_receipt_with_decision_v1` on PyPI, with `boundaryIdentity` set to the family's enforcement boundary and the predecessor option set to `chain.receipts.decision_permit`, the consumed policy-decision.
- Packages, installed from the public registries: agent-passport-system 9.0.4 and 9.0.5 on npm, agent-passport-system 5.0.0 and 5.0.1 on PyPI.
- Runners: `run-ts.mjs` and `run-py.py` in this directory. Outputs: `result-npm-*.json` and `result-pypi-*.json`.
- Run by the suite maintainer on macOS, Node 22 and Python 3.14. A maintainer run, not an independent reproduction.

## Observed SDK verification results

These are what the SDK composite verifiers returned. They are not a normative verdict on any case.

| Case | SDK result, 9.0.4 and 5.0.0 | SDK result, 9.0.5 and 5.0.1 |
|---|---|---|
| ARB-01 positive | valid, predecessor bound | valid, predecessor bound |
| ARB-02 subject_agent absent | invalid at the receipt stage, predecessor not checked | same |
| ARB-03 prev names the intent | invalid, `predecessor_receipt_id_mismatch` | same |
| ARB-04 decision_ref mismatch | invalid, `decision_ref_mismatch`, predecessor not checked | same |
| ARB-05 action_ref mismatch | invalid, `decision_ref_mismatch`, predecessor not checked | same |
| ARB-06 subject_agent changed | valid, predecessor bound | invalid, `predecessor_subject_agent_mismatch` |

The two ecosystems returned the same result for every case at each release pair.

## Reading against section 7.6

Section 7.6 step 9 requires an action-result's `subject_agent`, `action_ref` and
`delegation_ref` to equal those of its policy-decision predecessor. ARB-06 changes
`subject_agent` only, so it is invalid under that step. The 9.0.4 and 5.0.0 verifiers returned valid for it
because their predecessor check compared only the recomputed `receipt_id` and the
`decision_ref`. The 9.0.5 and 5.0.1 verifiers return invalid. The correction is recorded in
GHSA-57qq-v96c-gwgm (npm) and GHSA-mcp4-j4vr-hmxm (PyPI).

ARB-03 is a case where the supplied predecessor is not the record that `prev` names. Both
releases' verifiers return invalid. Section 7.6 can also be read as giving not established when
the verifier does not hold the named record. That reading is open and this record does
not settle it.

ARB-02, ARB-04 and ARB-05 stop before the predecessor stage, so this run says nothing
about their stage continuity.
