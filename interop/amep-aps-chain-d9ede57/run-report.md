# Run report: AMEP over two AuthorityDelegationV1 chain families

## Result

- **Bytes:** every `delegation_id` and Ed25519 signature in both families matches. They were recomputed from draft-pidlisnyi-aps-04 §4.1 alone.
- **Outcomes:** evaluating the same chains as AMEP evidence, all 18 cases agree with the expected state (`valid` → preserved, `invalid` → violated, `indeterminate` → unresolved).
- **Failing member's index:** 12 cases match. In 4, AMEP doesn't report it, a gap in AMEP's reporting noted below.

## Required fields

| field | value |
|---|---|
| who ran it | Staford Titus Selvaraj (stafordtituss) |
| date | 2026-12-07 |
| run mode | B, alternate recomputation |
| implementation name | AMEP reference verifier (JavaScript, `packages/js`), with an adapter `interop/aps/run.mjs`; AMEP's Python verifier (`packages/python`) re-checked every packet |
| implementation repo and commit | https://github.com/stafordtituss/amep at `eb2236cda9a808b9bfdf7153708fe68f5b08f159` (branch `interop-aps`, PR stafordtituss/amep#119) |
| corpus reference | `d9ede5728314b026f1aa0449fd2c84a8fcbe2aae` |
| per-vector result | below, and `results.json` |
| verbatim command and output | below, and `output.txt` |
| environment | Node.js 26.13.1, Python 3.11.8, macOS 15 (Darwin 24.6.0) |
| author-produced or independent | **author-produced**: the runner wrote the adapter and the AMEP implementation that supplies the recomputation. The runner has no part in APS, its SDKs, this corpus or these vectors. |
| suspected defective vectors | none |

## Verification split

- `chain bytes / delegation_id and signature per member; stafordtituss; Mode B; author-produced (runner wrote the recomputation); AMEP's RFC 8785 canonicalizer and Node.js Ed25519`
- `chain state / state per case; stafordtituss; Mode B; author-produced (runner wrote the recomputation); AMEP JavaScript verifier, Python verifier agreeing`

These records are attributed per layer. Merge of this family is not an end-to-end verification or a family-level verdict.

## What was run

Inputs, by SHA-256:

| file | sha256 |
|---|---|
| `fixtures/ancestor-revocation-chain/chain.json` | `78e88bb2db7663924e3713c3953f671d040b2fffb55177d194a697c6c1d41b9a` |
| `fixtures/ancestor-revocation-chain/vectors.json` | `d89d057d2c8eca9b61b04fab7995e0ff0426393c174b8fc81c831fcd305c20cb` |
| `fixtures/revocation-resolution-forward-compat/chain.json` | `75a7ef429974629c1445d2e62000482a12b383a3041098f08a1a437652285c89` |
| `fixtures/revocation-resolution-forward-compat/vectors.json` | `8c8d378662758c0846e4c8f70e2b7c38b762a2ed71688c453c0e22cfcd74bb24` |

No code from this repository or from the APS SDKs was run. The adapter reads the JSON above.

**Bytes layer.** Each record's `delegation_id` is recomputed as SHA-256 over `"APS-AUTHORITY-DELEGATION-ID-V1" || 0x00 || JCS(record without delegation_id and signature)`. Its signature is verified over `"APS-AUTHORITY-DELEGATION-SIGNATURE-V1" || 0x00 || JCS(record without signature)`, under the key the fixture publishes for `verification_method`.

**State layer.** The chain is carried over as AMEP evidence:
- **Members:** the root becomes a mandate and later members delegations. Scope grants become actions, and the `time` facet becomes `nbf`/`exp`.
- **Status sources:** every member names one.
- **Resolver answers:** each is a signed status at the fixture's `now`. `"active"` gives a status, and `"revoked"` a status with `revoked_at = now`. Any other value, or a throw, gives no status, since §4.3 recognizes only those two strings.
- **The action:** the fixtures carry none, so the adapter supplies the leaf acting within its grant at `now`.
- **Clocks:** the status and the call are placed on one operator's clock, the enforcement boundary's, per §2.5 and §4.3.

The adapter's choices are stated in full in the AMEP repository's `interop/aps/README.md`.

## Per-vector result

| case | expected | AMEP | outcome | index |
|---|---|---|---|---|
| AAC-01-active-control | valid | preserved | match | n/a |
| AAC-02-root-revoked-full-chain | invalid @0 | violated (I6) | match | not reported |
| AAC-03-root-revoked-leaf-not-in-recorded-children | invalid @0 | violated (I6) | match | not reported |
| AAC-04-middle-delegation-revoked | invalid @1 | violated (I6) | match | not reported |
| C19-01-active-control | valid | preserved | match | n/a |
| C19-02-revoked-control | invalid @0 | violated (I6) | match | not reported |
| C19-03 to C19-14 (12 cases) | indeterminate @0 | unresolved (I7), gap `revocation_status` at the root | match | match |

**"Not reported":** AMEP's `violated` (I6) result says an ancestor was revoked but doesn't name which member. This is a reporting gap on AMEP's side, to be fixed there, not a disagreement about the state.

## Verbatim command and output

```
git clone https://github.com/stafordtituss/amep && cd amep && git checkout eb2236cda9a808b9bfdf7153708fe68f5b08f159
node interop/aps/run.mjs <path to this repository at d9ede57>
```

The output is in `output.txt`, unedited. Two runs printed byte-identical output.
