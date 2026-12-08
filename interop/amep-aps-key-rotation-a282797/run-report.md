# Run report: AMEP over key-rotation-historical

## Result

- **Key selection:** choosing each record's key by its `issued_at`, from draft-pidlisnyi-aps-04 alone, agrees with the expected state in all 5 cases. This includes the indeterminate case, where the claim before the boundary has no evidence.
- **AMEP's verdicts:** evaluated as AMEP evidence, signed with the same K1 and K2, AMEP gives a result for all 5. Two are `preserved` (valid). Two are refused signatures, `unresolved` with cause `key_status` (APS: invalid). One is `unresolved` for lack of proof of existence (APS: indeterminate).
- **What changed in AMEP:** before AMEP suite v0.3.22, its grants carried no issuance time, so only the two valid cases were covered. This family found that gap (stafordtituss/amep#125), and v0.3.22 closes it (stafordtituss/amep#126).

## Required fields

| field | value |
|---|---|
| who ran it | Staford Titus Selvaraj (stafordtituss) |
| date | 2026-12-08 |
| run mode | B, alternate recomputation |
| implementation name | key selection: AMEP's RFC 8785 and Node.js Ed25519, driven by AMEP's `interop/aps/run-key-rotation.mjs`. Verdicts: AMEP's JavaScript verifier, with its Python verifier agreeing, driven by `interop/aps-key-rotation/run.mjs` |
| implementation repo and commit | https://github.com/stafordtituss/amep. Key selection at `ba2b187009c5f57680b6aaf28dcaa408bae03c1e` (branch `interop-aps`). Verdicts at `b5e81fac9a9b9c2afc98a157b69d3e3a92c1d3ee` (tag `interop-aps-run-2`, PR stafordtituss/amep#126). |
| corpus reference | `a282797975a39a8479f0313b4538310eba030c28` |
| per-vector result | below, `results-layer1.json` and `results-amep.json` |
| verbatim command and output | below, and `output-amep.txt` |
| environment | Node.js 26.13.1, Python 3.11.8, macOS 15 (Darwin 24.6.0) |
| author-produced or independent | **author-produced**: the runner wrote the adapters and the AMEP implementation that supplies the recomputation. The runner has no part in APS, its SDKs, this corpus or these vectors. |
| suspected defective vectors | none |

## Verification split

- `key selection and bytes / state per case; stafordtituss; Mode B; author-produced (runner wrote the recomputation); AMEP's RFC 8785 and Node.js Ed25519`
- `AMEP verdict / per case; stafordtituss; Mode B; author-produced (runner wrote the recomputation); AMEP JavaScript verifier, Python verifier agreeing`

These records are attributed per layer. Merge of this family is not an end-to-end verification or a family-level verdict.

## Inputs

| file | sha256 |
|---|---|
| `fixtures/key-rotation-historical/delegations.json` | `2b33f66f36e31cf9788a664743653f52a7f704da8cb9cfae9d03f65bb3bf83b5` |
| `fixtures/key-rotation-historical/vectors.json` | `138738d5067b7bfd39e55d73cacfe040c2aeb9e7b17d2f02dd13e955b02947cb` |

No code from this repository or the APS SDKs was run.

## Per-vector result

| case | expected | key selection | AMEP verdict |
|---|---|---|---|
| KRH-01-accept-before-rotation-signed-k1 | valid | valid (K1), match | preserved |
| KRH-02-accept-after-rotation-signed-k2 | valid | valid (K2), match | preserved |
| KRH-03-reject-after-rotation-signed-k1 | invalid, SIGNATURE_INVALID | invalid, SIGNATURE_INVALID (K2 selected), match | unresolved (I7): signature refused, `key_status` |
| KRH-04-reject-before-rotation-signed-k2 | invalid, SIGNATURE_INVALID | invalid, SIGNATURE_INVALID (K1 selected), match | unresolved (I7): signature refused, `key_status` |
| KRH-05-indeterminate-boundary-no-evidence | indeterminate, KEY_AMBIGUOUS | indeterminate, KEY_AMBIGUOUS, match | unresolved (I7): `proof_of_existence` |

**How the AMEP layer maps the fixture.** Each record becomes an AMEP mandate with the same `issued_at`, signed with the same key. K1 and K2 are derived from the labels in this fixture's `mint.py` and checked against `delegations.json`'s public keys. In AMEP's key set, K1's interval ends at `rotation_boundary` and K2's starts there. The fixture's `boundary_evidence`, which its test profile accepts as proof of signing time, is carried as K1's retirement manifest. That's AMEP's way for a trusted key set to state what a retired key signed before it retired.

**Vocabulary.** AMEP never reports `violated` for a signature it must refuse: an unverifiable signature is missing evidence. So APS's `invalid` for KRH-03 and KRH-04 corresponds to AMEP's `unresolved` with cause `key_status`. The finding is the same (the key wasn't authorized at the record's issuance time), and the outcome words differ by design.

## Verbatim command and output

```
git clone https://github.com/stafordtituss/amep && cd amep && git checkout interop-aps-run-2
node interop/aps-key-rotation/run.mjs
```

The output is in `output-amep.txt`, unedited.
