# Reproduction of the AMEP run of two chain families (record from #275)

A second run of the record at `interop/amep-aps-chain-d9ede57/` (#275, Staford Titus Selvaraj), on a different machine, plus a separate recomputation of the chain bytes. The #275 record is unchanged and stays `author-produced`.

## Result

- **Runner output:** `node interop/aps/run.mjs` at AMEP `eb2236c` against corpus `d9ede57` printed output byte-identical to the #275 `output.txt` (`runner-output.txt` here). The `results.json` it wrote is byte-identical to the #275 `results.json`.
- **AMEP's two verifiers:** AMEP's Python verifier gave the same outcome as its JavaScript verifier on all 18 packets (`python-outcomes.txt`, `js-outcomes.txt`).
- **Chain bytes, separate code:** `recompute_bytes.py`, written for this record without AMEP code, recomputes each `delegation_id` and verifies each Ed25519 signature from draft-pidlisnyi-aps-04 section 4.1. All 5 members match (`recompute-bytes-output.txt`).

## What this record does and does not establish

| Evidence | What it shows |
| --- | --- |
| #275 record | Author-produced run by the AMEP author |
| This run of the pinned AMEP code | The #275 outputs reproduce on a second machine and runtime |
| `recompute_bytes.py` | The chain's identifiers and signatures recompute with separate code |
| An independent implementation of AMEP's state evaluation | Not established. This record reran the AMEP author's adapter and verifier |

## Required fields

| field | value |
|---|---|
| who ran it | Tymofii Pidlisnyi (aeoess) |
| date | 2026-12-07 |
| run mode | B, alternate recomputation (AMEP's verifier and adapter for chain state, `recompute_bytes.py` for chain bytes) |
| implementation name | AMEP reference verifier (JavaScript, `packages/js`) with adapter `interop/aps/run.mjs`, and AMEP's Python verifier (`packages/python`). Chain bytes also by `recompute_bytes.py` in this directory |
| implementation repo and commit | https://github.com/stafordtituss/amep at `eb2236cda9a808b9bfdf7153708fe68f5b08f159` (branch `interop-aps`, stafordtituss/amep#119) |
| corpus reference | `d9ede5728314b026f1aa0449fd2c84a8fcbe2aae` |
| per-vector result | `js-outcomes.txt`, `python-outcomes.txt`, `recompute-bytes-output.txt`, and the table in the #275 run report, which this run reproduced unchanged |
| verbatim command and output | below |
| environment | macOS, Node.js v24.11.1, Python 3.14.6, cryptography 49.0.0 |
| author-produced or independent | **author-produced.** The runner maintains this corpus and authored both vector families checked here (`ancestor-revocation-chain`, `revocation-resolution-forward-compat`). The runner did not author AMEP, its adapter or the #275 record. |
| suspected defective vectors | none |

## Verification split

- `chain bytes / delegation_id and signature per member; aeoess; Mode B; author-produced (runner authored the vectors); recompute_bytes.py with Python cryptography 49.0.0`
- `chain state / state per case; aeoess; Mode B; author-produced (runner authored the vectors); AMEP JavaScript verifier and adapter at eb2236c, Python verifier agreeing`

These records are attributed per layer. Merge of this family is not an end-to-end verification or a family-level verdict.

## Commands

```
git clone https://github.com/stafordtituss/amep && cd amep && git checkout eb2236cda9a808b9bfdf7153708fe68f5b08f159
node interop/aps/run.mjs <path to this repository at d9ede57>
for p in interop/aps/packets/*.json; do
  PYTHONPATH=packages/python/src python3 -m amep_protocol.cli verify "$p" --keys interop/aps/keys.json --json
done
python3 -I recompute_bytes.py <path to this repository at d9ede57>
```

`runner-output.txt` is the first command's output, unedited. `results.json` is the file it wrote. `python-outcomes.txt` lists each packet's `verdict.outcome` from the Python verifier, and `js-outcomes.txt` the same field from `results.json`. Input digests of the four fixture files at `d9ede57` match those listed in the #275 run report. `SHA256SUMS.txt` covers every file in this directory.
