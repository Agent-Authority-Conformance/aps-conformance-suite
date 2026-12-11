# jcs-admit 0.1.5 over the canonical-bytes cross-run cases at 5e572d3

The second Rust canonical-bytes runner, `fixtures/canonical-bytes/crossrun/rust-jcs-admit/`, moved from
`jcs-admit` 0.1.3 to 0.1.5 in PR #282. The repository's dependabot configuration requires a jcs-admit bump to
add a new record rather than edit the existing one. This directory is that record. The 0.1.1 record at
`interop/jcs-admit-0.1.1-canonical-bytes-da95834/` and the 0.1.3 record at
`interop/jcs-admit-0.1.3-canonical-bytes-b9918fc/` are unchanged.

## Result

10 of 10 cases byte-identical to `canonical_bytes_hex`, and 10 of 10 SHA-256 equal to `canonical_sha256`.
Three runs wrote a byte-identical report, SHA-256
`64f0bb025def7c5740d6140cff3e5a511232e47394508a188db0e20068dc690c`.

Compared with the 0.1.3 record, `rust-jcs-admit.json` differs only in `implementation_version` and
`runtime_version`. Every per-case byte and digest field is the same.

## Fields

| field | value |
|---|---|
| who ran it | @aeoess |
| date | 2026-12-11 |
| run mode | Mode B, alternate recomputation of the fixture's canonical bytes and digests |
| implementation name | `jcs_admit::admit` (RFC 8785 profile), crate `jcs-admit` |
| implementation repo and commit or version | `jcs-admit` 0.1.5 from crates.io, checksum `ab6ef57f854bd61199c928a5c5f489418625ae8c8c4c6aeeb4a767dc255c130d` (as locked in the runner's `Cargo.lock`, and equal to the SHA-256 of the downloaded `.crate` file). Its dependency `serde_json_canonicalizer` moves from 0.3.2 to 0.4.1, checksum `87f7bb64f8c7e9f783fdfe883b5fe93a90bee1597c63705baa91842c5f698620` |
| corpus reference | `5e572d372c93ad7278eef9bbfbdc4511f4f36ab8` (PR #282 head, containing main at `c9b688d8`), fixture `fixtures/canonical-bytes/canonical-bytes-jcs-v2.json`, SHA-256 `9502d72102b10f083ce91529e025e4a9c8a18881c5a9ec8f9ac46b1c0e48f593` |
| per-vector result | `rust-jcs-admit.json` in this directory, the runner's report as written to `crossrun-results/` |
| verbatim command and output | `npm ci --include=dev`, the Python runner's `requirements.txt` installed in a virtual environment, then `npm run crossrun:canonical-bytes`. Output of the third run in `crossrun-output.txt` |
| environment | macOS arm64, rustc 1.100.1 (20ddd0171 2026-11-25), cargo 1.100.1, go 1.26.3, node v24.11.1 for the orchestrator |
| author-produced or independent | author-produced. The runner did not write `jcs-admit` or the runner script, but did write the canonical-bytes vectors this run checks |
| suspected defective vectors | none |

## Pinned version

The runner calls `jcs_admit::admit`, which in both 0.1.3 and 0.1.5 is `admit_with(Options::rfc8785())`.
0.1.5 adds an opt-in `exact_numbers` option and an `InexactNumber` refusal. `Options::rfc8785()` leaves that
option off, and only `Options::ijson()` turns it on, so the profile this runner uses does not apply the new
refusal. 0.1.5 also adds a `Value` based API, makes `parse::Node` public and rewords string refusal messages and
offsets. The delegate `serde_json_canonicalizer` 0.4.1 errors on a duplicate object key where 0.3.2 kept the
first one. `jcs-admit` refuses duplicate members on the raw bytes before it calls the delegate, so that change
does not reach `admit`.

This run covers the ten positive canonical-bytes cases only. The fixture has no refusal cases, so the run does
not exercise the crate's error behavior. The same runner over `canonical-bytes-jcs-v1.json` (eight cases,
`cargo run --locked --quiet -- ../../canonical-bytes-jcs-v1.json`) also gave byte-identical per-case output
under 0.1.3 and 0.1.5. That is equal results on the 18 exercised cases, not a claim that the two versions behave
the same in general.

## Verification split

- RFC 8785 canonical bytes and SHA-256 of the ten `canonical-bytes-jcs-v2` cases. Runner: aeoess via
  `crossrun/rust-jcs-admit`, Mode B, author-produced, implementation: `jcs-admit` 0.1.5. The runner authored the
  vectors, so the record is not independent.
- No independent record exists for this layer. It is queued in `docs/OPEN-RUNS.md`.

These records are attributed per layer. Merge of this record is not an end-to-end verification or a verdict on
the implementation.

## Files

`SHA256SUMS.txt` covers the other three files here.
