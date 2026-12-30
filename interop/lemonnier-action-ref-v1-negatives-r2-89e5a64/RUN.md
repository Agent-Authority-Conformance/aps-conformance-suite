# action-ref v1 negatives, revision 2: a separately written Python reader

Run record. Runner: Laurent Lemonnier (iSoluce), @Laurent-Lemonnier. Original run 2026-12-28, repeated by him 2026-12-30.
His full report, with the reader and its unedited output, is in
[Laurent-Lemonnier/dps-scitt-decision-layer#2](https://github.com/Laurent-Lemonnier/dps-scitt-decision-layer/issues/2#issuecomment-8218483066).
He could not open the lab's run report issue with his integration and asked us to link the comment instead. The reader is not copied here.

## Pins

    vectors        fixtures/cross-stack/action-ref-v1-negatives/revision-2/vectors.json at 89e5a64a019aba8b6c61d888bfc2b1b67e5c30ef
                   sha256 0f673e760f6b9cf8123a069df7a0a9dcb69b213d6c093b4b39fa892eda75bd88
    specification  giskard09/argentum-core docs/spec/action-ref.md at 623ee0a442b9b402e524ae8051bb15dbf4e1f73c
                   sha256 d07007090ef360d21e4dafb353b82800a4040051ec828b2daea6c8d55b7b4c91
    replay.py      sha256 f89f6f2b2c88a81c51ff2e3345090b3415aa2dc43b202099983680cf6204b061
    result.log     sha256 fa06bd5edf96b11e59d321b7c73ca07bd0c18befd8d8570bb50b76a424ecca62
    environment    Linux, CPython 3.12.16, agent-action-capsule 0.16.0 for JCS, hashlib for SHA-256 (as reported)

## Result, as reported

- All 14 acceptance decisions agree with the fixture.
- All 11 in-domain canonical byte strings and SHA-256 digests match. Three claims match and eight differ, as declared.
- Three inputs stop before hashing.
- One stage label differs. For `neg-b01-epoch-integer` the reader reports a domain rejection and the fixture says `grammar_reject`. The input is rejected before hashing either way. The lab agrees with the runner, see `CLARIFICATIONS.md` in the family.

## Verification split

- Acceptance decisions and stage classification, 14 cases; Laurent Lemonnier; Mode B; author-produced; his own reader, which decides domain membership. The runner proposed this label himself.
- Canonical bytes and SHA-256 digests, 11 in-domain cases; Laurent Lemonnier; Mode B; JCS from agent-action-capsule 0.16.0 and SHA-256 from Python's hashlib, neither written by the runner according to his report.

The runner did not write the vectors or the specification. His reader is separate from the APS SDK and from argentum-core.

## Reproduction by the lab maintainer

On 2026-12-30 aeoess extracted the reader from the comment and checked its digest and both input digests. It ran with a different JCS library (`jcs` 0.3.0) under Python 3.14 on macOS. Exit 0, and the output is byte-identical to the published log. This is a reproduction of the runner's reader by the fixture's author, not a second independent run.

## What this run does not show

It covers these 14 inputs only. It is not a general validator and not a claim of conformance with action-ref v1.
