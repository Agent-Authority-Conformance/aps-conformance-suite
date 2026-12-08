# Clarifications

These notes are added after the run. They don't change the original evidence files.

## 2026-12-08: durable reference for the key-selection commit

`run-report.md` pins key selection at `ba2b187009c5f57680b6aaf28dcaa408bae03c1e`, on branch `interop-aps`. That branch has since been deleted. The commit is now preserved under the tag `interop-aps-krh-1` in stafordtituss/amep:
https://github.com/stafordtituss/amep/tree/interop-aps-krh-1

The verdicts' commit is unchanged: `b5e81fac9a9b9c2afc98a157b69d3e3a92c1d3ee`, tag `interop-aps-run-2`.

## 2026-12-08: which file holds AMEP's verdicts

This folder records two runs:

| File | Run | Commit | Use it for |
|---|---|---|---|
| `results-layer1.json` | Run 1: key selection, plus AMEP coverage as first assessed | `ba2b187` (tag `interop-aps-krh-1`) | Layer 1: the `layer1` and `layer1_agrees` fields of every case |
| `results-amep.json` | Run 2: AMEP verdicts | `b5e81fa` (tag `interop-aps-run-2`) | AMEP's verdicts for all five cases |

The `amep` and `amep_relation` fields of `results-layer1.json` are **superseded** for KRH-03, KRH-04 and KRH-05. Run 1 recorded those cases as "not covered by AMEP 0.3". Run 2 expresses all three, and `results-amep.json` is the file to use:
- KRH-03 and KRH-04: `unresolved` (I7), cause `key_status`;
- KRH-05: `unresolved` (I7), cause `proof_of_existence`.

For KRH-01 and KRH-02, both files give `preserved`.

## 2026-12-08: can more evidence change the result?

In answer to the maintainer's review question. Under the same verification context (the same key set and the same records), this table shows whether adding evidence could move each case. AMEP keeps APS's split between a signature failure and missing evidence in its gap `cause`, though both come out `unresolved`.

| Case | APS | AMEP | Cause | Can more evidence change it? |
|---|---|---|---|---|
| KRH-01 | valid | preserved | – | – |
| KRH-02 | valid | preserved | – | – |
| KRH-03 | invalid, SIGNATURE_INVALID | unresolved (I7) | `key_status` | **No.** The record and the key set settle it: the signing key wasn't authorized at the record's own issuance time, and nothing added changes that signature. Only a different record, such as one re-issued under K2, could count. |
| KRH-04 | invalid, SIGNATURE_INVALID | unresolved (I7) | `key_status` | **No**, for the same reason, with K2 not yet authorized. |
| KRH-05 | indeterminate, KEY_AMBIGUOUS | unresolved (I7) | `proof_of_existence` | **Yes.** The gap names the missing evidence: proof that the record existed before the rotation boundary, such as a timestamp, a citation of its digest by another party, or K1's retirement manifest listing it. That evidence settles it either way. |

AMEP reports `unresolved` rather than `violated` for KRH-03 and KRH-04 because it never reports `violated` for a signature it must refuse: an unverifiable signature is missing evidence, not a proven violation. So a reader maps APS `invalid` to AMEP `key_status`, and APS `indeterminate` to AMEP `proof_of_existence`.
