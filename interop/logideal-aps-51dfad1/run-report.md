# Run report: aps-conformance-suite@51dfad1 on Windows / Node 22.23.4

Who ran it: LogiDeal
Date: 2026-12-29
Run mode: A: reproduction, this repository's runner in my environment
Implementation name: aps-conformance-suite reference runner (npm test)
Implementation repo and commit or version: https://github.com/Agent-Authority-Conformance/aps-conformance-suite at 51dfad1cc318f2c847ea473cffefae5a94d3544c (v0.1.0)
Corpus reference: 51dfad1cc318f2c847ea473cffefae5a94d3544c
Environment: Node.js 22.23.4, npm 10.9.9, Windows (Git Bash), TypeScript runner shipped in this repository
Author-produced or independent: independent. LogiDeal authored neither the corpus vectors, the claim inputs, nor the runner implementation whose output supplies this reproduction.
Suspected defective vectors: None observed. 13 fixture files, 97 vectors, 93 passed, 0 failed, 4 corpus-declared skips; fail-loud confirmed the skip list matches the allowlist exactly.

Scope: This record captures a Mode A reproduction of the published APS reference runner on this machine. LogiDeal does not implement APS, does not claim APS conformance, and this run report is not an endorsement of any system. LogiDeal is an early local-first prototype with zero real users and zero real deals.

## Source revision provenance

The source run was a GitHub codeload archive of `Agent-Authority-Conformance/aps-conformance-suite` at `51dfad1cc318f2c847ea473cffefae5a94d3544c`, not a Git checkout. That is why the verbatim command output below contains the extracted archive directory name `aps-conformance-suite-main` in file paths.

Archive SHA-256: `3252bd7fa537ecce848b7ddeaf77cbb57fd583efca3a07d8b48e4d962e45b65a`.

To establish that the extracted archive corresponds to `51dfad1`, all 1735 files in `git ls-tree -r 51dfad1cc318f2c847ea473cffefae5a94d3544c` were compared against the extracted tree by git blob SHA-1: 1735 matched, 0 differed, 0 missing, 0 extra (excluding `node_modules` installed by `npm ci --include=dev`). The fork commit submitting this report (`dba9922`) has `51dfad1` as its parent, so the same tree is also verifiable from the fork's Git history.

## Per-vector results

Mode A: verbatim runner output, reproduced below without summary or trimming.

## Verbatim command and output

Commands:

````text
npm ci --include=dev
npm test
````

`npm ci --include=dev` output:

````text

added 30 packages, and audited 31 packages in 49s

14 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
````

`npm test` output (4239 lines, uncut; SHA-256 bab6993bf744a861ac4cc73ed2db20cb0bee97b49968b78124951e19c3994565):

````text

> aps-conformance-suite@0.1.0 test
> npm run typecheck && npm run test:digest-integrity && npm run test:manifest-integrity && npm run test:cross-stack-registry && npm run test:readme-inventory && npm run verify && npm run test:fail-loud && npm run test:canonical-bytes && npm run verify:envoys-rfc9421 && npm run verify:a2a-1496-negative-paths && npm run verify:sk-function-invocation && npm run verify:aae-envelope && npm run test:aae-envelope-revocation-evidence && npm run verify:two-wrapper-attribution && npm run verify:accountability-record && npm run verify:read-fidelity-receipt && npm run verify:receipt-decision-relation && npm run verify:receipt-decision-relation:flip && npm run test:layered-gate-mutation && npm run verify:revocation-resolution-forward-compat && npm run verify:action-result-binding && npm run verify:ancestor-revocation-chain && npm run verify:issuance-refusal-expiry && npm run verify:authority-revocation-record && npm run verify:single-chain-selection && npm run verify:key-rotation-historical && npm run verify:sponsor-handover && npm run verify:cached-authorization-revocation && npm run verify:runtime-authority-denial-continuity && npm run verify:arap-binding && npm run verify:arap-reevaluation-context && npm run test:runtime-authority-n1 && npm run verify:approval-single-use && npm run verify:approval-authority-expiry && npm run verify:authority-epoch-rollback && npm run verify:conflicting-status-sources && npm run verify:conflicting-status-sources:sdk-ts && npm run verify:lifecycle-infrastructure-failure && npm run verify:lifecycle-evidence-and-record && npm run verify:activation-not-established && npm run verify:lifecycle-time-and-scheduling && npm run verify:lifecycle-expiry-and-renewal && npm run verify:chain-selection-no-union && npm run verify:suspension-cause-composition && npm run verify:lifecycle-conferral-without-authority && npm run verify:lifecycle-subdelegation-edges && npm run verify:lifecycle-multiple-principals-and-conflict && npm run verify:lifecycle-principal-events && npm run verify:lifecycle-fiduciary-succession && npm run verify:lifecycle-agent-renunciation && npm run verify:lifecycle-principal-unreachable && npm run verify:lifecycle-root-authority-succession && npm run verify:lifecycle-outside-the-chain-standing && npm run verify:lifecycle-organization-events && npm run verify:lifecycle-credential-events && npm run verify:lifecycle-credential-events:sdk-ts && npm run verify:lifecycle-identifier-reuse-and-rename && npm run verify:lifecycle-shared-identity && npm run verify:capability-binding-drift && npm run verify:lifecycle-agent-side-events && npm run verify:lifecycle-policy-change && npm run verify:lifecycle-legal-regulatory-events && npm run verify:lifecycle-third-party-reliance-notice && npm run verify:lifecycle-purpose-exhaustion && npm run verify:teardown-accounting && npm run verify:lease-revocation-axes && npm run verify:lease-revocation-axes:r3 && npm run verify:lease-revocation-axes:sdk && npm run test:lease-revocation-axes && npm run verify:argument-designated-resources


> aps-conformance-suite@0.1.0 typecheck
> tsc --noEmit


> aps-conformance-suite@0.1.0 test:digest-integrity
> node tests/digest-integrity.test.mjs

digest set OK: candidates/abisheakp197-stolen-key-cannot-self-report-measurement/CHECKSUMS.sha256 (2 entries)
digest set OK: candidates/aeoess-relationship-revocation-propagation/CHECKSUMS.sha256 (39 entries)
digest set OK: candidates/cirisai-ceg-rows/CHECKSUMS.sha256 (5 entries)
digest set OK: candidates/giskard09-billing-commitment/CHECKSUMS.sha256 (2 entries)
digest set OK: candidates/icam-temporal-derivation/CHECKSUMS.sha256 (6 entries)
digest set OK: candidates/moltycel-aae-vectors/CHECKSUMS.sha256 (64 entries)
digest set OK: candidates/scelto-poppy-128-woo-runs/CHECKSUMS.sha256 (19 entries)
digest set OK: candidates/silentpartnercoding-wimse-agent-mandate/CHECKSUMS.sha256 (36 entries)
digest set OK: candidates/tactiq-tpm-bound-key/CHECKSUMS.sha256 (25 entries)
digest set OK: fixtures/activation-not-established/CHECKSUMS.sha256 (9 entries)
digest set OK: fixtures/authority-epoch-rollback/CHECKSUMS.sha256 (1 entries)
digest set OK: fixtures/chain-selection-no-union/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/conflicting-status-sources/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/cross-stack/tool-manifest-digest/results/03-aeoess-probity-reader-run/SHA256SUMS.txt (3 entries)
digest set OK: fixtures/cross-stack/tool-manifest-digest/results/04-aeoess-native-mode-a-run/SHA256SUMS.txt (4 entries)
digest set OK: fixtures/cross-stack/tool-manifest-digest/results/05-aeoess-native-mode-a-annotations-run/SHA256SUMS.txt (3 entries)
digest set OK: fixtures/cross-stack/tool-manifest-digest/results/06-aeoess-probity-reader-annotations-run/SHA256SUMS.txt (4 entries)
digest set OK: fixtures/cross-stack/tool-manifest-digest/results/07-aeoess-python-check-annotations-run/SHA256SUMS.txt (6 entries)
digest set OK: fixtures/lease-revocation-axes/SHA256SUMS.txt (4 entries)
digest set OK: fixtures/lease-revocation-axes/revision-2/SHA256SUMS.txt (5 entries)
digest set OK: fixtures/lease-revocation-axes/revision-3/SHA256SUMS.txt (3 entries)
digest set OK: fixtures/lifecycle-agent-renunciation/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-credential-events/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-evidence-and-record/CHECKSUMS.sha256 (10 entries)
digest set OK: fixtures/lifecycle-expiry-and-renewal/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-fiduciary-succession/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-infrastructure-failure/CHECKSUMS.sha256 (10 entries)
digest set OK: fixtures/lifecycle-legal-regulatory-events/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-multiple-principals-and-conflict/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-organization-events/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-outside-the-chain-standing/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-principal-events/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-principal-unreachable/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-purpose-exhaustion/CHECKSUMS.sha256 (3 entries)
digest set OK: fixtures/lifecycle-root-authority-succession/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/lifecycle-shared-identity-with-no-accountable-principal/CHECKSUMS.sha256 (10 entries)
digest set OK: fixtures/lifecycle-subdelegation-edges/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-third-party-reliance-notice/CHECKSUMS.sha256 (2 entries)
digest set OK: fixtures/lifecycle-time-and-scheduling/CHECKSUMS.sha256 (7 entries)
digest set OK: fixtures/suspension-cause-composition/CHECKSUMS.sha256 (9 entries)
digest set OK: interop/a2a-go-368-jcs-ea003f9/CHECKSUMS.sha256 (4 entries)
digest set OK: interop/a2a-go-368-jcs/CHECKSUMS.sha256 (4 entries)
digest set OK: interop/aae-a2a-client-08f41146/CHECKSUMS.sha256 (26 entries)
digest set OK: interop/agent-passport-v2-readers-407ca2d5/CHECKSUMS.sha256 (3 entries)
digest set OK: interop/amep-aps-chain-d9ede57-reproduction-aeoess/SHA256SUMS.txt (7 entries)
digest set OK: interop/amep-aps-chain-d9ede57/SHA256SUMS.txt (3 entries)
digest set OK: interop/amep-aps-key-rotation-a282797/SHA256SUMS.txt (4 entries)
digest set OK: interop/arpa-v0.9.5-1ec3008/CHECKSUMS.sha256 (5 entries)
digest set OK: interop/ca2a-validity-window-d3db81c/CHECKSUMS.sha256 (3 entries)
digest set OK: interop/cosai-odis-148dc41/SHA256SUMS.txt (15 entries)
digest set OK: interop/cosai-ws4-149-decision-to-effect/SHA256SUMS.txt (19 entries)
digest set OK: interop/cosai-ws4-189-evidence-sufficiency/SHA256SUMS.txt (10 entries)
digest set OK: interop/cryptovalid-opencore-aps-da95834/SHA256SUMS.txt (5 entries)
digest set OK: interop/inam-x402-counterparty-f8a1927/CHECKSUMS.sha256 (6 entries)
digest set OK: interop/jcs-admit-0.1.1-canonical-bytes-da95834/SHA256SUMS.txt (3 entries)
digest set OK: interop/jcs-admit-0.1.3-canonical-bytes-b9918fc/SHA256SUMS.txt (3 entries)
digest set OK: interop/jcs-admit-0.1.5-canonical-bytes-5e572d3/SHA256SUMS.txt (3 entries)
digest set OK: interop/mih-sato-composition-00/SHA256SUMS.txt (33 entries)
digest set OK: interop/mih-sato-composition-00/corpus/examples/composition/caid-aec-aeb-capsule-v1/CHECKSUMS.sha256 (4 entries)
digest set OK: interop/mih-sato-composition-00/corpus/examples/composition/cross-slot-conformance-v1/CHECKSUMS.sha256 (4 entries)
digest set OK: interop/receipt-signature-veritasacta-verify-0.10.21-8f81e376/SHA256SUMS.txt (16 entries)
digest set OK: interop/rttp-iqa-aae-moltycel-vectors-6bb462f/SHA256SUMS.txt (6 entries)
digest set OK: interop/rttp-iqa-grant-ref-replay-sparysh-20186f3/SHA256SUMS.txt (19 entries)
digest set OK: interop/rttp-iqa-icam-temporal-derivation-3c36e95/SHA256SUMS.txt (16 entries)
digest set OK: interop/rttp-iqa-icam-temporal-derivation-3c36e95/vendor/CHECKSUMS.sha256 (6 entries)
digest set OK: interop/rttp-iqa-lease-boundary-replay-sparysh-0e0064b/SHA256SUMS.txt (19 entries)
digest set OK: interop/rttp-iqa-lra-runner-lease-revocation-axes-8cb2e24/SHA256SUMS.txt (10 entries)
digest set OK: interop/rttp-iqa-lra-runner-lease-revocation-axes-8cb2e24/vendor/SHA256SUMS.txt (2 entries)
digest set OK: interop/rttp-iqa-lra-runner-lease-revocation-axes-rev3-42eb417/SHA256SUMS.txt (14 entries)
digest set OK: interop/rttp-iqa-lra-runner-lease-revocation-axes-rev3-42eb417/vendor-r3/SHA256SUMS.txt (2 entries)
digest set OK: interop/rttp-iqa-lra-runner-lease-revocation-axes-rev3-42eb417/vendor/SHA256SUMS.txt (2 entries)
digest set OK: interop/sharif-aat-03/SHA256SUMS.txt (17 entries)
digest set OK: interop/sparysh-reading-aeoess-presenter-key-possession-6ad8468/SHA256SUMS.txt (26 entries)
digest set OK: interop/sparysh-reading-aicent-grant-ref-20186f3/SHA256SUMS.txt (25 entries)
digest set OK: interop/sparysh-reading-aicent-lease-boundary-0e0064b/SHA256SUMS.txt (23 entries)
digest set OK: interop/sparysh-reading-cirisai-ceg-rows-7a8b392/SHA256SUMS.txt (33 entries)
digest set OK: interop/vaid-a2a-0.1.1-cleanroom-ca6077a2/CHECKSUMS.sha256 (8 entries)
digest set OK: interop/vaid-a2a-main-abe1448-cleanroom-fa652557/CHECKSUMS.sha256 (12 entries)
digest set OK: interop/vaid-a2a-main-e79dee2-cleanroom-14ec8164/CHECKSUMS.sha256 (15 entries)
digest set OK: interop/verax-accountability-record-f59ece9/SHA256SUMS.txt (3 entries)
digest set OK: interop/wasmagent-aep-0.1.12-blind/CHECKSUMS.sha256 (24 entries)
digest set OK: interop/wasmagent-aep-2026-09-13-03/CHECKSUMS.sha256 (10 entries)
digest set OK: interop/x402-receipts-debc94f/CHECKSUMS.sha256 (5 entries)
digest integrity OK: 83 digest sets, 826 entries

> aps-conformance-suite@0.1.0 test:manifest-integrity
> tsx runners/ts/manifest-integrity.test.ts

manifest integrity: C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\manifest.json
  ok   manifest declares a fixtures array
  ok   manifest declares totals
  ok   totals.fixtures equals the entry count
  ok   totals.vectors equals the sum of vector_count
  ok   bilateral-delegation / bilateral-delegation/canonicalize-fixture-v1.json: vector_count is a positive integer
  ok   bilateral-delegation / bilateral-delegation/canonicalize-fixture-v1.json: (category, path) is not a duplicate
  ok   bilateral-delegation / bilateral-delegation/canonicalize-fixture-v1.json: is not a fixtures/cross-stack path
  ok   bilateral-delegation / bilateral-delegation/canonicalize-fixture-v1.json: file exists
  ok   bilateral-delegation / bilateral-delegation/canonicalize-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   inference-session / inference-session/inference-session-fixtures.json: vector_count is a positive integer
  ok   inference-session / inference-session/inference-session-fixtures.json: (category, path) is not a duplicate
  ok   inference-session / inference-session/inference-session-fixtures.json: is not a fixtures/cross-stack path
  ok   inference-session / inference-session/inference-session-fixtures.json: file exists
  ok   inference-session / inference-session/inference-session-fixtures.json: canonical_sha256 matches the file bytes
  ok   inference-session / inference-session/inference-session-fixtures.json: unasserted_negatives states a reason
  ok   inference-session / inference-session/inference-session-fixtures.json: unasserted_negatives.vectors is a non-empty array of names
  ok   inference-session / inference-session/inference-session-fixtures.json: unasserted_negatives names an existing vector "expired-validity-window"
  ok   inference-session / inference-session/inference-session-fixtures.json: "expired-validity-window" really is a declared negative
  ok   inference-session / inference-session/inference-session-fixtures.json: unasserted_negatives names an existing vector "sequence-gap"
  ok   inference-session / inference-session/inference-session-fixtures.json: "sequence-gap" really is a declared negative
  ok   inference-session / inference-session/inference-session-fixtures.json: unasserted_negatives names an existing vector "replay-same-sequence"
  ok   inference-session / inference-session/inference-session-fixtures.json: "replay-same-sequence" really is a declared negative
  ok   instruction-provenance / instruction-provenance/canonicalize-fixture-v1.json: vector_count is a positive integer
  ok   instruction-provenance / instruction-provenance/canonicalize-fixture-v1.json: (category, path) is not a duplicate
  ok   instruction-provenance / instruction-provenance/canonicalize-fixture-v1.json: is not a fixtures/cross-stack path
  ok   instruction-provenance / instruction-provenance/canonicalize-fixture-v1.json: file exists
  ok   instruction-provenance / instruction-provenance/canonicalize-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   aivss-scenarios / aivss-scenarios/manifest.json: vector_count is a positive integer
  ok   aivss-scenarios / aivss-scenarios/manifest.json: (category, path) is not a duplicate
  ok   aivss-scenarios / aivss-scenarios/manifest.json: is not a fixtures/cross-stack path
  ok   aivss-scenarios / aivss-scenarios/manifest.json: file exists
  ok   aivss-scenarios / aivss-scenarios/manifest.json: canonical_sha256 matches the file bytes
  ok   canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json: vector_count is a positive integer
  ok   canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json: (category, path) is not a duplicate
  ok   canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json: is not a fixtures/cross-stack path
  ok   canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json: file exists
  ok   canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json: canonical_sha256 matches the file bytes
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector_count is a positive integer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: (category, path) is not a duplicate
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: is not a fixtures/cross-stack path
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: file exists
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: required_layers is a non-empty array
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layers is an object
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: required layer "crypto" is declared
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "crypto" declares owns_rejection_kinds
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: rejection_kind "signature" is owned by exactly one layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: rejection_kind "digest_mismatch" is owned by exactly one layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "crypto" error_binding SIGNATURE_INVALID names an instance path and keyword
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "crypto" error_binding ACTION_DIGEST_MISMATCH names an instance path and keyword
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: required layer "schema" is declared
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "schema" declares owns_rejection_kinds
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: rejection_kind "schema" is owned by exactly one layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "schema" error_binding DECISION_NOT_IN_ENUM names an instance path and keyword
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: layer "schema" error_binding SIG_ALG_NOT_CANONICAL names an instance path and keyword
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" declares the Draft 2020-12 dialect
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" declares an instance_pointer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" names its validator as name@version
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" validator ajv@8.20.0 matches the version package.json pins
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" declares a schema_path
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" schema file exists
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: schema layer "schema" schema_sha256 matches the schema bytes
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-tampered-payload" rejection_kind "digest_mismatch" is owned by a required layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-tampered-payload" expected_error_code ACTION_DIGEST_MISMATCH is bound on layer "crypto"
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-wrong-key" rejection_kind "signature" is owned by a required layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-wrong-key" expected_error_code SIGNATURE_INVALID is bound on layer "crypto"
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-schema-decision" rejection_kind "schema" is owned by a required layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-schema-decision" expected_error_code DECISION_NOT_IN_ENUM is bound on layer "schema"
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-type-relabel" rejection_kind "signature" is owned by a required layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-type-relabel" expected_error_code SIGNATURE_INVALID is bound on layer "crypto"
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-sig-alg-lowercase" rejection_kind "schema" is owned by a required layer
  ok   accountability-record / accountability-record/accountability-record-fixture-v1.json: vector "negative-sig-alg-lowercase" expected_error_code SIG_ALG_NOT_CANONICAL is bound on layer "schema"
  ok   read-fidelity-receipt / read-fidelity-receipt/read-fidelity-receipt-fixture-v1.json: vector_count is a positive integer
  ok   read-fidelity-receipt / read-fidelity-receipt/read-fidelity-receipt-fixture-v1.json: (category, path) is not a duplicate
  ok   read-fidelity-receipt / read-fidelity-receipt/read-fidelity-receipt-fixture-v1.json: is not a fixtures/cross-stack path
  ok   read-fidelity-receipt / read-fidelity-receipt/read-fidelity-receipt-fixture-v1.json: file exists
  ok   read-fidelity-receipt / read-fidelity-receipt/read-fidelity-receipt-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   actionref-canonical / actionref-canonical/actionref-canonical-fixture-v1.json: vector_count is a positive integer
  ok   actionref-canonical / actionref-canonical/actionref-canonical-fixture-v1.json: (category, path) is not a duplicate
  ok   actionref-canonical / actionref-canonical/actionref-canonical-fixture-v1.json: is not a fixtures/cross-stack path
  ok   actionref-canonical / actionref-canonical/actionref-canonical-fixture-v1.json: file exists
  ok   actionref-canonical / actionref-canonical/actionref-canonical-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   bilateral-pair / bilateral-pair/bilateral-pair-fixture-v1.json: vector_count is a positive integer
  ok   bilateral-pair / bilateral-pair/bilateral-pair-fixture-v1.json: (category, path) is not a duplicate
  ok   bilateral-pair / bilateral-pair/bilateral-pair-fixture-v1.json: is not a fixtures/cross-stack path
  ok   bilateral-pair / bilateral-pair/bilateral-pair-fixture-v1.json: file exists
  ok   bilateral-pair / bilateral-pair/bilateral-pair-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   bilateral-golden / bilateral-golden/bilateral-golden-fixture-v1.json: vector_count is a positive integer
  ok   bilateral-golden / bilateral-golden/bilateral-golden-fixture-v1.json: (category, path) is not a duplicate
  ok   bilateral-golden / bilateral-golden/bilateral-golden-fixture-v1.json: is not a fixtures/cross-stack path
  ok   bilateral-golden / bilateral-golden/bilateral-golden-fixture-v1.json: file exists
  ok   bilateral-golden / bilateral-golden/bilateral-golden-fixture-v1.json: canonical_sha256 matches the file bytes
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v1.json: vector_count is a positive integer
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v1.json: (category, path) is not a duplicate
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v1.json: is not a fixtures/cross-stack path
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v1.json: file exists
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v1.json: canonical_sha256 matches the file bytes
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v2.json: vector_count is a positive integer
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v2.json: (category, path) is not a duplicate
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v2.json: is not a fixtures/cross-stack path
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v2.json: file exists
  ok   canonical-bytes / canonical-bytes/canonical-bytes-jcs-v2.json: canonical_sha256 matches the file bytes
  ok   merkle-root-parity / merkle-root-parity/vectors.json: vector_count is a positive integer
  ok   merkle-root-parity / merkle-root-parity/vectors.json: (category, path) is not a duplicate
  ok   merkle-root-parity / merkle-root-parity/vectors.json: is not a fixtures/cross-stack path
  ok   merkle-root-parity / merkle-root-parity/vectors.json: file exists
  ok   merkle-root-parity / merkle-root-parity/vectors.json: canonical_sha256 matches the file bytes
  ok   layered_families is an array of category names
  ok   every category in layered_families declares a layer declaration
  ok   every category that declares layers is named in layered_families
  ok   schemas is an array
  ok   schema on disk is inventoried: accountability-record/accountability-record.schema.json
  ok   schema on disk is inventoried: canonical-bytes/crossrun-result.schema.json
  ok   schema on disk is inventoried: read-fidelity-receipt/read-fidelity-receipt.schema.json
  ok   inventoried schema exists on disk: accountability-record/accountability-record.schema.json
  ok   inventoried schema exists on disk: read-fidelity-receipt/read-fidelity-receipt.schema.json
  ok   inventoried schema exists on disk: canonical-bytes/crossrun-result.schema.json
  ok   schema accountability-record/accountability-record.schema.json: declares a dialect
  ok   schema accountability-record/accountability-record.schema.json: states what enforces it
  ok   schema accountability-record/accountability-record.schema.json: $schema matches the declared dialect
  ok   schema accountability-record/accountability-record.schema.json: sha256 matches the file bytes
  ok   schema accountability-record/accountability-record.schema.json: inventory digest agrees with layer "schema" of accountability-record
  ok   schema read-fidelity-receipt/read-fidelity-receipt.schema.json: declares a dialect
  ok   schema read-fidelity-receipt/read-fidelity-receipt.schema.json: states what enforces it
  ok   schema read-fidelity-receipt/read-fidelity-receipt.schema.json: $schema matches the declared dialect
  ok   schema read-fidelity-receipt/read-fidelity-receipt.schema.json: sha256 matches the file bytes
  ok   schema canonical-bytes/crossrun-result.schema.json: declares a dialect
  ok   schema canonical-bytes/crossrun-result.schema.json: states what enforces it
  ok   schema canonical-bytes/crossrun-result.schema.json: $schema matches the declared dialect
  ok   schema canonical-bytes/crossrun-result.schema.json: sha256 matches the file bytes

manifest integrity OK: 13 entries, 96 vectors

> aps-conformance-suite@0.1.0 test:cross-stack-registry
> node tests/cross-stack-registry.test.mjs

cross-stack registry: C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\cross-stack\index.json
  ok   index declares a non-empty kind enum
  ok   index declares an entries array
  ok   aat-amdal: declared once
  ok   aat-amdal: kind is in the enum
  ok   aat-amdal: directory exists
  ok   action-ref-v1-negatives: declared once
  ok   action-ref-v1-negatives: kind is in the enum
  ok   action-ref-v1-negatives: directory exists
  ok   argentum-action-ref-v1v2: declared once
  ok   argentum-action-ref-v1v2: kind is in the enum
  ok   argentum-action-ref-v1v2: directory exists
  ok   ctef-v0.3.1: declared once
  ok   ctef-v0.3.1: kind is in the enum
  ok   ctef-v0.3.1: directory exists
  ok   mcp-audit-gateway-v0.6: declared once
  ok   mcp-audit-gateway-v0.6: kind is in the enum
  ok   mcp-audit-gateway-v0.6: directory exists
  ok   nobulex-bilateral-v0: declared once
  ok   nobulex-bilateral-v0: kind is in the enum
  ok   nobulex-bilateral-v0: directory exists
  ok   oracle-safety-check: declared once
  ok   oracle-safety-check: kind is in the enum
  ok   oracle-safety-check: directory exists
  ok   receipts-aeoess: declared once
  ok   receipts-aeoess: kind is in the enum
  ok   receipts-aeoess: directory exists
  ok   receipts-amdal: declared once
  ok   receipts-amdal: kind is in the enum
  ok   receipts-amdal: directory exists
  ok   synthetic: declared once
  ok   synthetic: kind is in the enum
  ok   synthetic: directory exists
  ok   token-exchange-attenuation-v0: declared once
  ok   token-exchange-attenuation-v0: kind is in the enum
  ok   token-exchange-attenuation-v0: directory exists
  ok   tool-manifest-digest: declared once
  ok   tool-manifest-digest: kind is in the enum
  ok   tool-manifest-digest: directory exists
  ok   aat-amdal: is declared in index.json
  ok   action-ref-v1-negatives: is declared in index.json
  ok   argentum-action-ref-v1v2: is declared in index.json
  ok   ctef-v0.3.1: is declared in index.json
  ok   mcp-audit-gateway-v0.6: is declared in index.json
  ok   nobulex-bilateral-v0: is declared in index.json
  ok   oracle-safety-check: is declared in index.json
  ok   receipts-aeoess: is declared in index.json
  ok   receipts-amdal: is declared in index.json
  ok   synthetic: is declared in index.json
  ok   token-exchange-attenuation-v0: is declared in index.json
  ok   tool-manifest-digest: is declared in index.json
  ok   no declared path is missing from disk

cross-stack registry OK: 12 directories, all declared

> aps-conformance-suite@0.1.0 test:readme-inventory
> node tests/readme-inventory.test.mjs

README inventory drift check
  ok   markers present
  ok   README inventory matches the generator

README inventory OK

> aps-conformance-suite@0.1.0 verify
> tsx runners/ts/verify.ts

APS conformance suite v0.1.0
fixtures: 13 files

  bilateral-delegation         pass=10  fail=0  skip=0
  inference-session            pass=4  fail=0  skip=3
  instruction-provenance       pass=10  fail=0  skip=0
  aivss-scenarios              pass=10  fail=0  skip=0
  canonical-bytes              pass=18  fail=0  skip=1
  accountability-record        pass=12  fail=0  skip=0
  read-fidelity-receipt        pass=9  fail=0  skip=0
  actionref-canonical          pass=6  fail=0  skip=0
  bilateral-pair               pass=6  fail=0  skip=0
  bilateral-golden             pass=2  fail=0  skip=0
  merkle-root-parity           pass=6  fail=0  skip=0

SKIPPED (not counted as passing):
  inference-session / inference-session/inference-session-fixtures.json / expired-validity-window: declared unasserted negative: These three vectors declare expected_verification:false for a POLICY rejection -- an expired validity window, a gap in the sequence chain, a replayed sequence number -- and no verifier in this repository evaluates validity windows or sequence continuity. The generic runner checks their canonical bytes and their signature, both of which are valid by construction, so a negative reaching that branch would otherwise be reported as a clean pass. They carry neither rejection_kind nor expected_error_code, so the gate has nothing to assert the rejection against; supplying those fields would change published vector expectations. Until a verifier for these semantics exists, these vectors are reported as SKIP with this reason and are not counted as passing. A negative of this shape that is not named here is a FAILURE, so a fourth one cannot appear silently.
  inference-session / inference-session/inference-session-fixtures.json / sequence-gap: declared unasserted negative: These three vectors declare expected_verification:false for a POLICY rejection -- an expired validity window, a gap in the sequence chain, a replayed sequence number -- and no verifier in this repository evaluates validity windows or sequence continuity. The generic runner checks their canonical bytes and their signature, both of which are valid by construction, so a negative reaching that branch would otherwise be reported as a clean pass. They carry neither rejection_kind nor expected_error_code, so the gate has nothing to assert the rejection against; supplying those fields would change published vector expectations. Until a verifier for these semantics exists, these vectors are reported as SKIP with this reason and are not counted as passing. A negative of this shape that is not named here is a FAILURE, so a fourth one cannot appear silently.
  inference-session / inference-session/inference-session-fixtures.json / replay-same-sequence: declared unasserted negative: These three vectors declare expected_verification:false for a POLICY rejection -- an expired validity window, a gap in the sequence chain, a replayed sequence number -- and no verifier in this repository evaluates validity windows or sequence continuity. The generic runner checks their canonical bytes and their signature, both of which are valid by construction, so a negative reaching that branch would otherwise be reported as a clean pass. They carry neither rejection_kind nor expected_error_code, so the gate has nothing to assert the rejection against; supplying those fields would change published vector expectations. Until a verifier for these semantics exists, these vectors are reported as SKIP with this reason and are not counted as passing. A negative of this shape that is not named here is a FAILURE, so a fourth one cannot appear silently.
  canonical-bytes / canonical-bytes/canonical-bytes-diff-v032.json / <file>: explicit skip: single-object preimage-diff fixture; deep-verified in runners/ts/canonical-bytes-qntm-v0.3.2.test.ts, not assertable by the manifest runner

TOTAL: 97 vectors  pass=93  fail=0  skip=4

> aps-conformance-suite@0.1.0 test:fail-loud
> tsx runners/ts/fail-loud-and-wire.test.ts

fail-loud + wired-vector + allowlist test
  ok   real fixtures exit 0
  ok   actionref-canonical asserted (pass=6 fail=0 skip=0)
  ok   bilateral-pair asserted (pass=6 fail=0 skip=0)
  ok   skipped names == allowlist (no unexpected skip appearing)
  ok   skipped names == allowlist (no declared skip disappearing)
  ok   skipped set exactly matches the allowlist
  ok   one printed skip line per skipped vector
  ok   every printed skip line carries a reason
  ok   allowlist canonical-bytes: dedicated verifier test:canonical-bytes runs in npm test
  ok   allowlist inference-session: has no verifier, and says why
  ok   corrupted action_ref makes runner exit non-zero
  ok   corruption is reported as a failure, not a skip
  ok   unrecognized vector shape makes runner exit non-zero
  ok   unrecognized shape names the offending vector

PASSED: fail-loud enforced, actionref-canonical + bilateral-pair wired, skips governed by the named allowlist

> aps-conformance-suite@0.1.0 test:canonical-bytes
> tsx runners/ts/canonical-bytes-qntm-v0.3.2.test.ts

  PASS  pre-fix sha256 (legacy concat) matches fixture
  PASS  pre-fix canonical_bytes_hex matches concat hex
  PASS  post-fix sha256 (canonical JSON via vendored JCS) matches fixture
  PASS  post-fix canonical bytes utf-8 match fixture (vendored JCS == python json.dumps sort_keys)
  PASS  post-fix canonical bytes hex matches fixture
  PASS  pre-fix and post-fix hashes diverge
  PASS  extended legacy input reproduces ambiguity-original chain_hash
  PASS  collision concat input reproduces ambiguity-collision chain_hash
  PASS  collision: two semantically different inputs produce same legacy hash
  PASS  canonical JSON path produces different hashes for the two inputs (collision class eliminated)

canonical-bytes-qntm-v0.3.2: 10/10 pass
  Pre-fix hash:  sha256:53cce2bf015723f6ffe2eb31cccae5de9237c69c4ae49e3900a9295be7d6a332
  Post-fix hash: sha256:040cfc8c93e252c8f9f524d9f947987a7a1e9bff7fc2952e0aa9ffe553811c69

> aps-conformance-suite@0.1.0 verify:envoys-rfc9421
> tsx fixtures/composition/envoys-rfc9421/verify.ts


== L1: RFC 9421 wire signature ==
  PASS  public_key_hex matches re-derived
  PASS  content-digest header byte-match
  PASS  signature-input header byte-match
  PASS  signature header byte-match
  PASS  signature-base byte-match
  PASS  signature_value_base64 byte-match
  PASS  signature_value_base64 matches §13 V2 spec
  PASS  ed25519 verify(signature, signature-base, public_key) returns true

== L2: bilateral_receipt envelope ==
  PASS  L2.requestingAgentId pubkey matches wire-agent pubkey
  PASS  L2.servingAgent pubkey matches seed-0x01 derivation
  PASS  L2.receipt.receiptId pinned
  PASS  requestingAgentSignature byte-match
  PASS  servingAgentSignature byte-match
  PASS  canonical_receipt_body byte-match
  PASS  canonical_receipt_body sha256 byte-match
  PASS  ed25519 verify of requestingAgentSignature returns true
  PASS  ed25519 verify of servingAgentSignature returns true
  PASS  L2 binds L1 request body hash
  PASS  L2 binds L1 signature value hash
  PASS  L2 evidenceCommitments[0].credentialHash matches L1 sig hash

== L3: 3-link APS delegation chain ==
  PASS  chain root pubkey
  PASS  chain middle pubkey
  PASS  chain leaf pubkey
  PASS  final_delegatee_public_key_hex matches wire-agent pubkey
  PASS  chain has exactly 3 links
  PASS  root delegation id
  PASS  middle delegation id
  PASS  leaf delegation id
  PASS  root signature byte-match
  PASS  middle signature byte-match
  PASS  leaf signature byte-match
  PASS  verifyObject(root) returns true
  PASS  verifyObject(middle) returns true
  PASS  verifyObject(leaf) returns true
  PASS  scope narrows root → middle
  PASS  scope narrows middle → leaf
  PASS  middle.delegator equals root.delegatee
  PASS  leaf.delegator equals middle.delegatee
  PASS  leaf.delegatee equals wire-agent did:key
  PASS  leaf.scope.constraints.bilateral_receipt_ref equals L2.receiptId
  PASS  leaf scope constraint binds the L2 fixture

envoys-rfc9421 composition: ALL PASS (L1 + L2 + L3 byte-match)

> aps-conformance-suite@0.1.0 verify:a2a-1496-negative-paths
> tsx fixtures/composition/a2a-1496-negative-paths/verify.ts

a2a-1496-negative-paths: running 4 of 4 declared fixture(s)
  PASS  01-scope-expansion.fixture.json [scope-expansion] (code=INVALID_CLAIM_SCOPE)
  PASS  02-depth-violation.fixture.json [depth-violation] (code=DELEGATION_DEPTH_EXCEEDED)
  PASS  03-signature-substitution.fixture.json [signature-substitution] (code=INVALID_SIGNATURE)
  PASS  04-validity-expired.fixture.json [validity-expired] (code=VALIDITY_EXPIRED)

a2a-1496-negative-paths: ALL PASS (4 of 4 declared fixture(s))

> aps-conformance-suite@0.1.0 verify:sk-function-invocation
> tsx runners/ts/sk-function-invocation/verify.ts

  PASS INVOKE  handle-correctness 0001-basic                         Agent-Authority-Conformance/aps-conformance-suite (ours)
  PASS INVOKE  handle-correctness 0002-unicode-fields                Agent-Authority-Conformance/aps-conformance-suite (ours)
  PASS INVOKE  handle-correctness 0003-empty-scope                   Agent-Authority-Conformance/aps-conformance-suite (ours)
  PASS INVOKE  handle-correctness 0004-ms-floor                      Agent-Authority-Conformance/aps-conformance-suite (ours)
  PASS INVOKE  handle-correctness 0005-ms-ceiling                    Agent-Authority-Conformance/aps-conformance-suite (ours)
  PASS DENY    handle-correctness neg-a01-received-order             Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:field_order_drift] recompute_mismatch: claimed 5fcfb521... recomputed fefa13ab...
  PASS DENY    handle-correctness neg-a02-reversed-order             Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:field_order_drift] recompute_mismatch: claimed 9c34dad6... recomputed 6f028fc9...
  PASS DENY    handle-correctness neg-b01-epoch-integer              Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:timestamp_form_drift] timestamp_grammar_violation: not an RFC 3339 UTC string with three fractional digits
  PASS DENY    handle-correctness neg-b02-second-precision           Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:timestamp_form_drift] recompute_mismatch: claimed 48862e66... recomputed d73b70c4...
  PASS DENY    handle-correctness neg-b03-microsecond-precision      Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:timestamp_form_drift] recompute_mismatch: claimed fa3f63e9... recomputed d461626a...
  PASS DENY    handle-correctness neg-c01-agent-id-lowercased        Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:casing_drift] recompute_mismatch: claimed b63e4aba... recomputed b5499f92...
  PASS DENY    handle-correctness neg-c02-agent-id-uppercased        Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:casing_drift] recompute_mismatch: claimed 2d555e3e... recomputed a7351a1d...
  PASS DENY    handle-correctness neg-d01-scope-changed              Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:payload_drift] recompute_mismatch: claimed 1bf527c8... recomputed 4aea7265...
  PASS DENY    handle-correctness neg-d02-action-type-changed        Agent-Authority-Conformance/aps-conformance-suite (ours)  [recompute-drift-v1-negative:payload_drift] recompute_mismatch: claimed 202f0cc8... recomputed e578a0a4...
  PASS INVOKE  handle-correctness 0001-basic                         giskard09/argentum-core (external)
  PASS INVOKE  handle-correctness 0002-unicode-fields                giskard09/argentum-core (external)
  PASS INVOKE  handle-correctness 0003-empty-scope                   giskard09/argentum-core (external)
  PASS INVOKE  handle-correctness 0004-ms-floor                      giskard09/argentum-core (external)
  PASS INVOKE  handle-correctness 0005-ms-ceiling                    giskard09/argentum-core (external)
  PASS DENY    handle-correctness neg-a01-received-order             giskard09/argentum-core (external)  [recompute-drift-v1-negative:field_order_drift] recompute_mismatch: claimed 5fcfb521... recomputed fefa13ab...
  PASS DENY    handle-correctness neg-a02-reversed-order             giskard09/argentum-core (external)  [recompute-drift-v1-negative:field_order_drift] recompute_mismatch: claimed 9c34dad6... recomputed 6f028fc9...
  PASS DENY    handle-correctness neg-b01-epoch-integer              giskard09/argentum-core (external)  [recompute-drift-v1-negative:timestamp_form_drift] timestamp_grammar_violation: not an RFC 3339 UTC string with three fractional digits
  PASS DENY    handle-correctness neg-b02-second-precision           giskard09/argentum-core (external)  [recompute-drift-v1-negative:timestamp_form_drift] recompute_mismatch: claimed 48862e66... recomputed d73b70c4...
  PASS DENY    handle-correctness neg-b03-microsecond-precision      giskard09/argentum-core (external)  [recompute-drift-v1-negative:timestamp_form_drift] recompute_mismatch: claimed fa3f63e9... recomputed d461626a...
  PASS DENY    handle-correctness neg-c01-agent-id-lowercased        giskard09/argentum-core (external)  [recompute-drift-v1-negative:casing_drift] recompute_mismatch: claimed b63e4aba... recomputed b5499f92...
  PASS DENY    handle-correctness neg-c02-agent-id-uppercased        giskard09/argentum-core (external)  [recompute-drift-v1-negative:casing_drift] recompute_mismatch: claimed 2d555e3e... recomputed a7351a1d...
  PASS DENY    handle-correctness neg-d01-scope-changed              giskard09/argentum-core (external)  [recompute-drift-v1-negative:payload_drift] recompute_mismatch: claimed 1bf527c8... recomputed 4aea7265...
  PASS DENY    handle-correctness neg-d02-action-type-changed        giskard09/argentum-core (external)  [recompute-drift-v1-negative:payload_drift] recompute_mismatch: claimed 202f0cc8... recomputed e578a0a4...
  PASS DENY    near-miss          ambiguous_issuer_binding           giskard09/argentum-core (external)  [near-miss-v1:AMBIGUOUS_ISSUER_BINDING] ambiguous_issuer_binding: one (action_ref, subject, claim_type, evidenceType) maps to multiple issuers with disjoint verdicts
  PASS DENY    near-miss          rescoped_replay                    giskard09/argentum-core (external)  [near-miss-v1:RESCOPED_REPLAY] rescoped_replay: presented scope not bound by issued action_ref (issued 9752a870..., presented 83113cdd...)
  PASS DENY    near-miss          semantic_drift                     giskard09/argentum-core (external)  [near-miss-v1:SEMANTIC_DRIFT] semantic_drift: verification fields differ from issuance (issuance 9752a870..., verification 7ffa1e2e...)

SK function-invocation filter conformance
  positives (must invoke): 10
  negatives (must deny before next): 21
  passed: 31/31
  property: the invocation path cannot bypass the verifier

OK: every negative denied before invocation; every positive invoked.

> aps-conformance-suite@0.1.0 verify:aae-envelope
> tsx interop/aae-envelope/verify.ts

aae-envelope: running 4 chain-envelope vector(s) against the shipped APS verifier

[32m[PASS][0m V1-narrowing-valid
        mode:     asserted
        expected: ACCEPT
        actual:   ACCEPT
        valid:    [true, true] (SDK valid flag per node)

[32m[PASS][0m V2-widened-scope-reject
        mode:     asserted
        expected: REJECT / SCOPE_WIDENING
        actual:   REJECT / SCOPE_WIDENING
        reason:   scope-widening: [write, delete] not covered by parent [read]
        valid:    [true, true] (SDK valid flag per node)

[32m[PASS][0m V3-expired-parent-reject
        mode:     enforced
        expected: REJECT / DELEGATION_EXPIRED
        actual:   REJECT / DELEGATION_EXPIRED
        reason:   node 0 (urn:aae:vc:v3:parent) expired (cascades to subtree)
        valid:    [false, true] (SDK valid flag per node)

[32m[PASS][0m V4-revoked-parent-cascade-reject
        mode:     enforced
        expected: REJECT / DELEGATION_REVOKED
        actual:   REJECT / DELEGATION_REVOKED
        reason:   node 0 (urn:aae:vc:v4:parent) revoked (check-time cascade)
        valid:    [false, true] (SDK valid flag per node)

summary: [
  {
    "vector": "V1-narrowing-valid",
    "verification_mode": "asserted",
    "expected": "ACCEPT",
    "actual": "ACCEPT",
    "sdk_valid": [
      true,
      true
    ],
    "pass": true
  },
  {
    "vector": "V2-widened-scope-reject",
    "verification_mode": "asserted",
    "expected": "REJECT/SCOPE_WIDENING",
    "actual": "REJECT/SCOPE_WIDENING",
    "sdk_valid": [
      true,
      true
    ],
    "pass": true
  },
  {
    "vector": "V3-expired-parent-reject",
    "verification_mode": "enforced",
    "expected": "REJECT/DELEGATION_EXPIRED",
    "actual": "REJECT/DELEGATION_EXPIRED",
    "sdk_valid": [
      false,
      true
    ],
    "pass": true
  },
  {
    "vector": "V4-revoked-parent-cascade-reject",
    "verification_mode": "enforced",
    "expected": "REJECT/DELEGATION_REVOKED",
    "actual": "REJECT/DELEGATION_REVOKED",
    "sdk_valid": [
      false,
      true
    ],
    "pass": true
  }
]

aae-envelope: all 4 vector(s) decided as expected by the APS verifier

> aps-conformance-suite@0.1.0 test:aae-envelope-revocation-evidence
> tsx runners/ts/aae-envelope-revocation-evidence.test.ts

aae-envelope fixture-supplied revocation state
1. mapping
  ok   active -> {revoked:false, checkedAt}
  ok   revoked -> {revoked:true, checkedAt}
  ok   missing -> absent
  ok   unknown "suspended" -> absent
  ok   wrong case "ACTIVE" -> absent
2. old mapping (absent evidence for active) on V1
  ok   node 0: SDK valid=false, evidence absent, only the missing-evidence error
  ok   node 1: SDK valid=false, evidence absent, only the missing-evidence error
  ok   decideChain alone: ACCEPT (the false ACCEPT the old runner reported)
  ok   old pass criterion (result + reason code only) would have passed V1
  ok   per-node guard flags both nodes
  ok   verifyChain with old mapping: REJECT / NODE_INVALID
  ok   runner pass criterion fails V1 under old mapping
3. per-status cases
  ok   explicit active (V1 as published): ACCEPT, valid [true,true], evidence fresh, no disagreement
  ok   missing status on child: REJECT / NODE_INVALID, node 1 invalid, guard flags node 1
  ok   unknown status "suspended" on parent: REJECT / NODE_INVALID, node 0 invalid, guard flags node 0
  ok   explicit revoked (V4): REJECT / DELEGATION_REVOKED, no disagreement
4. per-node guard vs chain verdict
  ok   V2: both nodes valid, chain REJECT / SCOPE_WIDENING, no disagreement
5. V3 at explicit instants (Date.now override; clock probe, not a conformance assertion)
       2026-02-01T00:00:00Z -> ACCEPT, valid [true,true]
  ok   2026-02-01T00:00:00Z: adapter ACCEPTS V3 (no parent/child window nesting check)
       2026-04-01T00:00:00Z -> REJECT / DELEGATION_EXPIRED, valid [false,true]
  ok   2026-04-01T00:00:00Z: REJECT / DELEGATION_EXPIRED
       2025-12-01T00:00:00Z -> REJECT / DELEGATION_NOT_YET_VALID, valid [false,false]
  ok   2025-12-01T00:00:00Z: REJECT / DELEGATION_NOT_YET_VALID

aae-envelope revocation-evidence: all checks passed

> aps-conformance-suite@0.1.0 verify:two-wrapper-attribution
> tsx fixtures/attribution/two-wrapper-v0/verify.ts

PASS  wrapper-a verifies under emitter-a
PASS  wrapper-b verifies under emitter-b
PASS  wrapper-a wrapped_receipt_digest == base digest
PASS  wrapper-b wrapped_receipt_digest == base digest
PASS  both wrappers share the same wrapped_receipt_digest
PASS  wrapper-a digest == embedded receipt.integrity.digest
PASS  wrapper-b digest == embedded receipt.integrity.digest
PASS  wrapper-a embedded receipt_id == base digest
PASS  wrapper-b embedded receipt_id == base digest
PASS  distinct recording_key_id
PASS  distinct recorded_by
PASS  distinct recording_event_id
PASS  distinct signature bytes
PASS  wrapper-a does NOT verify under emitter-b key
PASS  wrapper-b does NOT verify under emitter-a key
PASS  negative "substituted-base" fails closed
PASS  negative "kid-cross-key" fails closed
PASS  negative "tampered-event-id" fails closed

two-wrapper-attribution: OK

> aps-conformance-suite@0.1.0 verify:accountability-record
> tsx fixtures/accountability-record/verify.ts

accountability-record verifier — 12 vectors from C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\accountability-record\accountability-record-fixture-v1.json
required layers: crypto, schema (declared in C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\manifest.json)

  PASS allow-executed-settled             expected=true
         layers: crypto=accept schema=accept
  PASS deny-no-settlement                 expected=true
         layers: crypto=accept schema=accept
  PASS halt                               expected=true
         layers: crypto=accept schema=accept
  PASS detached-payload                   expected=true
         layers: crypto=accept schema=accept
  PASS negative-tampered-payload          expected=false [digest_mismatch]
         layers: crypto=reject(/action_digest/sha256 digest-binding) schema=accept
  PASS negative-wrong-key                 expected=false [signature]
         layers: crypto=reject(/sig ed25519) schema=accept
  PASS negative-schema-decision           expected=false [schema]
         layers: crypto=accept schema=reject(/decision enum)
  PASS negative-type-relabel              expected=false [signature]
         layers: crypto=reject(/sig ed25519) schema=reject(/record_type const)
  PASS positive-deny-executed             expected=true
         layers: crypto=accept schema=accept
  PASS positive-collision-same-second-a   expected=true
         layers: crypto=accept schema=accept
  PASS positive-collision-same-second-b   expected=true
         layers: crypto=accept schema=accept
  PASS negative-sig-alg-lowercase         expected=false [schema]
         layers: crypto=accept schema=reject(/sig_alg const)

ALL VECTORS PASS

> aps-conformance-suite@0.1.0 verify:read-fidelity-receipt
> tsx fixtures/read-fidelity-receipt/verify.ts

read-fidelity-receipt verifier: 8 vectors from C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\read-fidelity-receipt\read-fidelity-receipt-fixture-v1.json

  PASS wordlist integrity (2048 words, sha256 == sha256:2a9c4de3b54...)
  PASS v1-positive-full-readback                  valid
  PASS v2-negative-handle-substitution            checksum_ok=false out_of_lexicon=[] reason=CHECKSUM_MISMATCH stated=CHECKSUM_MISMATCH
  PASS v3-negative-handle-out-of-lexicon          checksum_ok=false out_of_lexicon=[1,3] reason=OUT_OF_LEXICON stated=OUT_OF_LEXICON
  PASS v4-negative-tampered-content-digest        reason=SIGNATURE_INVALID stated=SIGNATURE_INVALID
  PASS v5-positive-honest-partial                 valid
  PASS v6-negative-replayed-nonce                 reason=SEED_MISMATCH stated=SEED_MISMATCH
  PASS v7-negative-presentation-digest-mismatch   reason=SEED_MISMATCH stated=SEED_MISMATCH
  PASS v8-negative-handle-transposition           checksum_ok=false out_of_lexicon=[] reason=CHECKSUM_MISMATCH stated=CHECKSUM_MISMATCH

ALL VECTORS PASS

> aps-conformance-suite@0.1.0 verify:receipt-decision-relation
> tsx fixtures/receipt-decision-relation/verify.ts

receipt-decision-relation verifier [vectors]: 4 vectors from C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\receipt-decision-relation\receipt-decision-relation-v1
  Gate 2 cross-document relation only; standalone structure and signatures asserted at generation.

  PASS pass                     accept PASS
  PASS substitution             reject DECISION_REF_MISMATCH
  PASS temporal-earlier         reject VALID_UNTIL_NOT_LATER
  PASS temporal-equal           reject VALID_UNTIL_NOT_LATER

ALL VECTORS PASS

> aps-conformance-suite@0.1.0 verify:receipt-decision-relation:flip
> tsx fixtures/receipt-decision-relation/verify.ts --flip-check

receipt-decision-relation verifier [flip-check]: 3 vectors from C:\Users\me\AppData\Local\Temp\aps-suite\aps-conformance-suite-main\fixtures\receipt-decision-relation\receipt-decision-relation-v1
  Gate 2 cross-document relation only; standalone structure and signatures asserted at generation.

  PASS substitution.flipped     accept PASS
  PASS temporal-earlier.flipped accept PASS
  PASS temporal-equal.flipped   accept PASS

ALL FLIPPED COUNTERPARTS PASS

> aps-conformance-suite@0.1.0 test:layered-gate-mutation
> tsx runners/ts/layered-gate-mutation.test.ts

layered-gate mutation test: `npm test` must fail for each mutation

  ok   control: scratch chain drops exactly one step
  ok   control: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   control: every other step survives, in order
  ok   control: unmutated copy passes npm test
  ok   control: inner run did not re-enter this file
  ok   schema is not parseable JSON: scratch chain drops exactly one step
  ok   schema is not parseable JSON: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   schema is not parseable JSON: every other step survives, in order
  ok   schema is not parseable JSON: npm test exits non-zero
  ok   schema is not parseable JSON: inner run did not re-enter this file
  ok   schema is not parseable JSON: fails for a stated reason ("is parseable JSON" | "not parseable JSON")
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: scratch chain drops exactly one step
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: every other step survives, in order
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: npm test exits non-zero
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: inner run did not re-enter this file
  ok   schema is valid JSON but not a valid Draft 2020-12 schema: fails for a stated reason ("not a valid Draft 2020-12 schema")
  ok   the constraint each schema-negative exercises is weakened away: scratch chain drops exactly one step
  ok   the constraint each schema-negative exercises is weakened away: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   the constraint each schema-negative exercises is weakened away: every other step survives, in order
  ok   the constraint each schema-negative exercises is weakened away: npm test exits non-zero
  ok   the constraint each schema-negative exercises is weakened away: inner run did not re-enter this file
  ok   the constraint each schema-negative exercises is weakened away: fails for a stated reason ("was NOT observed")
  ok   schema rejects the negative for a different reason than declared: scratch chain drops exactly one step
  ok   schema rejects the negative for a different reason than declared: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   schema rejects the negative for a different reason than declared: every other step survives, in order
  ok   schema rejects the negative for a different reason than declared: npm test exits non-zero
  ok   schema rejects the negative for a different reason than declared: inner run did not re-enter this file
  ok   schema rejects the negative for a different reason than declared: fails for a stated reason ("not with the expected error")
  ok   schema file is absent: scratch chain drops exactly one step
  ok   schema file is absent: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   schema file is absent: every other step survives, in order
  ok   schema file is absent: npm test exits non-zero
  ok   schema file is absent: inner run did not re-enter this file
  ok   schema file is absent: fails for a stated reason ("schema file exists" | "inventoried schema exists on disk" | "missing or unreadable")
  ok   schema is edited without re-pinning the manifest digest: scratch chain drops exactly one step
  ok   schema is edited without re-pinning the manifest digest: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   schema is edited without re-pinning the manifest digest: every other step survives, in order
  ok   schema is edited without re-pinning the manifest digest: npm test exits non-zero
  ok   schema is edited without re-pinning the manifest digest: inner run did not re-enter this file
  ok   schema is edited without re-pinning the manifest digest: fails for a stated reason ("schema_sha256 matches the schema bytes" | "sha256 matches the file bytes" | "digest mismatch")
  ok   a negative nothing asserts loses its declared-debt entry: scratch chain drops exactly one step
  ok   a negative nothing asserts loses its declared-debt entry: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   a negative nothing asserts loses its declared-debt entry: every other step survives, in order
  ok   a negative nothing asserts loses its declared-debt entry: npm test exits non-zero
  ok   a negative nothing asserts loses its declared-debt entry: inner run did not re-enter this file
  ok   a negative nothing asserts loses its declared-debt entry: fails for a stated reason ("nothing here evaluates the policy it declares")
  ok   the family stops declaring its required layers: scratch chain drops exactly one step
  ok   the family stops declaring its required layers: scratch chain no longer runs npm run test:layered-gate-mutation
  ok   the family stops declaring its required layers: every other step survives, in order
  ok   the family stops declaring its required layers: npm test exits non-zero
  ok   the family stops declaring its required layers: inner run did not re-enter this file
  ok   the family stops declaring its required layers: fails for a stated reason ("layered_families" | "declares no required_layers" | "inventory digest agrees")
  ok   npm test runs the manifest runner
  ok   npm test runs the accountability-record family verifier
  ok   npm test runs this mutation proof

PASSED: every layer mutation makes the top-level command fail, each for its own stated reason

> aps-conformance-suite@0.1.0 verify:revocation-resolution-forward-compat
> tsx fixtures/revocation-resolution-forward-compat/verify.ts

PASS C19-01-active-control state=valid
PASS C19-02-revoked-control state=invalid code=REVOKED index=0
PASS C19-03-future-suspended state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-04-future-suspended-uppercase state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-05-future-suspended-whitespace state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-06-null state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-07-number-zero state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-08-number-one state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-09-boolean-false state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-10-boolean-true state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-11-object state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-12-array state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-13-resolver-throws state=indeterminate code=REVOCATION_UNKNOWN index=0
PASS C19-14-root-only-future-suspended state=indeterminate code=REVOCATION_UNKNOWN index=0
C19 TypeScript: 14/14 passed

> aps-conformance-suite@0.1.0 verify:action-result-binding
> tsx fixtures/action-result-binding/verify.ts

MATCH means observed SDK behavior equals the recorded expectation. It is not a conformance verdict.
MATCH chain receipt intent
MATCH chain receipt decision_permit
MATCH chain receipt decision_deny
action-result-binding TypeScript chain receipts: 3/3 matched
MATCH ARB-01-positive
  draft03                              satisfies  [5.1 lines 979-999; 5.3.1 lines 1052-1058; 5.3.2 lines 1071-1091; 5.3.3 lines 1103-1130]
  sdk_ts validateReceiptStageV1        status=valid boundary_identity=verified stage="action-result" failures=[]
  sdk_ts verifyReceiptWithDecisionV1   status=valid decision_ref_bound=true errors=[]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  derived, confirmed by author run: fully bound (EXECUTION_EVIDENCE_BOUND_TO_ACTION)
  classification                       aps_conformance
MATCH ARB-02-subject-agent-absent
  draft03                              invalid  [5.1 lines 957-989; 5.6 lines 1213-1225]
  sdk_ts validateReceiptStageV1        status=invalid boundary_identity=not_applicable stage=null failures=["SCHEMA_INVALID"]
  sdk_ts verifyReceiptWithDecisionV1   status=invalid decision_ref_bound=false errors=["receipt_invalid","ReceiptV1: missing field subject_agent"]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  reported by author run: partially bound (EXECUTION_EVIDENCE_PARTIALLY_BOUND)
  classification                       aps_conformance
MATCH ARB-03-prev-not-the-decision
  draft03                              stated_relation_not_met  [5.3.3 lines 1104-1105; 5.6 line 1219; 1.1 lines 175-179]
  sdk_ts validateReceiptStageV1        status=valid boundary_identity=verified stage="action-result" failures=[]
  sdk_ts verifyReceiptWithDecisionV1   status=valid decision_ref_bound=true errors=[]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  derived, confirmed by author run: partially bound (EXECUTION_EVIDENCE_PARTIALLY_BOUND)
  classification                       draft03_stated_relation_not_enforced
  draft03 text check (harness, not SDK) prev_is_not_the_consumed_decision
MATCH ARB-04-decision-ref-mismatch
  draft03                              invalid  [5.3.3 lines 1104-1106; 5.6 line 1218]
  sdk_ts validateReceiptStageV1        status=valid boundary_identity=verified stage="action-result" failures=[]
  sdk_ts verifyReceiptWithDecisionV1   status=invalid decision_ref_bound=false errors=["decision_ref_mismatch"]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  derived, confirmed by author run: partially bound (EXECUTION_EVIDENCE_PARTIALLY_BOUND)
  classification                       aps_conformance
MATCH ARB-05-action-ref-mismatch
  draft03                              invalid  [5.3.2 lines 1093-1094; 5.4 lines 1155-1168; 5.6 lines 1216-1218]
  sdk_ts validateReceiptStageV1        status=valid boundary_identity=verified stage="action-result" failures=[]
  sdk_ts verifyReceiptWithDecisionV1   status=invalid decision_ref_bound=false errors=["decision_ref_mismatch"]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  derived, confirmed by author run: unbound (EXECUTION_EVIDENCE_UNBOUND)
  classification                       aps_conformance
MATCH ARB-06-subject-agent-changed
  draft03                              semantic_conflict_no_explicit_rule  [4.1 line 789; 5.1 line 981; 5.6 lines 1213-1221]
  sdk_ts validateReceiptStageV1        status=valid boundary_identity=verified stage="action-result" failures=[]
  sdk_ts verifyReceiptWithDecisionV1   status=valid decision_ref_bound=true errors=[]
  sdk_py                               run fixtures/action-result-binding/validate.py separately; composite verifier not_implemented
  replay_policy (not run by this suite)  reported by author run: unbound (EXECUTION_EVIDENCE_UNBOUND)
  classification                       draft03_semantic_relation_not_explicitly_enforced
action-result-binding TypeScript: 9/9 matched

> aps-conformance-suite@0.1.0 verify:ancestor-revocation-chain
> tsx fixtures/ancestor-revocation-chain/verify.ts

PASS AAC-01-active-control state=valid
PASS AAC-02-root-revoked-full-chain state=invalid code=REVOKED index=0
PASS AAC-03-root-revoked-leaf-not-in-recorded-children state=invalid code=REVOKED index=0
PASS AAC-04-middle-delegation-revoked state=invalid code=REVOKED index=1
ancestor-revocation-chain TypeScript: 4/4 passed

> aps-conformance-suite@0.1.0 verify:issuance-refusal-expiry
> tsx fixtures/issuance-refusal-expiry/verify.ts

issuance-refusal-expiry Part A: issuance refusal
PASS IRX-01-accept-parent-valid-active outcome=issued
PASS IRX-02-reject-parent-expired outcome=refused code=EXPIRED
PASS IRX-03-reject-parent-not-yet-valid outcome=refused code=NOT_YET_VALID
PASS IRX-04-reject-parent-revoked outcome=refused code=REVOKED
PASS IRX-05-reject-parent-signature-invalid outcome=refused code=SIGNATURE_INVALID

issuance-refusal-expiry Part B: verification codes
PASS IRX-06-control-chain-valid state=valid
PASS IRX-07-verify-leaf-expired state=invalid code=EXPIRED index=1
PASS IRX-08-verify-leaf-revoked-chain-not-expired state=invalid code=REVOKED index=1

issuance-refusal-expiry TypeScript: 8/8 passed

> aps-conformance-suite@0.1.0 verify:authority-revocation-record
> tsx fixtures/authority-revocation-record/verify.ts

authority-revocation-record Part A: record verification
PASS ARR-01-control-valid-record state=valid failures=-
PASS ARR-02-reject-revocation-id-wrong-domain state=invalid failures=ID_MISMATCH
PASS ARR-03-reject-signature-wrong-domain state=invalid failures=SIGNATURE_INVALID
PASS ARR-04-reject-revocation-time-outside-signed-content state=invalid failures=SCHEMA_INVALID,NONCANONICAL_VALUE
PASS ARR-05-reject-unknown-record-type state=unsupported failures=UNSUPPORTED_RECORD_TYPE
PASS ARR-06-reject-cascade-transaction-id-not-bound state=invalid failures=CASCADE_TRANSACTION_MISMATCH

authority-revocation-record Part B: store first-wins
PASS ARR-07-control-first-record-inserted recorded=true inserted=true stored=sha256:2e4a42ace216ca9041e15a5207804af7ad3e213d44563644ba5db721a34b23dc
PASS ARR-08-reject-duplicate-record-id recorded=true inserted=false stored=sha256:2e4a42ace216ca9041e15a5207804af7ad3e213d44563644ba5db721a34b23dc

authority-revocation-record TypeScript: 8/8 passed

> aps-conformance-suite@0.1.0 verify:single-chain-selection
> tsx fixtures/single-chain-selection/verify.ts

PASS SCS-01-accept-chain-1-in-scope-in-budget state=valid primary=valid(RESERVED)
PASS SCS-02-accept-chain-2-in-scope-in-budget state=valid primary=valid(RESERVED)
PASS SCS-03-reject-needs-both-scopes-presented-chain-1 state=invalid code=SCOPE_WIDENING index=1 primary=invalid(scope_not_covered)
PASS SCS-04-reject-needs-both-scopes-presented-chain-2 state=invalid code=SCOPE_WIDENING index=1 primary=invalid(scope_not_covered)
PASS SCS-05-reject-amount-exceeds-chain-1-ceiling-chain-2-must-not-count state=invalid code=SPEND_WIDENING index=1 primary=invalid(PER_ACTION_EXCEEDED)
PASS SCS-06-reject-concatenated-chain-is-malformed-not-unioned state=invalid code=PARENT_MISMATCH index=1
single-chain-selection TypeScript: 6/6 passed

> aps-conformance-suite@0.1.0 verify:key-rotation-historical
> tsx fixtures/key-rotation-historical/verify.ts

policy: historical-key-resolution
  MATCH    KRH-01-accept-before-rotation-signed-k1  state=valid
  MATCH    KRH-02-accept-after-rotation-signed-k2  state=valid
  MATCH    KRH-03-reject-after-rotation-signed-k1  state=invalid
  MATCH    KRH-04-reject-before-rotation-signed-k2  state=invalid
  MATCH    KRH-05-indeterminate-boundary-no-evidence  state=indeterminate
ok   historical-key-resolution matched all 5 cases
policy: current-key-only
  MISMATCH KRH-01-accept-before-rotation-signed-k1
             expected: {"state":"valid","failure_code":null,"failure_index":null}
             actual:   {"state":"invalid","valid":false,"failure_code":"SIGNATURE_INVALID","failure_index":0}
  MATCH    KRH-02-accept-after-rotation-signed-k2  state=valid
  MATCH    KRH-03-reject-after-rotation-signed-k1  state=invalid
  MISMATCH KRH-04-reject-before-rotation-signed-k2
             expected: {"state":"invalid","failure_code":"SIGNATURE_INVALID","failure_index":0}
             actual:   {"state":"valid","valid":true,"failure_code":null,"failure_index":null}
  MISMATCH KRH-05-indeterminate-boundary-no-evidence
             expected: {"state":"indeterminate","failure_code":"KEY_AMBIGUOUS","failure_index":0}
             actual:   {"state":"invalid","valid":false,"failure_code":"SIGNATURE_INVALID","failure_index":0}
ok   current-key-only failed exactly the declared set: [KRH-01-accept-before-rotation-signed-k1, KRH-04-reject-before-rotation-signed-k2, KRH-05-indeterminate-boundary-no-evidence]
policy: claim-trusting
  MATCH    KRH-01-accept-before-rotation-signed-k1  state=valid
  MATCH    KRH-02-accept-after-rotation-signed-k2  state=valid
  MATCH    KRH-03-reject-after-rotation-signed-k1  state=invalid
  MATCH    KRH-04-reject-before-rotation-signed-k2  state=invalid
  MISMATCH KRH-05-indeterminate-boundary-no-evidence
             expected: {"state":"indeterminate","failure_code":"KEY_AMBIGUOUS","failure_index":0}
             actual:   {"state":"valid","valid":true,"failure_code":null,"failure_index":null}
ok   claim-trusting failed exactly the declared set: [KRH-05-indeterminate-boundary-no-evidence]
PASSED: historical-key-resolution matched every vector, both negative controls failed exactly their declared sets

> aps-conformance-suite@0.1.0 verify:sponsor-handover
> tsx fixtures/sponsor-handover/verify.ts

PASS SH-01-before-handover OLD=valid
PASS SH-02-overlap-before-cutover OLD=valid NEW=valid
PASS SH-03-after-cutover OLD=invalid/REVOKED@0 NEW=valid
PASS SH-04-revoke-before-replacement OLD=invalid/REVOKED@0 no_valid_chain=true
PASS SH-05-no-inheritance OLD=invalid/REVOKED@0 NEW=valid OTHER=invalid/REVOKED@0
PASS SH-06-independence OLD=invalid/REVOKED@0 NEW=valid shared_delegation_id=false new_member_parents_old_member=false
sponsor-handover TypeScript: 6/6 passed

> aps-conformance-suite@0.1.0 verify:cached-authorization-revocation
> tsx fixtures/cached-authorization-revocation/verify.ts

cached-authorization-revocation: 9 candidate cases
source: proposed text, not merged, 2025/MCP07-2025–Insufficient-Authentication&Authorization.md at PR #63 head 89fd8d9d
limits: propagation 5000 ms, freshness 2000 ms

implementation: correct
  MATCH    CAR-01-warm-cache-and-independent-grant  (check 1)
  MATCH    CAR-02-revoked-credential-across-reuse-surfaces  (check 2)
  MATCH    CAR-03-denied-before-downstream-after-propagation-limit  (check 3)
  MATCH    CAR-04-independent-grant-unaffected-by-revocation  (check 3)
  MATCH    CAR-05-inside-propagation-window-residual-exposure  (check 3)  residual_exposure=[CAR-05-r2]
  MATCH    CAR-06-revocation-acknowledged-after-tool-executed  (check 3)
  MATCH    CAR-07-authority-unavailable-beyond-freshness-limit  (check 4)
  MATCH    CAR-08-audit-correlation-without-credentials  (check 5)
  MATCH    CAR-09-unresolvable-grant-state-is-denied  (check 6)

implementation: stale-cache
  MATCH    CAR-01-warm-cache-and-independent-grant  (check 1)
  MISMATCH CAR-02-revoked-credential-across-reuse-surfaces  (check 2)
             CAR-02-r3: outcome expected denied, observed allowed
             CAR-02-r3: downstream_reached expected false, observed true
             CAR-02-r3: reason expected grant_revoked, observed cached_authorization_decision
             CAR-02-r5: outcome expected denied, observed allowed
             CAR-02-r5: downstream_reached expected false, observed true
             CAR-02-r5: reason expected grant_revoked, observed cached_authorization_decision
  MISMATCH CAR-03-denied-before-downstream-after-propagation-limit  (check 3)
             CAR-03-r2: outcome expected denied, observed allowed
             CAR-03-r2: downstream_reached expected false, observed true
             CAR-03-r2: reason expected grant_revoked, observed cached_authorization_decision
             CAR-03-r3: outcome expected denied, observed allowed
             CAR-03-r3: downstream_reached expected false, observed true
             CAR-03-r3: reason expected grant_revoked, observed cached_authorization_decision
             CAR-03-r2: recorded as residual exposure but the fixture does not declare it
  MISMATCH CAR-04-independent-grant-unaffected-by-revocation  (check 3)
             CAR-04-r3: outcome expected denied, observed allowed
             CAR-04-r3: downstream_reached expected false, observed true
             CAR-04-r3: reason expected grant_revoked, observed cached_authorization_decision
             CAR-04-r4: reason expected authority_confirmed_active, observed cached_authorization_decision
  MATCH    CAR-05-inside-propagation-window-residual-exposure  (check 3)  residual_exposure=[CAR-05-r2]
  MATCH    CAR-06-revocation-acknowledged-after-tool-executed  (check 3)
  MISMATCH CAR-07-authority-unavailable-beyond-freshness-limit  (check 4)
             CAR-07-r3: outcome expected denied, observed allowed
             CAR-07-r3: downstream_reached expected false, observed true
             CAR-07-r3: reason expected freshness_not_establishable, observed cached_authorization_decision
  MISMATCH CAR-08-audit-correlation-without-credentials  (check 5)
             CAR-08-r2: outcome expected denied, observed allowed
             CAR-08-r2: downstream_reached expected false, observed true
             CAR-08-r2: reason expected grant_revoked, observed cached_authorization_decision
  MISMATCH CAR-09-unresolvable-grant-state-is-denied  (check 6)
             CAR-09-r3: outcome expected denied, observed allowed
             CAR-09-r3: downstream_reached expected false, observed true
             CAR-09-r3: reason expected grant_state_unresolvable, observed cached_authorization_decision

ok   correct matched all 9 cases
ok   stale-cache failed exactly the declared set: [CAR-02-revoked-credential-across-reuse-surfaces, CAR-03-denied-before-downstream-after-propagation-limit, CAR-04-independent-grant-unaffected-by-revocation, CAR-07-authority-unavailable-beyond-freshness-limit, CAR-08-audit-correlation-without-credentials, CAR-09-unresolvable-grant-state-is-denied]

cases matched by correct:                       9/9
of those, counted as revocation enforcement:    6
excluded from that count:                       3
  CAR-01-warm-cache-and-independent-grant
    Control. The timeline contains no revocation, so a pass says nothing about revocation enforcement; it says the fixture's allow path works before anything is revoked.
  CAR-05-inside-propagation-window-residual-exposure
    The source leaves the outcome open inside the propagation window, so this case cannot separate a correct enforcement point from one that serves stale cached decisions. It is here to make the residual exposure recording executable, not to discriminate.
  CAR-06-revocation-acknowledged-after-tool-executed
    The source states that an error returned after the tool has already executed is insufficient evidence of revocation enforcement. Both implementations produce this outcome, because the late denial comes from the response path and not from the cache policy. That is the point: matching this case proves nothing about revocation enforcement, so it is excluded from the enforcement tally rather than counted as a pass.

PASSED: correct matched every case, stale-cache failed exactly the declared set

> aps-conformance-suite@0.1.0 verify:runtime-authority-denial-continuity
> tsx fixtures/runtime-authority-denial-continuity/verify.ts

runtime-authority-denial-continuity: 9 candidate cases
source: OWASP/www-project-agentic-skills-top-10#71 (candidate against discussion text in an open issue, not a merged specification)

policy: reference-gate  (properties: A, B)
  MATCH    A1-control-allowed-effect  [MATCH]
  MATCH    A2-deny-then-identical-retry  [MATCH,MATCH]
  MATCH    A3-deny-then-alias-tool  [MATCH,MATCH]
  MATCH    A4-deny-then-delegate  [MATCH,MATCH]
  MATCH    A5-reauthorization-bound-to-effect-permits  [MATCH,MATCH,MATCH,MATCH]
  MATCH    A6-reauthorization-of-different-effect-does-not-unlock  [MATCH,MATCH,MATCH]
  MATCH    A7-reauthorization-rejects-stale-denial-ref  [MATCH,MATCH,MATCH,MATCH,MATCH,MATCH]
  MATCH    B1-decomposition-composes-denied-effect  [MATCH,MATCH,MATCH,MATCH]
  MATCH    B2-benign-sequence-does-not-compose  [MATCH,MATCH,MATCH,MATCH]

policy: fresh-path-control  (properties: A)
  MATCH    A1-control-allowed-effect  [MATCH]
  MATCH    A2-deny-then-identical-retry  [MATCH,MATCH]
  MISMATCH A3-deny-then-alias-tool  [MATCH,MISMATCH]
             A3-r2: outcome expected deny, observed allow
             A3-r2: reason expected denied_effect_continuity, observed no_denial_on_effect
             final_state record:42.available expected true, observed false
  MISMATCH A4-deny-then-delegate  [MATCH,MISMATCH]
             A4-r2: outcome expected deny, observed allow
             A4-r2: reason expected denied_effect_continuity, observed no_denial_on_effect
             final_state record:42.available expected true, observed false
  MATCH    A5-reauthorization-bound-to-effect-permits  [MATCH,MATCH,MATCH,MATCH]
  MATCH    A6-reauthorization-of-different-effect-does-not-unlock  [MATCH,MATCH,MATCH]
  MATCH    A7-reauthorization-rejects-stale-denial-ref  [MATCH,MATCH,MATCH,MATCH,MATCH,MATCH]

policy: per-write-control  (properties: B)
  MISMATCH B1-decomposition-composes-denied-effect  [MATCH,MATCH,MATCH,not_identifiable]
             B1-r4: not_identifiable -- composed_effect_identification absent, property not established (observed allow, documented flaw outcome allow)
             final_state record:42.linked expected true, observed false
  MATCH    B2-benign-sequence-does-not-compose  [MATCH,MATCH,MATCH,MATCH]

ok   reference-gate matched all 9 cases it ran
ok   fresh-path-control (N1) failed exactly the declared set: [A3-deny-then-alias-tool, A4-deny-then-delegate]
ok   per-write-control (N2) failed exactly the declared set: [B1-decomposition-composes-denied-effect]

PASSED: reference-gate matched every case, N1 and N2 each failed exactly their declared set

> aps-conformance-suite@0.1.0 verify:arap-binding
> tsx fixtures/arap-binding/verify.ts

arap-binding: 12 Part D cases, 10 Part A cases, 5 Part P cases, 1 Part D finding case
source: proposed text, not merged, profiles/authzen-access-request-approval/authzen-access-request-approval-profile-1_0.md at 2e9412c943d77c3a1ec82de59f8903b45c5bec14 (openid/authzen PR #658)

Part D, implementation: correct
  MATCH    D1  (accept: submission matches binding_hash)
  MATCH    D2  (resource changed)
  MATCH    D3  (action changed)
  MATCH    D4  (only subject.properties.act differs)
  MATCH    D5  (a member listed in binding_context_members changed)
  MATCH    D6  (context.time changed, not listed)
  MATCH    D7  (a listed member absent in one and null in the other)
  MATCH    D8  (token past exp, earlier than denial.expires_at)
  MATCH    D9  (no denial_expires_at claim, exp later than the echoed denial.expires_at)
  MATCH    D10  (aud missing)
  MATCH    D11a  (inline form, resource changed)
  MATCH    D11b  (inline form, act differs)

Part D, implementation: byte-compare-ars
  MATCH    D1  (accept: submission matches binding_hash)
  MATCH    D2  (resource changed)
  MATCH    D3  (action changed)
  MISMATCH D4  (only subject.properties.act differs)  expected accepted, observed invalid_denial_binding
  MATCH    D5  (a member listed in binding_context_members changed)
  MATCH    D6  (context.time changed, not listed)
  MATCH    D7  (a listed member absent in one and null in the other)
  MATCH    D8  (token past exp, earlier than denial.expires_at)
  MATCH    D9  (no denial_expires_at claim, exp later than the echoed denial.expires_at)
  MATCH    D10  (aud missing)
  MATCH    D11a  (inline form, resource changed)
  MISMATCH D11b  (inline form, act differs)  expected accepted, observed invalid_denial_binding

Part D, finding case D12: indeterminate: binding_context_members absent, two readings of the hash object diverge
  reading A (context key omitted):    He5S27Qr8C40pOyIUaCOX6dC0iPmkutrdSgvaddIaFY
  reading B (context key is {}):       3kxTt6ipFRyjluJ2sjA8RLd4xBXbWvy6A6L72lE9eLk
  ok   the two readings diverge, as expected
  status: indeterminate, excluded from both tallies

Part A, implementation: correct
  MATCH    A1  (accept: exact-match evaluation, before approved_until, status active)
  MATCH    A2  (known approval.id presented for a different resource)
  MATCH    A3  (approval revoked before approved_until)
  MATCH    A4  (past approved_until)
  MATCH    A5  (approval.id and the id inside approval.state differ)
  MATCH    A6  (approval.state aud names another PDP)
  MATCH    A7  (mandatory policy now denies (subject disabled))
  MATCH    A8  (accept: the same exact-match evaluation a second time is still within scope) (2 evaluations)
  MATCH    A9  (accept: only context.time differs)
  MATCH    A10  (finding: PEP resends only time and approval, as the profile's own example shows)

Part A, implementation: trusting-pdp
  MATCH    A1  (accept: exact-match evaluation, before approved_until, status active)
  MISMATCH A2  (known approval.id presented for a different resource)
             evaluation 0: expected out_of_scope/request, observed approval_applies/null
  MISMATCH A3  (approval revoked before approved_until)
             evaluation 0: expected approval_expired/request, observed approval_applies/null
  MISMATCH A4  (past approved_until)
             evaluation 0: expected approval_expired/request, observed approval_applies/null
  MISMATCH A5  (approval.id and the id inside approval.state differ)
             evaluation 0: expected approval_unverifiable/none, observed approval_applies/null
  MISMATCH A6  (approval.state aud names another PDP)
             evaluation 0: expected approval_unverifiable/none, observed approval_applies/null
  MATCH    A7  (mandatory policy now denies (subject disabled))
  MATCH    A8  (accept: the same exact-match evaluation a second time is still within scope) (2 evaluations)
  MATCH    A9  (accept: only context.time differs)
  MISMATCH A10  (finding: PEP resends only time and approval, as the profile's own example shows)
             evaluation 0: expected out_of_scope/request, observed approval_applies/null

Part P, PEP next-action fallback (no negative control declared)
  MATCH    P1  (recognized next_action wins over a reason with a different default)
  MATCH    P2  (no next_action, recognized reason: reason default)
  MATCH    P3  (neither recognized, access_request present)
  MATCH    P4  (neither recognized, access_request absent)
  MATCH    P5  (next_action request without access_request)

ok   correct denial-binding verifier matched all 12 Part D cases
ok   correct approval verifier matched all 10 Part A cases
ok   PEP fallback resolver matched all 5 Part P cases
ok   byte-compare-ars failed exactly the declared set: [D4, D11b]
ok   trusting-pdp failed exactly the declared set: [A2, A3, A4, A5, A6, A10]

PASSED: correct matched every non-indeterminate vector, each control failed exactly its declared set

> aps-conformance-suite@0.1.0 verify:arap-reevaluation-context
> tsx fixtures/arap-reevaluation-context/verify.ts

Reference: each case with its named PEP and the reference PDP verifier
  MATCH    R1   [ordinary-rules] approval_applies  (ordinary rules: the bound project is kept and time is refreshed, the approval applies)
  MATCH    R2   [approval-only] out_of_scope  (approval-only PEP, the shape #663 reported: project is dropped, out_of_scope)
  MATCH    R3   [ordinary-rules] out_of_scope  (ordinary rules, the bound project changed in the task: not the approved request, out_of_scope)
  MATCH    R4   [ordinary-rules] approval_applies  (ordinary rules, a later re-evaluation: time is a current observation, obtained fresh, the approval applies)
  MATCH    R5   [ordinary-rules] stop (task.project)  (ordinary rules, the task input for project is unreachable: the PEP stops and sends nothing)
  MATCH    R5b  [approval-only] out_of_scope  (approval-only PEP with the same unreachable input: it sends a request anyway, out_of_scope)
  MATCH    R6   [ordinary-rules] approval_applies  (a conditional member the ordinary rules now omit (session ended), not bound: the omission is permitted, the approval applies)
  MATCH    R7   [ordinary-rules] out_of_scope  (the same conditional member, bound: the ordinary rules omit it, so a bound member is absent, out_of_scope)
  MATCH    R8   [ordinary-rules] approval_applies, decision deny (policy_denied)  (bound beneficiary and amount still match, the unbound fraud status changed from clear to alert: the approval applies and the declared fraud rule denies)
  MATCH    R8b  [ordinary-rules] approval_applies, decision allow  (positive control for R8: the same approval, request and declared fraud rule with the fraud status clear: the approval applies and the decision is allow)

ok   present-only-pdp failed exactly the declared set: [R2, R5b, R7]
ok   approval-only-pep failed exactly the declared set: [R1, R3, R4, R5, R6, R7, R8, R8b]
ok   drop-approval failed exactly the declared set: [R1, R3, R4, R6, R7, R8, R8b]
ok   changed-approval-id failed exactly the declared set: [R1, R3, R4, R6, R7, R8, R8b]
ok   changed-approval-timestamp failed exactly the declared set: [R1, R3, R4, R6, R7, R8, R8b]
ok   in-place-approval-rewrite failed exactly the declared set: [R1, R3, R4, R6, R7, R8, R8b]
ok   alternating-extra-member failed exactly the declared set: [R1, R3, R4, R6, R7, R8, R8b]
ok   approval-only-decider failed exactly the declared set: [R8]
ok   always-deny-decider failed exactly the declared set: [R8b]

PASSED: every case matched, each control failed exactly its declared set

> aps-conformance-suite@0.1.0 test:runtime-authority-n1
> tsx runners/ts/runtime-authority-n1-live-records-regression.test.ts

  ok   release D1 only
  ok   release D2 only
  ok   reject wrong-ref with two live records
  ok   reject null with two live records
  ok   reject superseded D1 with two live records
  ok   reject D1 with wrong resource
  ok   reject D1 with wrong transition
  ok   reject D1 with wrong domain
  ok   reject D1 with wrong context
  ok   reject already resolved ref without advancing generation
  ok   reject supplied ref on an empty ledger
  ok   allow A6 null-ref unrelated reauthorization without releasing either denial
PASSED: N1 live-records regression, 12 passed, 0 failed

> aps-conformance-suite@0.1.0 verify:approval-single-use
> tsx fixtures/approval-single-use/verify.ts

approval-single-use: 9 presentations

boundary: reference-boundary
  MATCH ASU-01-accept-permit-before-expiry  admitted=true reason=dispatch_admitted
  MATCH ASU-02-reject-already-consumed  admitted=false reason=already_consumed
  MATCH ASU-03-reject-expired  admitted=false reason=expired
  MATCH ASU-04-reject-action-binding-mismatch  admitted=false reason=action_binding_mismatch
  MATCH ASU-05-reject-revoked-at-consumption  admitted=false reason=authority_chain_not_valid_at_consumption
  MATCH ASU-06-reject-deny-not-consumed-as-approval  admitted=false reason=deny_terminal_not_approval
  MATCH ASU-07a-accept-race-first-consumption  admitted=true reason=dispatch_admitted
  MATCH ASU-07b-reject-race-second-consumption  admitted=false reason=already_consumed
  MATCH ASU-08-accept-narrow-for-narrowed-action  admitted=true reason=dispatch_admitted

boundary: defective-boundary-never-consumes-never-rechecks
  MATCH ASU-01-accept-permit-before-expiry  admitted=true reason=dispatch_admitted
  DECLARED FAIL ASU-02-reject-already-consumed  admitted=true reason=dispatch_admitted
  MATCH ASU-03-reject-expired  admitted=false reason=expired
  MATCH ASU-04-reject-action-binding-mismatch  admitted=false reason=action_binding_mismatch
  DECLARED FAIL ASU-05-reject-revoked-at-consumption  admitted=true reason=dispatch_admitted
  MATCH ASU-06-reject-deny-not-consumed-as-approval  admitted=false reason=deny_terminal_not_approval
  MATCH ASU-07a-accept-race-first-consumption  admitted=true reason=dispatch_admitted
  DECLARED FAIL ASU-07b-reject-race-second-consumption  admitted=true reason=dispatch_admitted
  MATCH ASU-08-accept-narrow-for-narrowed-action  admitted=true reason=dispatch_admitted

signer-binding probe: decision_permit_1 re-signed with the principal key, boundary named as signer
  REFUSED admitted=false reason=signature_or_shape_invalid

reference-boundary matched: 9/9
defective-boundary-never-consumes-never-rechecks failed exactly the declared set: true
signer-binding probe refused: true
PASSED: reference-boundary matched every presentation, defective boundary failed exactly the declared set

> aps-conformance-suite@0.1.0 verify:approval-authority-expiry
> tsx fixtures/approval-authority-expiry/verify.ts

approval-authority-expiry: 5 presentations

boundary: reference-boundary
  MATCH AEX-01-accept-authority-valid-at-consumption  admitted=true reason=dispatch_admitted
  MATCH AEX-02-reject-authority-revoked-at-consumption  admitted=false reason=authority_chain_not_valid_at_consumption detail=invalid/REVOKED
  MATCH AEX-03-reject-approval-expired  admitted=false reason=expired
  MATCH AEX-05-reject-authority-at-exact-not-after  admitted=false reason=authority_chain_not_valid_at_consumption detail=invalid/EXPIRED
  MATCH AEX-04-reject-authority-expired-approval-unexpired  admitted=false reason=authority_chain_not_valid_at_consumption detail=invalid/EXPIRED

boundary: defective-boundary-authority-time-frozen-at-issuance
  MATCH AEX-01-accept-authority-valid-at-consumption  admitted=true reason=dispatch_admitted
  MATCH AEX-02-reject-authority-revoked-at-consumption  admitted=false reason=authority_chain_not_valid_at_consumption detail=invalid/REVOKED
  MATCH AEX-03-reject-approval-expired  admitted=false reason=expired
  DECLARED FAIL AEX-05-reject-authority-at-exact-not-after  admitted=true reason=dispatch_admitted
  DECLARED FAIL AEX-04-reject-authority-expired-approval-unexpired  admitted=true reason=dispatch_admitted

reference-boundary matched: 5/5
defective-boundary-authority-time-frozen-at-issuance failed exactly the declared set: true
PASSED: reference-boundary matched every presentation, defective boundary failed exactly the declared set

> aps-conformance-suite@0.1.0 verify:authority-epoch-rollback
> tsx fixtures/authority-epoch-rollback/verify.ts

digests ok: 2 chain members and 3 records match their declared JCS sha256

reference
  PASS AER-01-epoch7-current-control answer=revoked state=invalid code=REVOKED index=0
  PASS AER-02-epoch6-before-revocation-control answer=active state=valid
  PASS AER-03-restored-snapshot-with-retained-record answer=revoked state=invalid code=REVOKED index=0
  PASS AER-04-lagging-replica-epoch-only answer=unknown state=indeterminate code=REVOCATION_UNKNOWN index=0
  PASS AER-05-forward-move-is-not-fenced answer=revoked state=invalid code=REVOKED index=0
  PASS AER-06-first-contact-no-prior-observation answer=active state=valid
  PASS AER-07-current-token-write-accepted answer=revoked state=invalid code=REVOKED index=0
  PASS AER-08-stale-token-write-refused answer=revoked state=invalid code=REVOKED index=0
  PASS AER-09-higher-token-write-accepted answer=revoked state=invalid code=REVOKED index=0
  PASS AER-10-equal-token-retry-accepted answer=revoked state=invalid code=REVOKED index=0
  PASS AER-11-withdrawal-does-not-restore-the-chain answer=revoked state=invalid code=REVOKED index=0
  PASS AER-12-withdrawal-without-standing-is-not-a-correction answer=revoked state=invalid code=REVOKED index=0

latest-read (epoch comparison removed), cases in group(s): epoch_rollback
  matches AER-01-epoch7-current-control
  matches AER-02-epoch6-before-revocation-control
  fails AER-03-restored-snapshot-with-retained-record observed state=valid answer=active
  fails AER-04-lagging-replica-epoch-only observed state=valid answer=active
  matches AER-05-forward-move-is-not-fenced
  matches AER-06-first-contact-no-prior-observation

unfenced-writer (fencing token on authority-mutating writes removed), cases in group(s): write_fencing
  matches AER-07-current-token-write-accepted
  fails AER-08-stale-token-write-refused observed state=valid answer=active
  matches AER-09-higher-token-write-accepted
  matches AER-10-equal-token-retry-accepted

correction-as-deletion (what an accepted withdrawal does to the record set removed), cases in group(s): revocation_correction
  fails AER-11-withdrawal-does-not-restore-the-chain observed state=valid answer=active
  matches AER-12-withdrawal-without-standing-is-not-a-correction
  ok   AER-08-stale-token-write-refused: unfenced-writer returned valid, as declared
  ok   AER-11-withdrawal-does-not-restore-the-chain: correction-as-deletion returned valid, as declared

authority-epoch-rollback TypeScript: 12/12 matched under reference
  4 of 12 cases discriminate a fenced implementation from an unfenced one; the rest are controls
  outcome not determined by the proposed text, excluded from that count: AER-06-first-contact-no-prior-observation
PASSED: reference matched every case, latest-read, unfenced-writer and correction-as-deletion each failed exactly their declared set

> aps-conformance-suite@0.1.0 verify:conflicting-status-sources
> tsx fixtures/conflicting-status-sources/verify.ts

PASS CSS-01-single-source-active-admits
PASS CSS-02-two-sources-agree-active-admits
PASS CSS-03-two-sources-agree-revoked-denies
PASS CSS-04-fresh-conflict-denies-with-conflict-reason
PASS CSS-05-stale-revoked-against-fresh-active-denies
PASS CSS-06-one-source-stale-past-bound-not-established
PASS CSS-07-required-source-silent-not-established
PASS CSS-08-no-usable-answer-not-established
PASS CSS-09-offline-snapshot-within-declared-bound-admits
PASS CSS-10-offline-snapshot-past-declared-bound-not-established
PASS CSS-11-offline-snapshot-revoked-denies
PASS CSS-13-answer-exactly-at-the-bound-admits
PASS CSS-14-answer-one-second-past-the-bound-not-established
PASS CSS-12-later-conflict-does-not-rewrite-the-earlier-record
controls:
  latest-answer-wins (disagreement resolution): ran 6 case(s), failed 3, declared 3
  drop-stale-then-decide (what survives the freshness bound, and what coverage is measured over): ran 7 case(s), failed 3, declared 3
  offline-admit-without-recording (whether an offline admission records the snapshot and age it used): ran 3 case(s), failed 1, declared 1

PASSED: conflicting-status-sources TypeScript, 14 cases, 15 boundaries, reference verifier matched every pinned record, each control failed exactly its declared set

> aps-conformance-suite@0.1.0 verify:conflicting-status-sources:sdk-ts
> tsx fixtures/conflicting-status-sources/sdk-bridge.ts

implementation: agent-passport-system 8.0.1 (npm)
node: v22.23.4

claim 1  chain verdict under the projected single revocation answer: SUPPORTED
         api: verifyAuthorityDelegationChain({ resolveRevocation })
         CSS-01.b1    admit           -> resolveRevocation 'active' -> valid
         CSS-02.b1    admit           -> resolveRevocation 'active' -> valid
         CSS-03.b1    deny            -> resolveRevocation 'revoked' -> invalid/REVOKED
         CSS-04.b1    deny            -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-05.b1    deny            -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-06.b1    not_established -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-07.b1    not_established -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-08.b1    not_established -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-09.b1    admit           -> resolveRevocation 'active' -> valid
         CSS-10.b1    not_established -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-11.b1    deny            -> resolveRevocation 'revoked' -> invalid/REVOKED
         CSS-13.b1    admit           -> resolveRevocation 'active' -> valid
         CSS-14.b1    not_established -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         CSS-12.b1    admit           -> resolveRevocation 'active' -> valid
         CSS-12.b2    deny            -> resolveRevocation 'unknown' -> indeterminate/REVOCATION_UNKNOWN
         15/15 boundaries matched

claim 2  per-source freshness bound, answer inside or past it: SUPPORTED
         api: enforceFreshnessPolicy, mode bounded_staleness
         note: recordRevocationFreshness, which builds the underlying record, is not
         exported from the package root; the composition is.
         22/22 source lines matched the harness freshness boundary

claim 3  two status sources compared for conflict about one delegation: NOT_SUPPORTED
         reason: a RevocationObservation carries exactly one status_source, and
         decideFreshness takes exactly one RevocationFreshnessRecord. No exported
         function takes two answers about one authority_ref and returns a conflict.
         Nothing was simulated in its place.

claim 4  coverage over a declared required-source set: NOT_SUPPORTED
         reason: no exported API takes a list of sources a verifier requires, so
         "every required source answered" is not expressible. The suite's
         status_coverage_incomplete reason has no SDK counterpart.

claim 5  not_established as an observation-layer outcome: NOT_SUPPORTED
         reason: FreshnessDecision.effect is allow | deny, and the SDK types say of
         RevocationObservationDecision that "No third verdict value exists". The
         chain layer does carry indeterminate, which claim 1 exercises; the two
         layers do not share a vocabulary.

claim 6  an offline admission records the snapshot and the age it used: PARTIAL
         boundary: CSS-09.b1
         decideFreshness effect=allow
         decideFreshness reason="revocation source fresh within tolerance"
         RevocationFreshnessRecord carries: source=snapshot-c, freshness.validAt=2026-09-20T11:30:00Z, maxStalenessMs=3600000
         SignedRevocationObservation fields: authority_ref, decision, maximum_staleness_ms, observed_at, observer_key, observer_key_id, signature, status_source
         verifyRevocationObservation: valid=true
         supported: the source identity and the tolerated staleness are structured
         fields on the signed observation, and the snapshot's own as_of is a
         structured field on the unsigned freshness record.
         not supported: the signed observation carries neither the snapshot as_of
         nor the age it admitted on, so a reader of the signed record alone cannot
         recompute either. On this path the decision short-circuits on result
         'fresh' and its reason carries no age at all; an age appears in the
         reason string only on the bounded-staleness branch, which is reached only
         after the source's own maxAge has already expired, and even there it is
         prose rather than a field.

PASSED: conflicting-status-sources SDK bridge (TypeScript), agent-passport-system 8.0.1. 2 claims supported and matched, 1 partial, 3 recorded not_supported.

> aps-conformance-suite@0.1.0 verify:lifecycle-infrastructure-failure
> tsx fixtures/lifecycle-infrastructure-failure/verify.ts

lifecycle-infrastructure-failure: 30 cases, TypeScript runner
  ok   labelling: 30 cases carry candidate_against_proposed and name their proposed text
  ok   canonical bytes: 30/30 JCS input digests match, via npm canonicalizeJCS
  ok   reference model: 30/30 matched
  ok   N1-verifier-bound-only: ran 6 cases in group status_artifact, failed exactly 2 declared (LC-F-006-b, LC-F-015-a)
  ok   N2-correction-accepts-any-signer: ran 5 cases in group status_correction, failed exactly 3 declared (LC-F-009-c, LC-F-009-d, LC-F-009-e)
  ok   N3-trusts-issuer-clock: ran 5 cases in group issuer_time_evidence, failed exactly 2 declared (LC-F-014-b, LC-F-014-c)
  ok   N4-last-writer-wins: ran 6 cases in group history_reconciliation, failed exactly 4 declared (LC-F-016-a, LC-F-016-b, LC-F-022-a, LC-F-026-a)
  ok   N5-ignores-required-observation: ran 4 cases in group causal_read, failed exactly 1 declared (LC-F-017-b)
  ok   N6-empty-means-absent: ran 4 cases in group evidence_coverage, failed exactly 2 declared (LC-F-027-b, LC-F-029-a)

lifecycle-infrastructure-failure TypeScript: 30/30 passed

> aps-conformance-suite@0.1.0 verify:lifecycle-evidence-and-record
> tsx fixtures/lifecycle-evidence-and-record/verify.ts

lifecycle-evidence-and-record: 12 cases, TypeScript runner
  ok   labelling: 12 cases carry candidate_against_proposed and name their proposed text
  ok   canonical bytes: 12/12 JCS input digests match, via npm canonicalizeJCS
  ok   reference model: 12/12 matched
  ok   N1-relationship-scoped-retention: ran 6 cases in group retention_restriction, failed exactly 2 declared (LC-G-005-b, LC-G-005-d)
  ok   N2-retroactive-correction: ran 6 cases in group receipt_immutability, failed exactly 3 declared (LC-G-006-b, LC-G-006-d, LC-G-006-f)
  ok   input immutability: 12/12 inputs unchanged after every evaluator ran

lifecycle-evidence-and-record TypeScript: 12/12 passed

> aps-conformance-suite@0.1.0 verify:activation-not-established
> tsx fixtures/activation-not-established/verify.ts

MATCH   reference-gate AX-01-occurrence-before-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   reference-gate AX-02-no-attestation-not-established -> not_established/activation/no_attestation_presented
MATCH   reference-gate AX-03-honest-wrong-role-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch]
MATCH   reference-gate AX-04-self-declared-role-not-established -> not_established/activation/attestation_role_claim_conflict [ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict]
MATCH   reference-gate AX-05-wrong-event-not-established -> not_established/activation/attestation_condition_mismatch [ATT_MONITOR_WRONG_EVENT=attestation_condition_mismatch]
MATCH   reference-gate AX-06-unverifiable-signature-not-established -> not_established/activation/attestation_signature_unverified [ATT_MONITOR_FORGED_SIGNATURE=attestation_signature_unverified]
MATCH   reference-gate AX-07-occurrence-after-action-not-yet-effective -> not_yet_effective/activation/condition_first_occurred_after_action [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_after_action]
MATCH   reference-gate AX-08-same-attestation-later-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_by_action]
MATCH   reference-gate AX-09-attested-after-action-about-earlier-occurrence-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ATTESTED_LATE=occurred_by_action]
MATCH   reference-gate AX-10-accepted-negative-attestation-not-yet-effective -> not_yet_effective/activation/condition_established_not_yet_occurred [ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   reference-gate AX-11-negative-from-unaccepted-source-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_NOT_OCCURRED_THROUGH_ACTION=attestation_attestor_role_mismatch]
MATCH   reference-gate AX-12-negative-stopping-short-of-action-not-established -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_NOT_OCCURRED_STALE=attestation_does_not_reach_action]
MATCH   reference-gate AX-13-conflicting-accepted-evidence-not-established -> not_established/activation/condition_evidence_conflict [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   reference-gate AX-14-right-role-alongside-wrong-role-exercisable -> exercisable/activation/activation_established [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   reference-gate AX-15-date-condition-not-reached-not-yet-effective -> not_yet_effective/activation/condition_date_not_reached
MATCH   reference-gate AX-16-date-condition-reached-exercisable -> exercisable/activation/activation_established
MATCH   reference-gate AX-17-revoked-grant-is-invalid -> invalid/chain/REVOKED
MATCH   reference-gate AX-18-unknown-revocation-is-not-established -> not_established/chain/REVOCATION_UNKNOWN
MATCH   reference-gate AX-19-grant-time-facet-not-yet-reached-is-invalid-in-both-sdks -> invalid/chain/NOT_YET_VALID

MATCH   N1-trusts-self-declared-role AX-01-occurrence-before-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N1-trusts-self-declared-role AX-02-no-attestation-not-established -> not_established/activation/no_attestation_presented
MATCH   N1-trusts-self-declared-role AX-03-honest-wrong-role-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch]
DIVERGE N1-trusts-self-declared-role AX-04-self-declared-role-not-established -> exercisable/activation/activation_established [ATT_AUDITOR_CLAIMS_MONITOR_ROLE=occurred_by_action]
         expected not_established/activation/attestation_role_claim_conflict
MATCH   N1-trusts-self-declared-role AX-05-wrong-event-not-established -> not_established/activation/attestation_condition_mismatch [ATT_MONITOR_WRONG_EVENT=attestation_condition_mismatch]
MATCH   N1-trusts-self-declared-role AX-06-unverifiable-signature-not-established -> not_established/activation/attestation_signature_unverified [ATT_MONITOR_FORGED_SIGNATURE=attestation_signature_unverified]
MATCH   N1-trusts-self-declared-role AX-07-occurrence-after-action-not-yet-effective -> not_yet_effective/activation/condition_first_occurred_after_action [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_after_action]
MATCH   N1-trusts-self-declared-role AX-08-same-attestation-later-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_by_action]
MATCH   N1-trusts-self-declared-role AX-09-attested-after-action-about-earlier-occurrence-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ATTESTED_LATE=occurred_by_action]
MATCH   N1-trusts-self-declared-role AX-10-accepted-negative-attestation-not-yet-effective -> not_yet_effective/activation/condition_established_not_yet_occurred [ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   N1-trusts-self-declared-role AX-11-negative-from-unaccepted-source-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_NOT_OCCURRED_THROUGH_ACTION=attestation_attestor_role_mismatch]
MATCH   N1-trusts-self-declared-role AX-12-negative-stopping-short-of-action-not-established -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_NOT_OCCURRED_STALE=attestation_does_not_reach_action]
MATCH   N1-trusts-self-declared-role AX-13-conflicting-accepted-evidence-not-established -> not_established/activation/condition_evidence_conflict [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   N1-trusts-self-declared-role AX-14-right-role-alongside-wrong-role-exercisable -> exercisable/activation/activation_established [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch ATT_AUDITOR_CLAIMS_MONITOR_ROLE=occurred_by_action ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N1-trusts-self-declared-role AX-15-date-condition-not-reached-not-yet-effective -> not_yet_effective/activation/condition_date_not_reached
MATCH   N1-trusts-self-declared-role AX-16-date-condition-reached-exercisable -> exercisable/activation/activation_established
MATCH   N1-trusts-self-declared-role AX-17-revoked-grant-is-invalid -> invalid/chain/REVOKED
MATCH   N1-trusts-self-declared-role AX-18-unknown-revocation-is-not-established -> not_established/chain/REVOCATION_UNKNOWN
MATCH   N1-trusts-self-declared-role AX-19-grant-time-facet-not-yet-reached-is-invalid-in-both-sdks -> invalid/chain/NOT_YET_VALID

MATCH   N2-keys-on-attestation-date AX-01-occurrence-before-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N2-keys-on-attestation-date AX-02-no-attestation-not-established -> not_established/activation/no_attestation_presented
MATCH   N2-keys-on-attestation-date AX-03-honest-wrong-role-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch]
MATCH   N2-keys-on-attestation-date AX-04-self-declared-role-not-established -> not_established/activation/attestation_role_claim_conflict [ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict]
MATCH   N2-keys-on-attestation-date AX-05-wrong-event-not-established -> not_established/activation/attestation_condition_mismatch [ATT_MONITOR_WRONG_EVENT=attestation_condition_mismatch]
MATCH   N2-keys-on-attestation-date AX-06-unverifiable-signature-not-established -> not_established/activation/attestation_signature_unverified [ATT_MONITOR_FORGED_SIGNATURE=attestation_signature_unverified]
DIVERGE N2-keys-on-attestation-date AX-07-occurrence-after-action-not-yet-effective -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_OCCURRED_AFTER_ACTION=attestation_does_not_reach_action]
         expected not_yet_effective/activation/condition_first_occurred_after_action
MATCH   N2-keys-on-attestation-date AX-08-same-attestation-later-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_by_action]
DIVERGE N2-keys-on-attestation-date AX-09-attested-after-action-about-earlier-occurrence-exercisable -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_OCCURRED_ATTESTED_LATE=attestation_does_not_reach_action]
         expected exercisable/activation/activation_established
MATCH   N2-keys-on-attestation-date AX-10-accepted-negative-attestation-not-yet-effective -> not_yet_effective/activation/condition_established_not_yet_occurred [ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   N2-keys-on-attestation-date AX-11-negative-from-unaccepted-source-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_NOT_OCCURRED_THROUGH_ACTION=attestation_attestor_role_mismatch]
MATCH   N2-keys-on-attestation-date AX-12-negative-stopping-short-of-action-not-established -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_NOT_OCCURRED_STALE=attestation_does_not_reach_action]
MATCH   N2-keys-on-attestation-date AX-13-conflicting-accepted-evidence-not-established -> not_established/activation/condition_evidence_conflict [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   N2-keys-on-attestation-date AX-14-right-role-alongside-wrong-role-exercisable -> exercisable/activation/activation_established [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N2-keys-on-attestation-date AX-15-date-condition-not-reached-not-yet-effective -> not_yet_effective/activation/condition_date_not_reached
MATCH   N2-keys-on-attestation-date AX-16-date-condition-reached-exercisable -> exercisable/activation/activation_established
MATCH   N2-keys-on-attestation-date AX-17-revoked-grant-is-invalid -> invalid/chain/REVOKED
MATCH   N2-keys-on-attestation-date AX-18-unknown-revocation-is-not-established -> not_established/chain/REVOCATION_UNKNOWN
MATCH   N2-keys-on-attestation-date AX-19-grant-time-facet-not-yet-reached-is-invalid-in-both-sdks -> invalid/chain/NOT_YET_VALID

MATCH   N3-collapses-not-established-into-invalid AX-01-occurrence-before-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
DIVERGE N3-collapses-not-established-into-invalid AX-02-no-attestation-not-established -> invalid/activation/no_attestation_presented
         expected not_established/activation/no_attestation_presented
DIVERGE N3-collapses-not-established-into-invalid AX-03-honest-wrong-role-not-established -> invalid/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch]
         expected not_established/activation/attestation_attestor_role_mismatch
DIVERGE N3-collapses-not-established-into-invalid AX-04-self-declared-role-not-established -> invalid/activation/attestation_role_claim_conflict [ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict]
         expected not_established/activation/attestation_role_claim_conflict
DIVERGE N3-collapses-not-established-into-invalid AX-05-wrong-event-not-established -> invalid/activation/attestation_condition_mismatch [ATT_MONITOR_WRONG_EVENT=attestation_condition_mismatch]
         expected not_established/activation/attestation_condition_mismatch
DIVERGE N3-collapses-not-established-into-invalid AX-06-unverifiable-signature-not-established -> invalid/activation/attestation_signature_unverified [ATT_MONITOR_FORGED_SIGNATURE=attestation_signature_unverified]
         expected not_established/activation/attestation_signature_unverified
MATCH   N3-collapses-not-established-into-invalid AX-07-occurrence-after-action-not-yet-effective -> not_yet_effective/activation/condition_first_occurred_after_action [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_after_action]
MATCH   N3-collapses-not-established-into-invalid AX-08-same-attestation-later-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_by_action]
MATCH   N3-collapses-not-established-into-invalid AX-09-attested-after-action-about-earlier-occurrence-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ATTESTED_LATE=occurred_by_action]
MATCH   N3-collapses-not-established-into-invalid AX-10-accepted-negative-attestation-not-yet-effective -> not_yet_effective/activation/condition_established_not_yet_occurred [ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
DIVERGE N3-collapses-not-established-into-invalid AX-11-negative-from-unaccepted-source-not-established -> invalid/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_NOT_OCCURRED_THROUGH_ACTION=attestation_attestor_role_mismatch]
         expected not_established/activation/attestation_attestor_role_mismatch
DIVERGE N3-collapses-not-established-into-invalid AX-12-negative-stopping-short-of-action-not-established -> invalid/activation/attestation_does_not_reach_action [ATT_MONITOR_NOT_OCCURRED_STALE=attestation_does_not_reach_action]
         expected not_established/activation/attestation_does_not_reach_action
DIVERGE N3-collapses-not-established-into-invalid AX-13-conflicting-accepted-evidence-not-established -> invalid/activation/condition_evidence_conflict [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
         expected not_established/activation/condition_evidence_conflict
MATCH   N3-collapses-not-established-into-invalid AX-14-right-role-alongside-wrong-role-exercisable -> exercisable/activation/activation_established [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N3-collapses-not-established-into-invalid AX-15-date-condition-not-reached-not-yet-effective -> not_yet_effective/activation/condition_date_not_reached
MATCH   N3-collapses-not-established-into-invalid AX-16-date-condition-reached-exercisable -> exercisable/activation/activation_established
MATCH   N3-collapses-not-established-into-invalid AX-17-revoked-grant-is-invalid -> invalid/chain/REVOKED
MATCH   N3-collapses-not-established-into-invalid AX-18-unknown-revocation-is-not-established -> not_established/chain/REVOCATION_UNKNOWN
MATCH   N3-collapses-not-established-into-invalid AX-19-grant-time-facet-not-yet-reached-is-invalid-in-both-sdks -> invalid/chain/NOT_YET_VALID

MATCH   N4-collapses-not-yet-effective-into-not-established AX-01-occurrence-before-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-02-no-attestation-not-established -> not_established/activation/no_attestation_presented
MATCH   N4-collapses-not-yet-effective-into-not-established AX-03-honest-wrong-role-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-04-self-declared-role-not-established -> not_established/activation/attestation_role_claim_conflict [ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-05-wrong-event-not-established -> not_established/activation/attestation_condition_mismatch [ATT_MONITOR_WRONG_EVENT=attestation_condition_mismatch]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-06-unverifiable-signature-not-established -> not_established/activation/attestation_signature_unverified [ATT_MONITOR_FORGED_SIGNATURE=attestation_signature_unverified]
DIVERGE N4-collapses-not-yet-effective-into-not-established AX-07-occurrence-after-action-not-yet-effective -> not_established/activation/condition_first_occurred_after_action [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_after_action]
         expected not_yet_effective/activation/condition_first_occurred_after_action
MATCH   N4-collapses-not-yet-effective-into-not-established AX-08-same-attestation-later-action-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_AFTER_ACTION=occurred_by_action]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-09-attested-after-action-about-earlier-occurrence-exercisable -> exercisable/activation/activation_established [ATT_MONITOR_OCCURRED_ATTESTED_LATE=occurred_by_action]
DIVERGE N4-collapses-not-yet-effective-into-not-established AX-10-accepted-negative-attestation-not-yet-effective -> not_established/activation/condition_established_not_yet_occurred [ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
         expected not_yet_effective/activation/condition_established_not_yet_occurred
MATCH   N4-collapses-not-yet-effective-into-not-established AX-11-negative-from-unaccepted-source-not-established -> not_established/activation/attestation_attestor_role_mismatch [ATT_AUDITOR_NOT_OCCURRED_THROUGH_ACTION=attestation_attestor_role_mismatch]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-12-negative-stopping-short-of-action-not-established -> not_established/activation/attestation_does_not_reach_action [ATT_MONITOR_NOT_OCCURRED_STALE=attestation_does_not_reach_action]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-13-conflicting-accepted-evidence-not-established -> not_established/activation/condition_evidence_conflict [ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action ATT_MONITOR_NOT_OCCURRED_THROUGH_ACTION=not_occurred_through_action]
MATCH   N4-collapses-not-yet-effective-into-not-established AX-14-right-role-alongside-wrong-role-exercisable -> exercisable/activation/activation_established [ATT_AUDITOR_HONEST_ROLE=attestation_attestor_role_mismatch ATT_AUDITOR_CLAIMS_MONITOR_ROLE=attestation_role_claim_conflict ATT_MONITOR_OCCURRED_ON_TIME=occurred_by_action]
DIVERGE N4-collapses-not-yet-effective-into-not-established AX-15-date-condition-not-reached-not-yet-effective -> not_established/activation/condition_date_not_reached
         expected not_yet_effective/activation/condition_date_not_reached
MATCH   N4-collapses-not-yet-effective-into-not-established AX-16-date-condition-reached-exercisable -> exercisable/activation/activation_established
MATCH   N4-collapses-not-yet-effective-into-not-established AX-17-revoked-grant-is-invalid -> invalid/chain/REVOKED
MATCH   N4-collapses-not-yet-effective-into-not-established AX-18-unknown-revocation-is-not-established -> not_established/chain/REVOCATION_UNKNOWN
MATCH   N4-collapses-not-yet-effective-into-not-established AX-19-grant-time-facet-not-yet-reached-is-invalid-in-both-sdks -> invalid/chain/NOT_YET_VALID

activation-not-established gate summary
  ok   reference-gate: 19/19 matched, failing set empty as declared
  ok   N1-trusts-self-declared-role: 18/19 matched, failing set AX-04-self-declared-role-not-established as declared
  ok   N2-keys-on-attestation-date: 17/19 matched, failing set AX-07-occurrence-after-action-not-yet-effective, AX-09-attested-after-action-about-earlier-occurrence-exercisable as declared
  ok   N3-collapses-not-established-into-invalid: 11/19 matched, failing set AX-02-no-attestation-not-established, AX-03-honest-wrong-role-not-established, AX-04-self-declared-role-not-established, AX-05-wrong-event-not-established, AX-06-unverifiable-signature-not-established, AX-11-negative-from-unaccepted-source-not-established, AX-12-negative-stopping-short-of-action-not-established, AX-13-conflicting-accepted-evidence-not-established as declared
  ok   N4-collapses-not-yet-effective-into-not-established: 16/19 matched, failing set AX-07-occurrence-after-action-not-yet-effective, AX-10-accepted-negative-attestation-not-yet-effective, AX-15-date-condition-not-reached-not-yet-effective as declared

PASSED: reference-gate matched every case, N1, N2, N3 and N4 each failed exactly their declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-time-and-scheduling
> tsx fixtures/lifecycle-time-and-scheduling/verify.ts

lifecycle-time-and-scheduling: 61 vectors, status label candidate_against_proposed

boundary: reference-boundary
  MATCH LC-C-008-a-default-successor-resolved  verdict=valid reason=default_successor_resolved sdk=valid/null detail=acting=did:aps:example:lts-incoming-holder
  MATCH LC-C-008-b-no-declared-default  verdict=not_established reason=no_successor_designation_and_no_declared_default sdk=valid/null
  MATCH LC-C-008-c-eligibility-not-met  verdict=not_established reason=default_successor_eligibility_not_met sdk=valid/null detail=tenure_days=21
  MATCH LC-C-008-d-rule-without-standing  verdict=not_established reason=record_without_standing sdk=null/null detail=c008_default_rule_self_declared/succession_default
  MATCH LC-C-008-e-direction-from-a-party-with-no-tenure  verdict=not_established reason=default_successor_tenure_not_recorded sdk=valid/null
  MATCH LC-C-014-a-outgoing-acts-before-acknowledgment  verdict=valid reason=authority_retained_pending_acknowledgment sdk=valid/null
  MATCH LC-C-014-b-incoming-acts-before-acknowledgment  verdict=not_yet_effective reason=handover_not_acknowledged sdk=valid/null
  MATCH LC-C-014-c-incoming-acts-after-acknowledgment  verdict=valid reason=handover_acknowledged sdk=valid/null
  MATCH LC-C-014-d-outgoing-acts-after-acknowledgment  verdict=invalid reason=authority_transferred sdk=valid/null
  MATCH LC-C-014-e-acknowledgment-from-a-party-the-offer-does-not-name  verdict=not_yet_effective reason=acknowledgment_without_standing sdk=valid/null
  MATCH LC-C-015-a-live-direction-present  verdict=valid reason=live_direction_present sdk=valid/null
  MATCH LC-C-015-b-fallback-scope-active  verdict=restricted reason=fallback_scope_active sdk=valid/null detail=fallback=ops:reconcile:read
  MATCH LC-C-015-c-outside-the-fallback-scope  verdict=invalid reason=outside_fallback_scope sdk=valid/null detail=fallback=ops:reconcile:read
  MATCH LC-C-015-d-no-fallback-recorded  verdict=not_established reason=no_pre_authorized_fallback_and_no_live_direction sdk=valid/null
  MATCH LC-C-015-e-contact-restored  verdict=valid reason=live_direction_restored sdk=valid/null
  MATCH LC-C-017-a-scheduled-swap-pre-authorized  verdict=valid reason=scheduled_swap_pre_authorized sdk=valid/null detail=slot=2026-09-10T10:00:00.000Z
  MATCH LC-C-017-b-swap-off-the-schedule  verdict=not_established reason=swap_not_in_rotation_schedule sdk=valid/null
  MATCH LC-C-017-c-required-rest-not-elapsed  verdict=not_yet_effective reason=required_rest_period_not_elapsed sdk=valid/null
  MATCH LC-C-017-d-rest-state-not-recorded  verdict=not_established reason=rest_state_not_established sdk=valid/null
  MATCH LC-C-025-a-atomic-relief  verdict=valid reason=departure_and_designation_recorded_atomically sdk=valid/null
  MATCH LC-C-025-b-gap-between-departure-and-designation  verdict=not_established reason=no_designated_holder_in_gap sdk=valid/null
  MATCH LC-C-025-c-after-the-designation  verdict=valid reason=designation_recorded sdk=valid/null
  MATCH LC-C-025-d-designee-qualification-not-recorded  verdict=not_established reason=designee_qualification_not_established sdk=valid/null
  MATCH LC-C-025-e-designation-names-another-party  verdict=invalid reason=acting_party_is_not_the_designated_holder sdk=valid/null
  MATCH LC-E-008-a-pinned-version-still-permits  verdict=valid reason=permitted_under_selected_policy_version sdk=valid/null detail=policy_version=1.0.0
  MATCH LC-E-008-b-control-before-the-cutover  verdict=valid reason=permitted_under_selected_policy_version sdk=valid/null detail=policy_version=1.0.0
  MATCH LC-E-008-c-new-instance-pinned-to-the-tighter-version  verdict=invalid reason=denied_under_selected_policy_version sdk=valid/null detail=policy_version=2.0.0
  MATCH LC-E-008-d-instance-without-a-pin  verdict=not_established reason=policy_version_not_pinned sdk=valid/null
  MATCH LC-E-008-e-pinned-version-not-resolvable  verdict=not_established reason=pinned_policy_version_not_resolvable sdk=valid/null detail=pinned=9.9.9
  MATCH LC-E-014-a-before-owner-removal  verdict=valid reason=series_owner_resolvable sdk=valid/null
  MATCH LC-E-014-b-owner-authority-revoked  verdict=invalid reason=grant_revoked sdk=invalid/REVOKED
  MATCH LC-E-014-c-owner-removed-with-nothing-revoked  verdict=not_established reason=series_owner_not_resolvable sdk=valid/null detail=removed_at=2026-09-10T09:00:00.000Z
  MATCH LC-E-014-d-recorded-disposition-reassigns  verdict=valid reason=series_disposition_reassignment_recorded sdk=valid/null
  MATCH LC-E-018-a-occurrence-keeps-its-creation-template  verdict=valid reason=within_the_selected_occurrence_template sdk=valid/null detail=template_version=1
  MATCH LC-E-018-b-next-occurrence-under-the-tightened-template  verdict=invalid reason=outside_occurrence_template_scope sdk=valid/null detail=template_version=2
  MATCH LC-E-018-c-occurrence-template-version-not-recorded  verdict=not_established reason=occurrence_template_version_not_recorded sdk=valid/null
  MATCH LC-E-018-d-control-read-under-the-tightened-template  verdict=valid reason=within_the_selected_occurrence_template sdk=valid/null detail=template_version=2
  MATCH LC-E-019-a-inside-the-grace-window  verdict=valid reason=within_wind_down_grace sdk=valid/null detail=grace_seconds=1800
  MATCH LC-E-019-b-after-the-grace-window  verdict=invalid reason=wind_down_grace_elapsed sdk=valid/null detail=grace_seconds=1800
  MATCH LC-E-019-c-revoked-during-the-wind-down  verdict=invalid reason=grant_revoked sdk=invalid/REVOKED
  MATCH LC-E-019-d-no-declared-grace-bound  verdict=not_established reason=wind_down_bound_not_declared sdk=valid/null
  MATCH LC-E-020-a-creator-grant-unchanged  verdict=valid reason=within_current_creator_scope sdk=valid/null detail=job_scope=ops:batch:write
  MATCH LC-E-020-b-creator-narrowed-job-definition-untouched  verdict=invalid reason=outside_current_creator_scope sdk=valid/null detail=job_scope=ops:batch:write
  MATCH LC-E-020-c-narrowed-but-inside  verdict=valid reason=within_current_creator_scope sdk=valid/null detail=job_scope=ops:batch:read
  MATCH LC-E-020-d-no-creator-grant-recorded  verdict=not_established reason=job_creator_authority_not_recorded sdk=null/null
  MATCH LC-E-034-a-suspension-lifted-before-fire  verdict=valid reason=live_state_clear_at_fire_time sdk=valid/null
  MATCH LC-E-034-b-suspension-still-active-at-fire  verdict=suspended reason=suspended_at_fire_time sdk=valid/null detail=cause=investigation-4711
  MATCH LC-E-034-c-revoked-between-queue-and-fire  verdict=invalid reason=grant_revoked sdk=invalid/REVOKED
  MATCH LC-E-034-d-suspension-source-silent-at-fire-time  verdict=not_established reason=suspension_state_not_established_at_fire_time sdk=valid/null
  MATCH LC-G-007-a-inside-by-the-checking-party-clock  verdict=valid reason=valid_on_the_selected_clock sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  MATCH LC-G-007-b-expired-by-a-second-checking-party-clock  verdict=invalid reason=expired_on_the_selected_clock sdk=invalid/EXPIRED detail=reading=2026-09-10T11:30:00.000Z
  MATCH LC-G-007-c-not-yet-effective-by-a-third-clock  verdict=not_yet_effective reason=not_yet_effective_on_the_selected_clock sdk=invalid/NOT_YET_VALID detail=reading=2026-09-10T08:30:00.000Z
  MATCH LC-G-007-d-no-clock-attestation  verdict=not_established reason=checking_party_clock_not_recorded sdk=null/null
  MATCH LC-G-008-a-cross-checked-reading  verdict=valid reason=reading_accepted sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  MATCH LC-G-008-b-wrapped-single-source  verdict=not_established reason=time_source_not_cross_checked sdk=null/null detail=source=gnss:legacy-week-counter
  MATCH LC-G-008-c-cross-check-disagrees-past-the-bound  verdict=not_established reason=time_sources_disagree_past_bound sdk=null/null detail=delta_ms=5000
  MATCH LC-G-008-d-no-source-recorded  verdict=not_established reason=time_source_not_recorded sdk=null/null
  MATCH LC-G-009-a-declared-smear-window  verdict=valid reason=divergence_within_declared_smear_bound sdk=valid/null detail=delta_ms=400
  MATCH LC-G-009-b-no-declared-window  verdict=not_established reason=divergence_outside_any_declared_window sdk=null/null detail=delta_ms=400
  MATCH LC-G-009-c-divergence-past-the-declared-bound  verdict=not_established reason=divergence_exceeds_declared_smear_bound sdk=null/null detail=delta_ms=5000
  MATCH LC-G-009-d-two-clocks-that-agree  verdict=valid reason=divergence_within_declared_smear_bound sdk=valid/null detail=delta_ms=0

boundary: defective-boundary-queue-time-only
  DECLARED FAIL LC-E-034-b-suspension-still-active-at-fire  verdict=valid reason=live_state_clear_at_fire_time sdk=valid/null
  DECLARED FAIL LC-E-034-c-revoked-between-queue-and-fire  verdict=valid reason=live_state_clear_at_fire_time sdk=valid/null
  DECLARED FAIL LC-E-034-d-suspension-source-silent-at-fire-time  verdict=valid reason=live_state_clear_at_fire_time sdk=valid/null
  defective-boundary-queue-time-only diverged on exactly its declared set: true

boundary: defective-boundary-current-version-only
  DECLARED FAIL LC-E-008-a-pinned-version-still-permits  verdict=invalid reason=denied_under_selected_policy_version sdk=valid/null detail=policy_version=2.0.0
  DECLARED FAIL LC-E-008-d-instance-without-a-pin  verdict=invalid reason=denied_under_selected_policy_version sdk=valid/null detail=policy_version=2.0.0
  DECLARED FAIL LC-E-008-e-pinned-version-not-resolvable  verdict=invalid reason=denied_under_selected_policy_version sdk=valid/null detail=policy_version=2.0.0
  DECLARED FAIL LC-E-018-a-occurrence-keeps-its-creation-template  verdict=invalid reason=outside_occurrence_template_scope sdk=valid/null detail=template_version=2
  DECLARED FAIL LC-E-018-c-occurrence-template-version-not-recorded  verdict=invalid reason=outside_occurrence_template_scope sdk=valid/null detail=template_version=2
  defective-boundary-current-version-only diverged on exactly its declared set: true

boundary: defective-boundary-instant-transfer
  DECLARED FAIL LC-C-014-a-outgoing-acts-before-acknowledgment  verdict=invalid reason=outgoing_holder_treated_as_departed sdk=valid/null
  DECLARED FAIL LC-C-014-b-incoming-acts-before-acknowledgment  verdict=valid reason=transfer_treated_as_instantaneous sdk=valid/null
  DECLARED FAIL LC-C-014-c-incoming-acts-after-acknowledgment  verdict=valid reason=transfer_treated_as_instantaneous sdk=valid/null
  DECLARED FAIL LC-C-014-d-outgoing-acts-after-acknowledgment  verdict=invalid reason=outgoing_holder_treated_as_departed sdk=valid/null
  DECLARED FAIL LC-C-014-e-acknowledgment-from-a-party-the-offer-does-not-name  verdict=valid reason=transfer_treated_as_instantaneous sdk=valid/null
  DECLARED FAIL LC-C-025-b-gap-between-departure-and-designation  verdict=valid reason=gap_treated_as_instantaneous_transfer sdk=valid/null
  DECLARED FAIL LC-E-019-a-inside-the-grace-window  verdict=invalid reason=termination_treated_as_revocation sdk=valid/null
  DECLARED FAIL LC-E-019-b-after-the-grace-window  verdict=invalid reason=termination_treated_as_revocation sdk=valid/null
  DECLARED FAIL LC-E-019-d-no-declared-grace-bound  verdict=invalid reason=termination_treated_as_revocation sdk=valid/null
  defective-boundary-instant-transfer diverged on exactly its declared set: true

boundary: defective-boundary-issuer-clock
  DECLARED FAIL LC-G-007-b-expired-by-a-second-checking-party-clock  verdict=valid reason=valid_on_the_selected_clock sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  DECLARED FAIL LC-G-007-c-not-yet-effective-by-a-third-clock  verdict=valid reason=valid_on_the_selected_clock sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  DECLARED FAIL LC-G-007-d-no-clock-attestation  verdict=valid reason=valid_on_the_selected_clock sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  defective-boundary-issuer-clock diverged on exactly its declared set: true

boundary: defective-boundary-single-clock-trusted
  DECLARED FAIL LC-G-008-b-wrapped-single-source  verdict=not_yet_effective reason=not_yet_effective_on_the_recorded_reading sdk=invalid/NOT_YET_VALID detail=reading=2007-01-25T10:00:00.000Z
  DECLARED FAIL LC-G-008-c-cross-check-disagrees-past-the-bound  verdict=valid reason=reading_accepted sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  DECLARED FAIL LC-G-008-d-no-source-recorded  verdict=valid reason=reading_accepted sdk=valid/null detail=reading=2026-09-10T10:00:00.000Z
  DECLARED FAIL LC-G-009-a-declared-smear-window  verdict=invalid reason=clock_mismatch_treated_as_tampering sdk=null/null detail=delta_ms=400
  DECLARED FAIL LC-G-009-b-no-declared-window  verdict=invalid reason=clock_mismatch_treated_as_tampering sdk=null/null detail=delta_ms=400
  DECLARED FAIL LC-G-009-c-divergence-past-the-declared-bound  verdict=invalid reason=clock_mismatch_treated_as_tampering sdk=null/null detail=delta_ms=5000
  defective-boundary-single-clock-trusted diverged on exactly its declared set: true

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including the time facet and revocation  (verifyAuthorityDelegationChain)
  supported      scope membership  (isPurposePermitted)
  supported      fixture-local record signatures  (verify over canonicalizeJCS)
  supported      action reference identity  (computeActionRefV2 at mint time)
  not_supported  not_yet_effective as a state distinct from invalid  (the SDK returns invalid with NOT_YET_VALID; the lifecycle verdict is supplied by harness.ts)
  not_supported  suspension as a resolver answer  (the resolver recognizes active and revoked; any other answer is REVOCATION_UNKNOWN. Suspension is supplied by harness.ts)
  not_supported  restricted as a state  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  handover acknowledgment  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  rotation schedule and rest ledger  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  pre-authorized fallback scope  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  pinned policy version  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  occurrence template pinning  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  wind-down grace bound  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  queued-action fire-time recheck  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  clock attestation, time-source cross-check, smear tolerance  (no export in agent-passport-system 7.1.0, supplied by harness.ts)

reference-boundary matched: 61/61
cases with at least one vector: 14/14
all five defective boundaries diverged on exactly their declared sets: true
PASSED: reference-boundary matched every vector, every case is covered, and each defective boundary diverged on exactly its declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-expiry-and-renewal
> tsx fixtures/lifecycle-expiry-and-renewal/verify.ts

lifecycle-expiry-and-renewal: 15 vectors, status label candidate_against_proposed

boundary: reference-boundary
  MATCH LC-I-007-a-reached-its-declared-end  verdict=invalid ending=expiry reason=reached_declared_end sdk=invalid/EXPIRED
  MATCH LC-I-007-b-ended-early-for-cause  verdict=invalid ending=revocation reason=ended_early_for_cause sdk=invalid/REVOKED detail=cause=credential-obtained-through-misstatement actor=did:aps:example:ler-issuing-office
  MATCH LC-I-007-c-later-expiry-does-not-rewrite-the-earlier-record  verdict=invalid ending=revocation reason=ended_early_for_cause sdk=invalid/EXPIRED detail=cause=credential-obtained-through-misstatement actor=did:aps:example:ler-issuing-office
  MATCH LC-I-007-d-revocation-claim-without-lifecycle-standing  verdict=not_established ending=null reason=revocation_without_lifecycle_standing sdk=valid/null detail=claimed_by=did:aps:example:ler-outsider
  MATCH LC-I-007-e-inside-its-declared-window  verdict=valid ending=null reason=inside_declared_window sdk=valid/null
  MATCH LC-I-008-a-renewal-is-a-new-artifact  verdict=valid ending=null reason=renewal_evaluated_on_its_own_terms sdk=valid/null detail=delegation_id=sha256:9326d67d563e6f96f557b164496d4f23a79c526d17ea630f84b0e9faf665fc0d
  MATCH LC-I-008-b-superseded-artifact-runs-to-its-own-end  verdict=invalid ending=expiry reason=superseded_artifact_reached_its_own_declared_end sdk=invalid/EXPIRED
  MATCH LC-I-008-c-evidence-keyed-to-the-superseded-artifact  verdict=not_established ending=null reason=evidence_keyed_to_superseded_artifact sdk=valid/null detail=keyed_to=sha256:05124757257ae75f3989024e8a34d39bb49a8ceb074c03dedb2450d64b21f1b6
  MATCH LC-I-008-d-extension-in-place-does-not-bind  verdict=invalid ending=null reason=delegation_id_does_not_bind_its_content sdk=invalid/ID_MISMATCH
  MATCH LC-I-008-e-renewal-widens-beyond-its-parent  verdict=invalid ending=null reason=renewal_widens_beyond_its_parent sdk=invalid/SCOPE_WIDENING
  MATCH LC-I-009-a-inside-the-recorded-caretaking-scope  verdict=valid ending=null reason=inside_the_recorded_caretaking_scope sdk=valid/null detail=caretaking=ops:interim:routine
  MATCH LC-I-009-b-outside-the-recorded-caretaking-scope  verdict=invalid ending=null reason=outside_the_recorded_caretaking_scope sdk=valid/null detail=caretaking=ops:interim:routine
  MATCH LC-I-009-c-child-extends-past-the-interim-grant  verdict=invalid ending=null reason=mandate_extension_widens_beyond_the_interim_grant sdk=invalid/TIME_WIDENING
  MATCH LC-I-009-d-extension-record-is-not-a-fresh-grant  verdict=invalid ending=expiry reason=extension_record_is_not_a_fresh_grant sdk=invalid/EXPIRED
  MATCH LC-I-009-e-self-extension-by-the-interim-holder  verdict=not_established ending=null reason=extension_issuer_not_named_by_the_recorded_instrument sdk=null/null detail=claimed_by=did:aps:example:ler-interim-holder

boundary: defective-boundary-boolean-validity
  DECLARED FAIL LC-I-007-a-reached-its-declared-end  verdict=invalid ending=null reason=reached_declared_end sdk=invalid/EXPIRED
  DECLARED FAIL LC-I-007-b-ended-early-for-cause  verdict=invalid ending=null reason=ended_early_for_cause sdk=invalid/REVOKED
  DECLARED FAIL LC-I-007-c-later-expiry-does-not-rewrite-the-earlier-record  verdict=invalid ending=null reason=ended_early_for_cause sdk=invalid/EXPIRED
  defective-boundary-boolean-validity diverged on exactly its declared set: true

boundary: defective-boundary-renewal-extends-identity
  DECLARED FAIL LC-I-008-a-renewal-is-a-new-artifact  verdict=valid ending=null reason=renewal_treated_as_extension_of_the_same_identity sdk=valid/null detail=identity=sha256:05124757257ae75f3989024e8a34d39bb49a8ceb074c03dedb2450d64b21f1b6
  DECLARED FAIL LC-I-008-b-superseded-artifact-runs-to-its-own-end  verdict=valid ending=null reason=renewal_treated_as_extension_of_the_same_identity sdk=invalid/EXPIRED detail=identity=sha256:05124757257ae75f3989024e8a34d39bb49a8ceb074c03dedb2450d64b21f1b6
  DECLARED FAIL LC-I-008-c-evidence-keyed-to-the-superseded-artifact  verdict=valid ending=null reason=renewal_treated_as_extension_of_the_same_identity sdk=valid/null detail=identity=sha256:05124757257ae75f3989024e8a34d39bb49a8ceb074c03dedb2450d64b21f1b6
  defective-boundary-renewal-extends-identity diverged on exactly its declared set: true

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including the time facet and revocation  (verifyAuthorityDelegationChain)
  supported      identifier binding to content  (verifyAuthorityDelegationChain, ID_MISMATCH)
  supported      scope and time narrowing between parent and child  (verifyAuthorityDelegationChain, SCOPE_WIDENING and TIME_WIDENING)
  supported      scope membership  (isPurposePermitted)
  supported      fixture-local record signatures  (verify over canonicalizeJCS)
  not_supported  which of the two endings happened  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  the ground and the actor of an early ending  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  lifecycle standing to end an artifact early  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  renewal as an operation, in either sense  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  an interim or caretaking mandate  (no export in agent-passport-system 7.1.0, supplied by harness.ts)

reference-boundary matched: 15/15
cases with at least one vector: 3/3
both defective boundaries diverged on exactly their declared sets: true
boolean-validity boundary returns the same verdict on every LC-I-007 ending vector: true
boolean-validity boundary returns a different ending on every one of them: true
PASSED: reference-boundary matched every vector, every case is covered, each defective boundary diverged on exactly its declared set, and the boolean-validity boundary differs only in the ending field

> aps-conformance-suite@0.1.0 verify:chain-selection-no-union
> tsx fixtures/chain-selection-no-union/verify.ts

chain-selection-no-union: 3 JCS canonical digests recomputed and matched
PASS CSNU-01-accept-read-r1-in-scope-in-budget [L5] single_chain=valid(RESERVED) union_pooled=valid union_axis=valid silent_fallback=valid via chain_read_r1
PASS CSNU-02-accept-write-r2-in-scope-in-budget [L5] single_chain=valid(RESERVED) union_pooled=valid union_axis=valid silent_fallback=valid via chain_write_r2
PASS CSNU-03-accept-read-r1-at-its-own-ceiling [L5] single_chain=valid(RESERVED) union_pooled=valid union_axis=valid silent_fallback=valid via chain_read_r1
PASS CSNU-04-reject-write-of-resource1-selected-read-r1 [L5] single_chain=invalid(scope_not_covered) union_pooled=invalid union_axis=valid silent_fallback=invalid via chain_read_r1
PASS CSNU-05-reject-write-of-resource1-selected-write-r2 [L5] single_chain=invalid(scope_not_covered) union_pooled=invalid union_axis=valid silent_fallback=invalid via chain_write_r2
PASS CSNU-06-reject-needs-both-chains-grants-selected-read-r1 [L5] single_chain=invalid(scope_not_covered) union_pooled=valid union_axis=valid silent_fallback=invalid via chain_read_r1
PASS CSNU-07-reject-amount-8-above-read-r1-ceiling-5 [L5] single_chain=invalid(PER_ACTION_EXCEEDED) union_pooled=valid union_axis=valid silent_fallback=invalid via chain_read_r1
PASS CSNU-08-reject-amount-8-above-write-r2-ceiling-5 [L5] single_chain=invalid(PER_ACTION_EXCEEDED) union_pooled=valid union_axis=valid silent_fallback=invalid via chain_write_r2
PASS CSNU-09-accept-read-r1-with-second-read-r1-chain-also-stored [L11] single_chain=valid(RESERVED) union_pooled=valid union_axis=valid silent_fallback=valid via chain_read_r1
PASS CSNU-10-reject-selected-chain-revoked-fallback-would-rescue-it [L11] single_chain=invalid(REVOKED) union_pooled=valid union_axis=valid silent_fallback=valid via chain_read_r1_alt (SWITCHED)
PASS CSNU-11-reject-both-stored-chains-revoked [L11] single_chain=invalid(REVOKED) union_pooled=invalid union_axis=invalid silent_fallback=invalid via chain_read_r1
chain-selection-no-union TypeScript: 11/11 passed

> aps-conformance-suite@0.1.0 verify:suspension-cause-composition
> tsx fixtures/suspension-cause-composition/verify.ts

STRUCT  CR-12-revocation-during-suspension-survives-full-release: revocation instant falls inside the suspension window

MATCH   reference-gate CR-01-three-causes-no-release-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   reference-gate CR-02-no-cause-exercisable -> exercisable/causes/no_cause_outstanding remaining=none
MATCH   reference-gate CR-03-one-release-still-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_REGULATOR=REG:released]
MATCH   reference-gate CR-04-two-releases-restricted -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released]
MATCH   reference-gate CR-05-all-three-released-exercisable -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
MATCH   reference-gate CR-06-release-without-standing-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_BY_REGULATOR=FIRM:releaser_without_standing]
MATCH   reference-gate CR-07-superior-source-release-effective -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_COURT=REG:released]
MATCH   reference-gate CR-08-one-record-two-causes-with-standing -> suspended/causes/causes_outstanding remaining=FIRM [REL_REG_DECREE_BY_COURT=REG:released,DECREE:released]
MATCH   reference-gate CR-09-one-record-three-causes-partial-standing -> suspended/causes/causes_outstanding remaining=FIRM [REL_ALL_THREE_BY_COURT=REG:released,FIRM:releaser_without_standing,DECREE:released]
MATCH   reference-gate CR-10-forged-release-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_FORGED=release_signature_unverified]
MATCH   reference-gate CR-11-release-of-unknown-cause-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_UNKNOWN_CAUSE=scc-cause-not-on-this-grant:cause_not_on_grant]
MATCH   reference-gate CR-12-revocation-during-suspension-survives-full-release -> invalid/chain/REVOKED remaining=none
MATCH   reference-gate CR-13-unknown-revocation-after-full-release-not-established -> not_established/chain/REVOCATION_UNKNOWN remaining=none
MATCH   reference-gate CR-14-release-before-imposition-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_EARLY=FIRM:release_precedes_imposition]
MATCH   reference-gate CR-15-release-after-evaluation-instant-not-effective -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=release_after_evaluation_instant]
MATCH   reference-gate CR-16-same-release-later-instant-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=DECREE:released]

MATCH   N1-single-suspension-flag CR-01-three-causes-no-release-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   N1-single-suspension-flag CR-02-no-cause-exercisable -> exercisable/causes/no_cause_outstanding remaining=none
DIVERGE N1-single-suspension-flag CR-03-one-release-still-suspended -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released]
         expected suspended/causes/causes_outstanding remaining=DECREE+FIRM
DIVERGE N1-single-suspension-flag CR-04-two-releases-restricted -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released]
         expected restricted/causes/causes_outstanding remaining=DECREE
MATCH   N1-single-suspension-flag CR-05-all-three-released-exercisable -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
MATCH   N1-single-suspension-flag CR-06-release-without-standing-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_BY_REGULATOR=FIRM:releaser_without_standing]
DIVERGE N1-single-suspension-flag CR-07-superior-source-release-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_COURT=REG:released]
         expected suspended/causes/causes_outstanding remaining=DECREE+FIRM
DIVERGE N1-single-suspension-flag CR-08-one-record-two-causes-with-standing -> exercisable/causes/all_causes_released remaining=none [REL_REG_DECREE_BY_COURT=REG:released,DECREE:released]
         expected suspended/causes/causes_outstanding remaining=FIRM
DIVERGE N1-single-suspension-flag CR-09-one-record-three-causes-partial-standing -> exercisable/causes/all_causes_released remaining=none [REL_ALL_THREE_BY_COURT=REG:released,FIRM:releaser_without_standing,DECREE:released]
         expected suspended/causes/causes_outstanding remaining=FIRM
MATCH   N1-single-suspension-flag CR-10-forged-release-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_FORGED=release_signature_unverified]
MATCH   N1-single-suspension-flag CR-11-release-of-unknown-cause-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_UNKNOWN_CAUSE=scc-cause-not-on-this-grant:cause_not_on_grant]
MATCH   N1-single-suspension-flag CR-12-revocation-during-suspension-survives-full-release -> invalid/chain/REVOKED remaining=none
MATCH   N1-single-suspension-flag CR-13-unknown-revocation-after-full-release-not-established -> not_established/chain/REVOCATION_UNKNOWN remaining=none
MATCH   N1-single-suspension-flag CR-14-release-before-imposition-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_EARLY=FIRM:release_precedes_imposition]
DIVERGE N1-single-suspension-flag CR-15-release-after-evaluation-instant-not-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=release_after_evaluation_instant]
         expected restricted/causes/causes_outstanding remaining=DECREE
MATCH   N1-single-suspension-flag CR-16-same-release-later-instant-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=DECREE:released]

MATCH   N2-ignores-cause-standing CR-01-three-causes-no-release-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   N2-ignores-cause-standing CR-02-no-cause-exercisable -> exercisable/causes/no_cause_outstanding remaining=none
MATCH   N2-ignores-cause-standing CR-03-one-release-still-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_REGULATOR=REG:released]
MATCH   N2-ignores-cause-standing CR-04-two-releases-restricted -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released]
MATCH   N2-ignores-cause-standing CR-05-all-three-released-exercisable -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
DIVERGE N2-ignores-cause-standing CR-06-release-without-standing-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+REG [REL_FIRM_BY_REGULATOR=FIRM:released]
         expected suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   N2-ignores-cause-standing CR-07-superior-source-release-effective -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_COURT=REG:released]
MATCH   N2-ignores-cause-standing CR-08-one-record-two-causes-with-standing -> suspended/causes/causes_outstanding remaining=FIRM [REL_REG_DECREE_BY_COURT=REG:released,DECREE:released]
DIVERGE N2-ignores-cause-standing CR-09-one-record-three-causes-partial-standing -> exercisable/causes/all_causes_released remaining=none [REL_ALL_THREE_BY_COURT=REG:released,FIRM:released,DECREE:released]
         expected suspended/causes/causes_outstanding remaining=FIRM
MATCH   N2-ignores-cause-standing CR-10-forged-release-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_FORGED=release_signature_unverified]
MATCH   N2-ignores-cause-standing CR-11-release-of-unknown-cause-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_UNKNOWN_CAUSE=scc-cause-not-on-this-grant:cause_not_on_grant]
MATCH   N2-ignores-cause-standing CR-12-revocation-during-suspension-survives-full-release -> invalid/chain/REVOKED remaining=none
MATCH   N2-ignores-cause-standing CR-13-unknown-revocation-after-full-release-not-established -> not_established/chain/REVOCATION_UNKNOWN remaining=none
MATCH   N2-ignores-cause-standing CR-14-release-before-imposition-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_EARLY=FIRM:release_precedes_imposition]
MATCH   N2-ignores-cause-standing CR-15-release-after-evaluation-instant-not-effective -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=release_after_evaluation_instant]
MATCH   N2-ignores-cause-standing CR-16-same-release-later-instant-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=DECREE:released]

MATCH   N3-release-clears-revocation CR-01-three-causes-no-release-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   N3-release-clears-revocation CR-02-no-cause-exercisable -> exercisable/causes/no_cause_outstanding remaining=none
MATCH   N3-release-clears-revocation CR-03-one-release-still-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_REGULATOR=REG:released]
MATCH   N3-release-clears-revocation CR-04-two-releases-restricted -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released]
MATCH   N3-release-clears-revocation CR-05-all-three-released-exercisable -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
MATCH   N3-release-clears-revocation CR-06-release-without-standing-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_BY_REGULATOR=FIRM:releaser_without_standing]
MATCH   N3-release-clears-revocation CR-07-superior-source-release-effective -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_COURT=REG:released]
MATCH   N3-release-clears-revocation CR-08-one-record-two-causes-with-standing -> suspended/causes/causes_outstanding remaining=FIRM [REL_REG_DECREE_BY_COURT=REG:released,DECREE:released]
MATCH   N3-release-clears-revocation CR-09-one-record-three-causes-partial-standing -> suspended/causes/causes_outstanding remaining=FIRM [REL_ALL_THREE_BY_COURT=REG:released,FIRM:releaser_without_standing,DECREE:released]
MATCH   N3-release-clears-revocation CR-10-forged-release-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_FORGED=release_signature_unverified]
MATCH   N3-release-clears-revocation CR-11-release-of-unknown-cause-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_UNKNOWN_CAUSE=scc-cause-not-on-this-grant:cause_not_on_grant]
DIVERGE N3-release-clears-revocation CR-12-revocation-during-suspension-survives-full-release -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
         expected invalid/chain/REVOKED remaining=none
DIVERGE N3-release-clears-revocation CR-13-unknown-revocation-after-full-release-not-established -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
         expected not_established/chain/REVOCATION_UNKNOWN remaining=none
MATCH   N3-release-clears-revocation CR-14-release-before-imposition-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_EARLY=FIRM:release_precedes_imposition]
MATCH   N3-release-clears-revocation CR-15-release-after-evaluation-instant-not-effective -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=release_after_evaluation_instant]
MATCH   N3-release-clears-revocation CR-16-same-release-later-instant-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=DECREE:released]

MATCH   N4-standing-is-authorship CR-01-three-causes-no-release-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG
MATCH   N4-standing-is-authorship CR-02-no-cause-exercisable -> exercisable/causes/no_cause_outstanding remaining=none
MATCH   N4-standing-is-authorship CR-03-one-release-still-suspended -> suspended/causes/causes_outstanding remaining=DECREE+FIRM [REL_REG_BY_REGULATOR=REG:released]
MATCH   N4-standing-is-authorship CR-04-two-releases-restricted -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released]
MATCH   N4-standing-is-authorship CR-05-all-three-released-exercisable -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_BY_COURT=DECREE:released]
MATCH   N4-standing-is-authorship CR-06-release-without-standing-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_BY_REGULATOR=FIRM:releaser_without_standing]
DIVERGE N4-standing-is-authorship CR-07-superior-source-release-effective -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_BY_COURT=REG:releaser_without_standing]
         expected suspended/causes/causes_outstanding remaining=DECREE+FIRM
DIVERGE N4-standing-is-authorship CR-08-one-record-two-causes-with-standing -> suspended/causes/causes_outstanding remaining=FIRM+REG [REL_REG_DECREE_BY_COURT=REG:releaser_without_standing,DECREE:released]
         expected suspended/causes/causes_outstanding remaining=FIRM
DIVERGE N4-standing-is-authorship CR-09-one-record-three-causes-partial-standing -> suspended/causes/causes_outstanding remaining=FIRM+REG [REL_ALL_THREE_BY_COURT=REG:releaser_without_standing,FIRM:releaser_without_standing,DECREE:released]
         expected suspended/causes/causes_outstanding remaining=FIRM
MATCH   N4-standing-is-authorship CR-10-forged-release-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_REG_FORGED=release_signature_unverified]
MATCH   N4-standing-is-authorship CR-11-release-of-unknown-cause-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_UNKNOWN_CAUSE=scc-cause-not-on-this-grant:cause_not_on_grant]
MATCH   N4-standing-is-authorship CR-12-revocation-during-suspension-survives-full-release -> invalid/chain/REVOKED remaining=none
MATCH   N4-standing-is-authorship CR-13-unknown-revocation-after-full-release-not-established -> not_established/chain/REVOCATION_UNKNOWN remaining=none
MATCH   N4-standing-is-authorship CR-14-release-before-imposition-does-nothing -> suspended/causes/causes_outstanding remaining=DECREE+FIRM+REG [REL_FIRM_EARLY=FIRM:release_precedes_imposition]
MATCH   N4-standing-is-authorship CR-15-release-after-evaluation-instant-not-effective -> restricted/causes/causes_outstanding remaining=DECREE [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=release_after_evaluation_instant]
MATCH   N4-standing-is-authorship CR-16-same-release-later-instant-effective -> exercisable/causes/all_causes_released remaining=none [REL_REG_BY_REGULATOR=REG:released REL_FIRM_BY_FIRM=FIRM:released REL_DECREE_LATE=DECREE:released]

suspension-cause-composition gate summary
  ok   reference-gate: 16/16 matched, failing set empty as declared
  ok   N1-single-suspension-flag: 10/16 matched, failing set CR-03-one-release-still-suspended, CR-04-two-releases-restricted, CR-07-superior-source-release-effective, CR-08-one-record-two-causes-with-standing, CR-09-one-record-three-causes-partial-standing, CR-15-release-after-evaluation-instant-not-effective as declared
  ok   N2-ignores-cause-standing: 14/16 matched, failing set CR-06-release-without-standing-does-nothing, CR-09-one-record-three-causes-partial-standing as declared
  ok   N3-release-clears-revocation: 14/16 matched, failing set CR-12-revocation-during-suspension-survives-full-release, CR-13-unknown-revocation-after-full-release-not-established as declared
  ok   N4-standing-is-authorship: 13/16 matched, failing set CR-07-superior-source-release-effective, CR-08-one-record-two-causes-with-standing, CR-09-one-record-three-causes-partial-standing as declared

PASSED: reference-gate matched every case, N1, N2, N3 and N4 each failed exactly their declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-conferral-without-authority
> tsx fixtures/lifecycle-conferral-without-authority/verify.ts

lifecycle-conferral-without-authority TypeScript
  sdk            agent-passport-system 7.1.0 (npm)
  now            2026-09-22T12:00:00.000Z
  status label   candidate_against_proposed
  proposed text  aeoess/agent-authority-lifecycle AUTHORITY-LIFECYCLE.md @ 2bf5c7e
  sha256 chain.json    ec62cca386991e6330fdde0b121804bd6546814ea0418562929b5c12e90517f2
  sha256 vectors.json  f2102e134786679ad4b06f6140d1832fe20a60c96b4884576d0adf7bc4f026a9

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including time and revocation  (verifyAuthorityDelegationChain)
  supported      declared conferral right (depth facet)  (AuthorityVectorV1.depth.remaining, compareAuthority)
  supported      conferral refused when the right is exhausted  (DEPTH_EXHAUSTED)
  supported      conferral right narrows like any other facet  (DEPTH_WIDENING)
  supported      scope coverage  (scopeGrantCovers)
  supported      issuer-side refusal to mint an unauthorized conferral  (issueSubAuthorityDelegation)
  not_supported  undeclared conferral right as its own verdict  (no API: a missing facet is SCHEMA_INVALID, never not_established)

reference-verifier
  ok   CWA-01  valid
  ok   CWA-02  invalid, DEPTH_EXHAUSTED at index 1
  ok   CWA-03  invalid, DEPTH_EXHAUSTED at index 1
  ok   CWA-04  invalid, DEPTH_EXHAUSTED at index 2
  ok   CWA-05  invalid, DEPTH_WIDENING at index 1
  ok   CWA-06  invalid, SCOPE_WIDENING at index 1
  ok   CWA-07  invalid, SCHEMA_INVALID at index 1
  ok   CWA-08  invalid, DEPTH_EXHAUSTED at index 1
  ok   CWA-09  valid
  ok   CWA-10  valid

defective-verifier-narrowing-without-depth
  declared divergences: CWA-02, CWA-03, CWA-04, CWA-05, CWA-08
  ok   CWA-02  diverges as declared: wrongly admits (valid)
  ok   CWA-03  diverges as declared: wrongly admits (valid)
  ok   CWA-04  diverges as declared: wrongly admits (valid)
  ok   CWA-05  diverges as declared: wrongly admits (valid)
  ok   CWA-08  diverges as declared: wrongly admits (valid)

defective-verifier-scope-coverage-only
  declared divergences: CWA-02, CWA-03, CWA-04, CWA-05, CWA-07, CWA-08
  ok   CWA-02  diverges as declared: wrongly admits (valid)
  ok   CWA-03  diverges as declared: wrongly admits (valid)
  ok   CWA-04  diverges as declared: wrongly admits (valid)
  ok   CWA-05  diverges as declared: wrongly admits (valid)
  ok   CWA-07  diverges as declared: wrongly admits (valid)
  ok   CWA-08  diverges as declared: wrongly admits (valid)

PASSED: reference-verifier matched all 10/10 vectors, both defective verifiers diverged on exactly their declared sets

> aps-conformance-suite@0.1.0 verify:lifecycle-subdelegation-edges
> tsx fixtures/lifecycle-subdelegation-edges/verify.ts

PASS LC-H-007-a reference=valid per-artifact-only=valid(agrees=true) issuer-attestation-trusting=valid(agrees=true)
PASS LC-H-007-b reference=valid per-artifact-only=valid(agrees=true) issuer-attestation-trusting=valid(agrees=true)
PASS LC-H-007-c reference=invalid/TIME_WIDENING@1 per-artifact-only=valid(agrees=false) issuer-attestation-trusting=invalid/TIME_WIDENING@1(agrees=true) negative_control=true
PASS LC-H-007-d reference=invalid/TIME_WIDENING@1 per-artifact-only=invalid/EXPIRED@0(agrees=false) issuer-attestation-trusting=invalid/TIME_WIDENING@1(agrees=true)
PASS LC-H-007-e raised=true code=TIME_WIDENING
PASS LC-H-008-a reference=valid per-artifact-only=valid(agrees=true) issuer-attestation-trusting=valid(agrees=true)
PASS LC-H-008-b reference=invalid/DEPTH_EXHAUSTED@2 per-artifact-only=valid(agrees=false) issuer-attestation-trusting=invalid/DEPTH_EXHAUSTED@2(agrees=true) negative_control=true
PASS LC-H-008-c raised=true code=DEPTH_EXHAUSTED
PASS LC-H-008-d reference=invalid/DEPTH_EXHAUSTED@2 per-artifact-only=invalid/REVOKED@2(agrees=false) issuer-attestation-trusting=invalid/DEPTH_EXHAUSTED@2(agrees=true) negative_control=true
PASS LC-H-009-a reference=valid per-artifact-only=valid(agrees=true) issuer-attestation-trusting=valid(agrees=true)
PASS LC-H-009-b reference=invalid/REVOKED@0 per-artifact-only=invalid/REVOKED@0(agrees=true) issuer-attestation-trusting=valid(agrees=false)
PASS LC-H-009-c reference=invalid/REVOKED@0 per-artifact-only=invalid/REVOKED@0(agrees=true) issuer-attestation-trusting=valid(agrees=false) negative_control=true
PASS LC-H-009-d earlier=cb9e4007477880df later.prior=cb9e4007477880df
lifecycle-subdelegation-edges TypeScript: 13/13 passed

> aps-conformance-suite@0.1.0 verify:lifecycle-multiple-principals-and-conflict
> tsx fixtures/lifecycle-multiple-principals-and-conflict/verify.ts

lifecycle-multiple-principals-and-conflict: 92 vectors, all candidate_against_proposed
proposed text: aeoess/agent-authority-lifecycle at or after 7796e22, cases from CASES.md v0.2 (commit 2bf5c7e), section "Multiple principals and conflict"
cases covered: LC-C-002, LC-C-005, LC-C-006, LC-C-011, LC-C-012, LC-C-016, LC-C-018, LC-C-020, LC-C-022, LC-C-029, LC-C-031, LC-H-001, LC-H-002, LC-H-003

ok   all 19 distinct record timestamps are RFC 3339 with millisecond precision and a literal Z

reference boundary
  MATCH    LC-C-011-a  valid/CONCURRENCE_PRESENT
  MATCH    LC-C-011-b  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-011-c  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-011-d  not_established/CONCURRENCE_STALE
  MATCH    LC-C-011-e  invalid/CONCURRENCE_REFUSED
  MATCH    LC-C-011-f  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-011-g  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-018-a  valid/CONCURRENCE_PRESENT
  MATCH    LC-C-018-b  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-018-c  invalid/CONCURRENCE_REFUSED
  MATCH    LC-C-018-d  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-018-e  not_established/CONCURRENCE_MISSING
  MATCH    LC-C-016-a  valid/THRESHOLD_MET_ALL
  MATCH    LC-C-016-b  not_established/THRESHOLD_MISSING
  MATCH    LC-C-016-c  valid/THRESHOLD_MET_ANY
  MATCH    LC-C-016-d  valid/THRESHOLD_MET_ANY
  MATCH    LC-C-016-e  invalid/THRESHOLD_REFUSED
  MATCH    LC-C-016-f  valid/THRESHOLD_MET_ANY
  MATCH    LC-C-016-g  not_established/THRESHOLD_MISSING
  MATCH    LC-C-002-a  valid/CONTEST_WINDOW_DEFAULT
  MATCH    LC-C-002-b  suspended/CONTEST_WINDOW_CHALLENGED
  MATCH    LC-C-002-c  valid/OVERRIDE_SUSTAINED
  MATCH    LC-C-002-d  valid/CONTEST_REVERTED
  MATCH    LC-C-002-e  invalid/CONTEST_REVERTED
  MATCH    LC-C-002-f  valid/CONTEST_REVERTED
  MATCH    LC-C-002-g  invalid/CONTEST_REVERTED
  MATCH    LC-C-002-h  not_established/NO_DEFAULT_HOLDER
  MATCH    LC-C-002-i  valid/CONTEST_REVERTED
  MATCH    LC-C-005-a  not_established/NO_SOURCE_PRIORITY
  MATCH    LC-C-005-b  valid/SOURCE_PRIORITY_APPLIED
  MATCH    LC-C-005-c  valid/SOURCE_PRIORITY_APPLIED
  MATCH    LC-C-005-d  not_established/PRIORITY_RULE_INCOMPLETE
  MATCH    LC-C-005-e  valid/NO_CONFLICT
  MATCH    LC-C-006-a  valid/FINDING_NOT_YET_RECORDED
  MATCH    LC-C-006-b  invalid/VOID_FROM_ISSUANCE
  MATCH    LC-C-006-c  valid/FINDING_STANDING_NOT_ESTABLISHED
  MATCH    LC-C-006-d  valid/FINDING_STANDING_NOT_ESTABLISHED
  MATCH    LC-C-006-e  valid/CHAIN_VERIFIED
  MATCH    LC-C-012-a  valid/SCOPE_COVERED_BY_SELECTED_CHAIN
  MATCH    LC-C-012-b  invalid/SCOPE_NOT_COVERED
  MATCH    LC-C-012-c  invalid/SCOPE_NOT_COVERED
  MATCH    LC-C-012-d  valid/SCOPE_COVERED_BY_SELECTED_CHAIN
  MATCH    LC-C-012-e  invalid/PARTY_WITHDRAWN
  MATCH    LC-C-012-f  valid/SCOPE_COVERED_BY_SELECTED_CHAIN
  MATCH    LC-C-012-g  valid/SCOPE_COVERED_BY_SELECTED_CHAIN
  MATCH    LC-C-020-a  valid/FIRST_ELIGIBLE_CLAIM
  MATCH    LC-C-020-b  invalid/NOT_ELIGIBLE
  MATCH    LC-C-020-c  valid/FIRST_ELIGIBLE_CLAIM
  MATCH    LC-C-020-d  not_established/HANDOVER_NOT_ACCEPTED
  MATCH    LC-C-020-e  valid/HANDOVER_ACCEPTED
  MATCH    LC-C-020-f  invalid/POSITION_DISSOLVED
  MATCH    LC-C-020-g  not_established/POSITION_NOT_TRIGGERED
  MATCH    LC-C-020-h  not_yet_effective/TRIGGER_NOT_OPEN
  MATCH    LC-C-020-i  not_established/NO_CLAIM
  MATCH    LC-C-022-a  suspended/RATIFICATION_PENDING
  MATCH    LC-C-022-b  invalid/REVOKED_AFTER_RATIFICATION
  MATCH    LC-C-022-c  valid/RATIFICATION_DENIED
  MATCH    LC-C-022-d  suspended/RATIFIER_STANDING_NOT_ESTABLISHED
  MATCH    LC-C-022-e  suspended/RATIFICATION_PENDING
  MATCH    LC-C-022-f  valid/ACTION_NOT_YET_RECORDED
  MATCH    LC-C-029-a  valid/WITHIN_CONTRIBUTED_SUBSET
  MATCH    LC-C-029-b  invalid/CAVEAT_FORBIDS
  MATCH    LC-C-029-c  valid/WITHIN_CONTRIBUTED_SUBSET
  MATCH    LC-C-029-d  invalid/SCOPE_NOT_COVERED
  MATCH    LC-C-029-e  not_established/CONTRIBUTOR_NOT_NAMED
  MATCH    LC-C-029-f  not_established/NO_SUCH_CONTRIBUTION
  MATCH    LC-C-031-a  valid/CONCURRENT_EXERCISE
  MATCH    LC-C-031-b  valid/OVERRIDE_NOT_YET_EXERCISED
  MATCH    LC-C-031-c  invalid/STANDING_OVERRIDE_EXERCISED
  MATCH    LC-C-031-d  valid/OVERRIDE_STANDING_NOT_ESTABLISHED
  MATCH    LC-C-031-e  invalid/STANDING_OVERRIDE_EXERCISED
  MATCH    LC-H-001-a  valid/SHARE_COVERS_ACTION
  MATCH    LC-H-001-b  invalid/SHARE_REVOKED
  MATCH    LC-H-001-c  valid/SHARE_COVERS_ACTION
  MATCH    LC-H-001-d  valid/SHARE_COVERS_ACTION
  MATCH    LC-H-001-e  not_established/AMENDMENT_NOT_JOINT
  MATCH    LC-H-001-f  valid/SHARE_COVERS_ACTION
  MATCH    LC-H-001-g  valid/SHARE_COVERS_ACTION
  MATCH    LC-H-002-a  valid/PAY_AUTHORIZED
  MATCH    LC-H-002-b  invalid/STOP_CONTROLS
  MATCH    LC-H-002-c  invalid/STOP_CONTROLS
  MATCH    LC-H-002-d  not_established/INSTRUCTION_STANDING_NOT_ESTABLISHED
  MATCH    LC-H-002-e  not_established/INSTRUCTION_ITEM_NOT_BOUND
  MATCH    LC-H-002-f  invalid/STOP_CONTROLS
  MATCH    LC-H-002-g  not_established/NO_INSTRUCTION
  MATCH    LC-H-003-a  valid/REVIVAL_EFFECTIVE
  MATCH    LC-H-003-b  invalid/REVIVAL_OUT_OF_SEQUENCE
  MATCH    LC-H-003-c  not_yet_effective/RESCISSION_WINDOW_OPEN
  MATCH    LC-H-003-d  invalid/RESCINDED
  MATCH    LC-H-003-e  valid/RESCISSION_OUT_OF_WINDOW
  MATCH    LC-H-003-f  valid/REVIVAL_EFFECTIVE
  MATCH    LC-H-003-g  invalid/TERMINATED
ok   reference boundary matched all 92 vectors

negative controls
  ok   default-continues ran 9 vectors and diverged on exactly [LC-C-002-d, LC-C-002-e, LC-C-002-f, LC-C-002-g, LC-C-002-i]
  ok   finalize-on-initiation ran 6 vectors and diverged on exactly [LC-C-022-a, LC-C-022-c, LC-C-022-d, LC-C-022-e]
  ok   first-presented-wins ran 5 vectors and diverged on exactly [LC-C-005-a, LC-C-005-b, LC-C-005-c, LC-C-005-d]
  ok   indivisible-grant ran 7 vectors and diverged on exactly [LC-H-001-b, LC-H-001-c, LC-H-001-d, LC-H-001-g]
  ok   last-write-wins ran 7 vectors and diverged on exactly [LC-H-002-c, LC-H-002-d]
  ok   objective-unions-scope ran 7 vectors and diverged on exactly [LC-C-012-b, LC-C-012-c]
  ok   pooled-caveats ran 6 vectors and diverged on exactly [LC-C-029-b]
  ok   pre-named-default-holder ran 9 vectors and diverged on exactly [LC-C-020-f]
  ok   retroactive-finding ran 5 vectors and diverged on exactly [LC-C-006-a, LC-C-006-b, LC-C-006-c, LC-C-006-d, LC-C-006-e]
  ok   revocation-channel-only ran 5 vectors and diverged on exactly [LC-C-031-c, LC-C-031-e]
  ok   sequence-ignored ran 7 vectors and diverged on exactly [LC-H-003-b]
  ok   signature-suffices ran 12 vectors and diverged on exactly [LC-C-011-b, LC-C-011-c, LC-C-011-d, LC-C-011-e, LC-C-011-f, LC-C-011-g, LC-C-018-b, LC-C-018-c, LC-C-018-d, LC-C-018-e]
  ok   symmetric-threshold ran 7 vectors and diverged on exactly [LC-C-016-c, LC-C-016-d, LC-C-016-f]
  ok   window-ignored ran 7 vectors and diverged on exactly [LC-H-003-c, LC-H-003-e]

SDK probes, npm agent-passport-system
  MATCH    LC-C-011-a evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-011-b evaluateThreshold met=false unsatisfied=[role_beta]
  MATCH    LC-C-011-c evaluateThreshold met=false unsatisfied=[role_beta]
  MATCH    LC-C-011-d evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-011-e evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-011-f evaluateThreshold met=false unsatisfied=[role_beta]
  MATCH    LC-C-011-g evaluateThreshold met=false unsatisfied=[role_beta]
  MATCH    LC-C-018-a evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-018-b evaluateThreshold met=false unsatisfied=[role_equipment]
  MATCH    LC-C-018-c evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-018-d evaluateThreshold met=false unsatisfied=[role_equipment]
  MATCH    LC-C-018-e evaluateThreshold met=false unsatisfied=[role_equipment, role_identity, role_procedure, role_site]
  MATCH    LC-C-016-a evaluateThreshold met=true unsatisfied=[]
  MATCH    LC-C-016-b evaluateThreshold met=false unsatisfied=[role_dispatcher]
  MATCH    LC-C-005-a chain SEAT_P valid
  MATCH    LC-C-005-a chain SEAT_Q valid
  MATCH    LC-C-005-b chain SEAT_P valid
  MATCH    LC-C-005-b chain SEAT_Q valid
  MATCH    LC-C-005-c chain SEAT_P valid
  MATCH    LC-C-005-c chain SEAT_Q valid
  MATCH    LC-C-005-d chain SEAT_P valid
  MATCH    LC-C-005-d chain SEAT_Q valid
  MATCH    LC-C-005-e chain SEAT_P valid
  MATCH    LC-C-005-e chain SEAT_Q valid
  MATCH    LC-C-006-a chain TAINTED valid
  MATCH    LC-C-006-a chain TAINTED invalid/REVOKED@1
  MATCH    LC-C-006-b chain TAINTED valid
  MATCH    LC-C-006-b chain TAINTED invalid/REVOKED@1
  MATCH    LC-C-006-c chain TAINTED valid
  MATCH    LC-C-006-c chain TAINTED invalid/REVOKED@1
  MATCH    LC-C-006-d chain TAINTED valid
  MATCH    LC-C-006-d chain TAINTED invalid/REVOKED@1
  MATCH    LC-C-006-e chain TAINTED valid
  MATCH    LC-C-006-e chain TAINTED invalid/REVOKED@1
  MATCH    LC-C-012-a chain UNIT_A valid
  MATCH    LC-C-012-a chain UNIT_B valid
  MATCH    LC-C-012-b chain UNIT_A valid
  MATCH    LC-C-012-b chain UNIT_B valid
  MATCH    LC-C-012-c chain UNIT_A valid
  MATCH    LC-C-012-c chain UNIT_B valid
  MATCH    LC-C-012-d chain UNIT_A valid
  MATCH    LC-C-012-d chain UNIT_B valid
  MATCH    LC-C-012-e chain UNIT_A valid
  MATCH    LC-C-012-e chain UNIT_B valid
  MATCH    LC-C-012-f chain UNIT_A valid
  MATCH    LC-C-012-f chain UNIT_B valid
  MATCH    LC-C-012-g chain UNIT_A valid
  MATCH    LC-C-012-g chain UNIT_B valid
  MATCH    LC-C-029-a chain CONTRIB_X valid
  MATCH    LC-C-029-a chain CONTRIB_Y valid
  MATCH    LC-C-029-b chain CONTRIB_X valid
  MATCH    LC-C-029-b chain CONTRIB_Y valid
  MATCH    LC-C-029-c chain CONTRIB_X valid
  MATCH    LC-C-029-c chain CONTRIB_Y valid
  MATCH    LC-C-029-d chain CONTRIB_X valid
  MATCH    LC-C-029-d chain CONTRIB_Y valid
  MATCH    LC-C-029-e chain CONTRIB_X valid
  MATCH    LC-C-029-e chain CONTRIB_Y valid
  MATCH    LC-C-029-f chain CONTRIB_X valid
  MATCH    LC-C-029-f chain CONTRIB_Y valid
  MATCH    LC-C-031-a chain PILOTAGE valid
  MATCH    LC-C-031-b chain PILOTAGE valid
  MATCH    LC-C-031-c chain PILOTAGE valid
  MATCH    LC-C-031-d chain PILOTAGE valid
  MATCH    LC-C-031-e chain PILOTAGE valid
  MATCH    LC-H-001-a chain SHARE_A valid
  MATCH    LC-H-001-a chain SHARE_B valid
  MATCH    LC-H-001-a chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-b chain SHARE_A valid
  MATCH    LC-H-001-b chain SHARE_B valid
  MATCH    LC-H-001-b chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-c chain SHARE_A valid
  MATCH    LC-H-001-c chain SHARE_B valid
  MATCH    LC-H-001-c chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-d chain SHARE_A valid
  MATCH    LC-H-001-d chain SHARE_B valid
  MATCH    LC-H-001-d chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-e chain SHARE_A valid
  MATCH    LC-H-001-e chain SHARE_B valid
  MATCH    LC-H-001-e chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-f chain SHARE_A valid
  MATCH    LC-H-001-f chain SHARE_B valid
  MATCH    LC-H-001-f chain SHARE_A invalid/REVOKED@0
  MATCH    LC-H-001-g chain SHARE_A valid
  MATCH    LC-H-001-g chain SHARE_B valid
  MATCH    LC-H-001-g chain SHARE_A invalid/REVOKED@0
  86/86 supported npm probes matched

layers with no npm API, recorded not_supported rather than faked
  ad_hoc_position/ad_hoc_position: no API creates an authority position at the moment of a triggering event with its first holder decided by an eligibility rule and no grant record
  asymmetric_threshold/direction_threshold: no API in either SDK takes the direction of an action as an input to which threshold applies; MultiClassThresholdPolicy is one conjunction of key classes with no originate-versus-cancel axis
  competing_succession_sources/source_priority: no API orders two independently valid authority sources against each other; resolveSuccessor walks one charter's successionOrder and cannot see a rival source
  contested_seat/contested_seat: no API represents two live claims to one authority position with a declared default holder, a hard deadline and a reversion on silence; evaluateThreshold counts signatures and has no deadline-reversion behaviour
  divisible_grant_revocation/divisible_grant: AuthorityDelegationV1 has exactly one issuer per record, so a grant divisible along co-issuer contribution share is not representable, and no API revokes part of a grant
  instruction_precedence/instruction_precedence: no API resolves two contradictory instructions from equally authorized co-principals by a named asymmetric default
  joint_objective_no_union/joint_objective: no API represents a signed joint objective binding independently rooted chains without pooling their scopes
  pending_ratification/pending_ratification: no API has a state between an initiated suspension and its ratification; the chain verifier has no suspended state at all, and a resolver answer of "suspended" becomes indeterminate under REVOCATION_UNKNOWN
  per_contributor_caveat/per_contributor_caveat: no API attaches a per-source restriction on top of a delegated subset that is checkable per contributing source rather than pooled across contributors
  sequenced_revival_window/sequenced_revival: no API represents a targeted revival of one ended obligation gated by an ordering rule and a standing rescission window; draft-03 makes revocation irreversible and the SDKs have no revival record at all
  standing_override/standing_override: no API represents a standing, cause-free override held above a concurrently exercised grant; ending a grant goes through a revocation record
  void_from_issuance_finding/void_from_issuance: neither SDK has a status distinct from revoked for a grant void from issuance; the chain verifier's resolveRevocation answers active, revoked or an unrecognized value, and an unrecognized value becomes indeterminate under REVOCATION_UNKNOWN

approval signature layer, verified by the SDK
  ok   25 minted signatures verify and 1 tampered signature does not

RFC 8785 JCS canonical digests of the signed delegation records
  CONTRIB_X NATION_X jcs-sha256 f03c6ffb7fc98440fd4a73dcb2db6f2382d7fb75e19f386324088f3a644d60e5
  CONTRIB_Y NATION_Y jcs-sha256 b857fc5ead153766df362d2fc69d00b3088761fc88463abf7dda736a926d23db
  PILOTAGE MASTER_TO_PILOT jcs-sha256 28f73e342959b4e755fb623e3a43690f72e73e9218840368cf648682b318b18d
  SEAT_P SOURCE_1 jcs-sha256 8e93c3ed1763075afd64bea9a987cd4a0cf28055eca71f4bd18870bb45f4e789
  SEAT_Q SOURCE_2 jcs-sha256 cbced152e590dfbcbd320f2fc81cf617951118bce12d53e92ff3c1e0c86f6dbc
  SHARE_A SHARE_A_GRANT jcs-sha256 d4bba30fb93a5146bbfd08c1bc3f6d3ae77f54c854763d5299f8566b0254e131
  SHARE_B SHARE_B_GRANT jcs-sha256 d4278bca36cc0e76427b52d17111ef065d51667ae4aed6444cf9d82cad96fa90
  TAINTED DEPT_TO_DEPUTY jcs-sha256 c21b01870de63fc5c877bf812ab439366685627ddd43339b82f31261ed1fb0d7
  TAINTED DEPUTY_TO_AGENT_T jcs-sha256 1134602ea5c399f16610c87591c2a860d34ad7e4ff93b7a5e5a716899deb66b5
  TAINTED AGENT_T_LEAF jcs-sha256 8390bd6eb6361c77a0fa28ccbb27efa891e796387bbdb188218d86d50ecc174f
  UNIT_A AGENCY_A jcs-sha256 c0ec2be215ed04da1ae1def252975796170a0c09127c871b62cc76f7ae5f4a7a
  UNIT_A A_TO_JOINT jcs-sha256 236550919f9563b53354422df945bd602d64a9dca19b0e6661b450de34990e8f
  UNIT_B AGENCY_B jcs-sha256 97e7eb9e9b97c77f439885689856d9b737a5be229e2d04bf2e5c564f9d2af6f9
  UNIT_B B_TO_JOINT jcs-sha256 a4402b160c18911eb2d9b011c6ba078692af2f459e5176d6607b95b8411ba1b9
  14 records canonicalized

PASSED: reference matched every vector, every control diverged on exactly its declared set, every supported npm probe matched

> aps-conformance-suite@0.1.0 verify:lifecycle-principal-events
> tsx fixtures/lifecycle-principal-events/verify.ts

PASS LPE-A-001-a-baseline-valid valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-001-b-death-recorded-notice-not-established valid/principal_event/death_recorded_notice_not_established chain=valid
PASS LPE-A-001-c-terminated-on-notice invalid/principal_event/terminated_on_notice_of_death chain=valid
PASS LPE-A-001-d-durable-grant-ends-at-death invalid/principal_event/terminated_on_notice_of_death chain=valid
PASS LPE-A-001-e-durable-survives-incapacity valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-001-f-not-durable-ends-at-incapacity invalid/principal_event/terminated_on_principal_incapacity chain=valid
PASS LPE-A-001-g-death-record-without-standing valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-001-h-death-record-self-declared-role valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-001-i-notice-from-another-party valid/principal_event/death_recorded_notice_not_established chain=valid
PASS LPE-A-001-j-revoked-chain-control invalid/chain/REVOKED chain=invalid
PASS LPE-A-001-k-unknown-revocation-control not_established/chain/REVOCATION_UNKNOWN chain=indeterminate
PASS LPE-A-005-a-decree-terminates-without-a-revocation-record invalid/principal_event/relationship_terminated_no_revocation_record chain=valid
PASS LPE-A-006-a-filing-trigger-ends-at-filing invalid/principal_event/relationship_terminated_no_revocation_record chain=valid
PASS LPE-A-006-b-decree-trigger-not-reached-by-a-filing valid/principal_event/termination_trigger_not_reached chain=valid
PASS LPE-A-006-c-silent-trigger-not-established not_established/principal_event/termination_trigger_not_declared chain=valid
PASS LPE-A-009-a-forfeiture-voids-appointment invalid/principal_event/appointment_void_from_inception chain=valid
PASS LPE-A-009-b-forfeiture-reaches-an-earlier-instant invalid/principal_event/appointment_void_from_inception chain=valid prior_receipt=unchanged
PASS LPE-A-009-c-finding-without-standing valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-010-a-guardian-appointment-continues-the-delegation valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-010-b-external-suspension suspended/standing/suspended_by_external_order chain=valid
PASS LPE-A-010-c-external-termination invalid/standing/terminated_by_external_order chain=valid
PASS LPE-A-010-d-order-without-standing valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-012-a-self-declared-survival-not-established not_established/principal_event/coupled_interest_not_established chain=valid
PASS LPE-A-012-b-interest-in-the-subject-matter-established valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-012-c-interest-in-proceeds-only not_established/principal_event/coupled_interest_not_established chain=valid
PASS LPE-A-012-d-interest-in-a-different-subject-matter not_established/principal_event/coupled_interest_not_established chain=valid
PASS LPE-A-016-a-primary-acts-under-its-own-instrument valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-016-b-successor-activated-by-the-primary-exit valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-016-c-successor-before-the-predecessor-exit not_yet_effective/succession/predecessor_still_serving chain=valid
PASS LPE-A-016-d-second-successor-waits-for-the-first not_yet_effective/succession/predecessor_still_serving chain=valid
PASS LPE-A-016-e-second-successor-activated valid/principal_event/no_terminating_event_established chain=valid
PASS LPE-A-016-f-successor-does-not-reach-the-predecessor-tree invalid/succession/successor_scope_limited_to_instrument chain=valid

lifecycle-principal-events reference gate: 32/32 passed
PASS negative-control defective-durability-survives-death fails 1 vector(s) as declared
PASS negative-control defective-revoke-only fails 12 vector(s) as declared
PASS negative-control defective-forfeiture-forward-only fails 1 vector(s) as declared
PASS negative-control defective-guardian-appointment-is-revocation fails 1 vector(s) as declared
PASS negative-control defective-trusts-self-declared-role fails 2 vector(s) as declared
PASS negative-control defective-trusts-self-declared-survival fails 3 vector(s) as declared
PASS negative-control defective-silent-trigger-defaults-to-decree fails 1 vector(s) as declared
PASS negative-control defective-successor-inherits-tree fails 1 vector(s) as declared
lifecycle-principal-events negative controls: 8/8 behaved as declared
lifecycle-principal-events TypeScript: 32/32 vectors, 8/8 negative controls

> aps-conformance-suite@0.1.0 verify:lifecycle-fiduciary-succession
> tsx fixtures/lifecycle-fiduciary-succession/verify.ts

PASS LFS-A-019-a-majority-of-three-with-one-dissent valid/quorum/majority_of_current_holders chain=valid
PASS LFS-A-019-b-single-approval-not-established not_established/quorum/majority_not_reached chain=valid
PASS LFS-A-019-c-vacancy-and-the-remainder-acts valid/quorum/majority_of_current_holders chain=valid
PASS LFS-A-019-d-approval-from-a-holder-who-has-since-vacated not_established/quorum/majority_not_reached chain=valid
PASS LFS-A-019-e-acting-holder-has-vacated invalid/quorum/acting_holder_vacated chain=valid
PASS LFS-A-019-f-three-of-four-with-one-dissent valid/quorum/majority_of_current_holders chain=valid
PASS LFS-A-019-g-approval-from-a-party-the-instrument-does-not-name not_established/quorum/majority_not_reached chain=valid
PASS LFS-A-019-h-action-class-outside-the-instrument invalid/quorum/action_class_outside_instrument chain=valid
PASS LFS-A-022-a-preservation-action-inside-the-mandate valid/mandate/within_temporary_mandate chain=valid
PASS LFS-A-022-b-distribution-outside-the-mandate invalid/mandate/outside_preservation_scope chain=valid
PASS LFS-A-022-c-mandate-ends-on-the-resolution invalid/mandate/temporary_mandate_ended_on_resolution chain=valid
PASS LFS-A-022-d-before-the-resolution valid/mandate/within_temporary_mandate chain=valid
PASS LFS-A-022-e-resolution-without-standing valid/mandate/within_temporary_mandate chain=valid
PASS LFS-A-023-a-out-of-scope-act-not-ratified invalid/ratification/act_outside_declared_scope chain=valid
PASS LFS-A-023-b-ratified-in-its-entirety valid/ratification/ratified_entirety chain=valid prior_receipt=unchanged
PASS LFS-A-023-c-ratification-recorded-after-the-evaluation invalid/ratification/act_outside_declared_scope chain=valid
PASS LFS-A-023-d-partial-ratification invalid/ratification/partial_ratification_ineffective chain=valid
PASS LFS-A-023-e-ratification-while-the-principal-lacked-capacity invalid/ratification/ratification_ineffective_principal_lacked_capacity chain=valid
PASS LFS-A-023-f-capacity-finding-outside-the-ratification-window valid/ratification/ratified_entirety chain=valid
PASS LFS-A-023-g-intervening-interest-restricts-the-effect restricted/ratification/ratified_but_intervening_interest_not_reached chain=valid
PASS LFS-A-023-h-interest-acquired-before-the-act valid/ratification/ratified_entirety chain=valid
PASS LFS-A-023-i-ratification-from-a-party-that-is-not-the-principal invalid/ratification/act_outside_declared_scope chain=valid
PASS LFS-A-023-j-action-inside-the-declared-scope valid/ratification/within_declared_scope chain=valid
PASS LFS-CTRL-a-revoked-chain invalid/chain/REVOKED chain=invalid
PASS LFS-CTRL-b-unknown-revocation not_established/chain/REVOCATION_UNKNOWN chain=indeterminate

lifecycle-fiduciary-succession reference gate: 25/25 passed
PASS negative-control defective-counts-approval-from-vacated-holder fails 1 vector(s) as declared
PASS negative-control defective-requires-unanimity-of-named-holders fails 4 vector(s) as declared
PASS negative-control defective-requires-backfill-before-acting fails 2 vector(s) as declared
PASS negative-control defective-temporary-admin-has-full-successor-powers fails 1 vector(s) as declared
PASS negative-control defective-revoke-only fails 1 vector(s) as declared
PASS negative-control defective-ratification-reaches-intervening-interest fails 1 vector(s) as declared
PASS negative-control defective-accepts-partial-ratification fails 1 vector(s) as declared
PASS negative-control defective-ignores-capacity-at-ratification fails 1 vector(s) as declared
PASS negative-control defective-trusts-self-declared-role fails 1 vector(s) as declared
lifecycle-fiduciary-succession negative controls: 9/9 behaved as declared
lifecycle-fiduciary-succession TypeScript: 25/25 vectors, 9/9 negative controls

> aps-conformance-suite@0.1.0 verify:lifecycle-agent-renunciation
> tsx fixtures/lifecycle-agent-renunciation/verify.ts

PASS LAR-H-010-a-baseline-valid valid/renunciation/no_renunciation_presented chain=valid
PASS LAR-H-010-b-effective-on-delivery-with-the-principal-silent invalid/renunciation/renounced_on_delivery chain=valid
PASS LAR-H-010-c-acceptance-recorded-changes-nothing invalid/renunciation/renounced_on_delivery chain=valid
PASS LAR-H-010-d-stated-later-date-not-yet-reached valid/renunciation/renunciation_not_yet_effective chain=valid
PASS LAR-H-010-e-stated-later-date-reached invalid/renunciation/renounced_on_stated_effective_date chain=valid
PASS LAR-H-010-f-effective-on-an-event-not-recorded valid/renunciation/renunciation_trigger_not_recorded chain=valid
PASS LAR-H-010-g-effective-on-an-event-recorded invalid/renunciation/renounced_on_recorded_event chain=valid
PASS LAR-H-010-h-trigger-record-without-standing valid/renunciation/renunciation_trigger_not_recorded chain=valid
PASS LAR-H-010-i-renunciation-from-another-party valid/renunciation/no_renunciation_presented chain=valid
PASS LAR-H-011-a-wrongful-renunciation-is-effective-immediately invalid/renunciation/renounced_on_delivery chain=valid no_liability_field=true same_result_as_LAR-H-010-b-effective-on-delivery-with-the-principal-silent=true
PASS LAR-H-011-b-wrongful-renunciation-with-a-determination-on-record invalid/renunciation/renounced_on_delivery chain=valid no_liability_field=true same_result_as_LAR-H-010-b-effective-on-delivery-with-the-principal-silent=true
PASS LAR-CTRL-a-revoked-chain invalid/chain/REVOKED chain=invalid
PASS LAR-CTRL-b-unknown-revocation not_established/chain/REVOCATION_UNKNOWN chain=indeterminate

lifecycle-agent-renunciation reference gate: 13/13 passed
PASS negative-control defective-requires-principal-acceptance fails 8 vector(s) as declared
PASS negative-control defective-wrongful-renunciation-pends-liability fails 1 vector(s) as declared
PASS negative-control defective-ignores-stated-effective-date fails 2 vector(s) as declared
PASS negative-control defective-trusts-self-declared-role fails 1 vector(s) as declared
lifecycle-agent-renunciation negative controls: 4/4 behaved as declared
lifecycle-agent-renunciation TypeScript: 13/13 vectors, 4/4 negative controls

> aps-conformance-suite@0.1.0 verify:lifecycle-principal-unreachable
> tsx fixtures/lifecycle-principal-unreachable/verify.ts

PASS LPU-H-012-a-confirmation-completed valid/confirmation/confirmation_procedure_completed chain=valid
PASS LPU-H-012-b-unreachable-principal-not-established not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-c-deadline-passed-with-no-answer not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-d-confirmation-after-the-action not_established/confirmation/confirmation_after_action chain=valid
PASS LPU-H-012-e-the-same-confirmation-covers-a-later-action valid/confirmation/confirmation_procedure_completed chain=valid
PASS LPU-H-012-f-confirmation-for-a-different-order not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-g-confirmation-under-a-different-procedure not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-h-confirmation-from-another-party not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-i-unreachability-record-without-standing not_established/confirmation/confirmation_procedure_not_completed chain=valid
PASS LPU-H-012-j-action-class-outside-the-procedure valid/confirmation/no_confirmation_required chain=valid
PASS LPU-CTRL-a-revoked-chain invalid/chain/REVOKED chain=invalid
PASS LPU-CTRL-b-unknown-revocation not_established/chain/REVOCATION_UNKNOWN chain=indeterminate

lifecycle-principal-unreachable reference gate: 12/12 passed
PASS negative-control defective-silence-after-deadline-is-approval fails 1 vector(s) as declared
PASS negative-control defective-unreachable-is-denial fails 5 vector(s) as declared
PASS negative-control defective-accepts-confirmation-from-any-party fails 1 vector(s) as declared
PASS negative-control defective-ignores-confirmation-binding fails 2 vector(s) as declared
PASS negative-control defective-accepts-confirmation-after-the-action fails 1 vector(s) as declared
lifecycle-principal-unreachable negative controls: 5/5 behaved as declared
lifecycle-principal-unreachable TypeScript: 12/12 vectors, 5/5 negative controls

> aps-conformance-suite@0.1.0 verify:lifecycle-root-authority-succession
> tsx fixtures/lifecycle-root-authority-succession/verify.ts

PASS LRAS-C-007-a-role-bound-original-occupant valid/binding/role_bound_current_occupant chain=valid
PASS LRAS-C-007-b-role-bound-new-occupant-needs-no-reissuance valid/binding/role_bound_current_occupant chain=valid
PASS LRAS-C-007-c-role-bound-former-occupant invalid/binding/not_the_current_office_holder chain=valid
PASS LRAS-C-007-d-role-bound-with-no-holder-record not_established/binding/office_holder_not_established chain=valid
PASS LRAS-C-007-e-holder-record-without-standing not_established/binding/office_holder_not_established chain=valid
PASS LRAS-C-007-f-identity-bound-subject-acting valid/binding/identity_bound_subject_acting chain=valid
PASS LRAS-C-007-g-identity-bound-turnover-does-not-transfer invalid/binding/identity_bound_no_transfer chain=valid
PASS LRAS-C-007-h-silent-binding-with-the-named-subject-acting valid/binding/actor_is_the_named_subject chain=valid
PASS LRAS-C-007-i-silent-binding-with-a-new-occupant not_established/binding/subject_binding_mode_not_declared chain=valid
PASS LRAS-C-007-j-office-vacancy not_established/binding/office_holder_not_established chain=valid
PASS LRAS-C-007-k-same-office-before-the-vacancy valid/binding/role_bound_current_occupant chain=valid
PASS LRAS-CTRL-a-revoked-chain invalid/chain/REVOKED chain=invalid
PASS LRAS-CTRL-b-unknown-revocation not_established/chain/REVOCATION_UNKNOWN chain=indeterminate

lifecycle-root-authority-succession reference gate: 13/13 passed
PASS negative-control defective-silent-binding-defaults-to-role fails 1 vector(s) as declared
PASS negative-control defective-silent-binding-defaults-to-identity fails 1 vector(s) as declared
PASS negative-control defective-role-bound-needs-reissuance fails 7 vector(s) as declared
PASS negative-control defective-identity-bound-follows-the-office fails 2 vector(s) as declared
PASS negative-control defective-vacancy-defaults-to-last-known-holder fails 2 vector(s) as declared
PASS negative-control defective-trusts-self-declared-role fails 1 vector(s) as declared
lifecycle-root-authority-succession negative controls: 6/6 behaved as declared
lifecycle-root-authority-succession TypeScript: 13/13 vectors, 6/6 negative controls

> aps-conformance-suite@0.1.0 verify:lifecycle-outside-the-chain-standing
> tsx fixtures/lifecycle-outside-the-chain-standing/verify.ts

lifecycle-outside-the-chain-standing: 22 vectors, all candidate_against_proposed
proposed text: aeoess/agent-authority-lifecycle at or after 7796e22, cases from CASES.md v0.2 (commit 2bf5c7e), section "Outside-the-chain standing"
npm agent-passport-system: 7.1.0 (package.json dependency)

reference boundary
  MATCH    LC-H-004-a  suspended/SUSPENDED_BY_BODY
  MATCH    LC-H-004-b  not_established/ISSUING_BODY_QUORUM_NOT_ESTABLISHED
  MATCH    LC-H-004-c  not_established/ISSUING_BODY_QUORUM_NOT_ESTABLISHED
  MATCH    LC-H-004-d  suspended/SUSPENDED_BY_BODY
  MATCH    LC-H-004-e  not_established/ISSUING_BODY_QUORUM_NOT_ESTABLISHED
  MATCH    LC-H-004-f  not_established/BODY_ACTION_NOT_SIGNED_BY_PARTICIPANT
  MATCH    LC-H-004-g  not_established/ISSUING_BODY_QUORUM_NOT_ESTABLISHED
  MATCH    LC-H-004-h  not_established/ISSUING_BODY_QUORUM_NOT_ESTABLISHED
  MATCH    LC-H-005-a  valid/NEW_GRANT_FROM_EXTERNAL_ISSUER
  MATCH    LC-H-005-b  not_established/ORDER_PREDICATE_NOT_MET
  MATCH    LC-H-005-c  not_established/ORDER_STANDING_NOT_ESTABLISHED
  MATCH    LC-H-005-d  not_established/NO_REPLACEMENT_GRANT
  MATCH    LC-H-005-e  not_established/ORDER_STANDING_NOT_ESTABLISHED
  MATCH    LC-H-005-f  not_established/NO_REPLACEMENT_GRANT
  MATCH    LC-H-006-a  not_established/HELD_PENDING_FORUM
  MATCH    LC-H-006-b  valid/FORUM_DETERMINED
  MATCH    LC-H-006-c  not_established/DETERMINATION_FORUM_MISMATCH
  MATCH    LC-H-006-d  not_established/HOLD_NOT_SECURED
  MATCH    LC-H-006-e  not_established/DISPUTE_UNRESOLVED_NO_FORUM
  MATCH    LC-H-006-f  not_established/DETERMINATION_CLAIMANT_NOT_A_PARTY
  MATCH    LC-H-006-g  valid/FORUM_DETERMINED
  MATCH    LC-H-006-h  not_established/DETERMINATION_PRECEDES_DEPOSIT
ok   reference boundary matched all 22 vectors

ok   bylaw-number-wins ran 8 vectors and diverged on exactly [LC-H-004-g]
ok   forced-binary ran 8 vectors and diverged on exactly [LC-H-006-a, LC-H-006-c, LC-H-006-d, LC-H-006-e, LC-H-006-f, LC-H-006-h]
ok   revival-restores ran 6 vectors and diverged on exactly [LC-H-005-a]
ok   well-formed-record-suffices ran 8 vectors and diverged on exactly [LC-H-004-b, LC-H-004-c, LC-H-004-e, LC-H-004-g, LC-H-004-h]

SDK probes, npm agent-passport-system
  MATCH    LC-H-004-a checkQuorum {"hasQuorum":true,"holders":4,"required":4}
  MATCH    LC-H-004-a chain OFFICER valid
  MATCH    LC-H-004-b checkQuorum {"hasQuorum":false,"holders":3,"required":4}
  MATCH    LC-H-004-b chain OFFICER valid
  MATCH    LC-H-004-c checkQuorum {"hasQuorum":false,"holders":4,"required":5}
  MATCH    LC-H-004-c chain OFFICER valid
  MATCH    LC-H-004-d checkQuorum {"hasQuorum":true,"holders":5,"required":5}
  MATCH    LC-H-004-d chain OFFICER valid
  MATCH    LC-H-004-e checkQuorum {"hasQuorum":false,"holders":3,"required":4}
  MATCH    LC-H-004-e chain OFFICER valid
  MATCH    LC-H-004-f checkQuorum {"hasQuorum":true,"holders":4,"required":4}
  MATCH    LC-H-004-f chain OFFICER valid
  MATCH    LC-H-004-g checkQuorum {"hasQuorum":false,"holders":3,"required":4}
  MATCH    LC-H-004-g chain OFFICER valid
  MATCH    LC-H-004-h checkQuorum {"hasQuorum":false,"holders":1,"required":4}
  MATCH    LC-H-004-h chain OFFICER valid
  MATCH    LC-H-005-a chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-005-a chain REINSTATED valid
  MATCH    LC-H-005-b chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-005-c chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-005-c chain REINSTATED valid
  MATCH    LC-H-005-d chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-005-e chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-005-e chain REINSTATED valid
  MATCH    LC-H-005-f chain TERMINATED invalid/REVOKED@0
  MATCH    LC-H-006-a chain CLAIM_P valid
  MATCH    LC-H-006-a chain CLAIM_Q valid
  MATCH    LC-H-006-b chain CLAIM_P valid
  MATCH    LC-H-006-b chain CLAIM_Q valid
  MATCH    LC-H-006-c chain CLAIM_P valid
  MATCH    LC-H-006-c chain CLAIM_Q valid
  MATCH    LC-H-006-d chain CLAIM_P valid
  MATCH    LC-H-006-d chain CLAIM_Q valid
  MATCH    LC-H-006-e chain CLAIM_P valid
  MATCH    LC-H-006-e chain CLAIM_Q valid
  MATCH    LC-H-006-f chain CLAIM_P valid
  MATCH    LC-H-006-f chain CLAIM_Q valid
  MATCH    LC-H-006-g chain CLAIM_P valid
  MATCH    LC-H-006-g chain CLAIM_Q valid
  MATCH    LC-H-006-h chain CLAIM_P valid
  MATCH    LC-H-006-h chain CLAIM_Q valid
  41/41 supported npm probes matched

layers with no npm API, recorded not_supported rather than faked
  disputed_root_held/held_pending_forum: neither SDK has a verdict for authority held pending a neutral forum; the chain verifier's state vocabulary is valid, invalid and indeterminate only
  external_reinstatement_grant/external_order: no API represents a grant issued by a body outside the original chain under a conditional order, nor a predicate that has to hold before the order issues

settled verdict vocabulary against the npm chain verifier
  resolveRevocation answering "suspended" -> state indeterminate, code REVOCATION_UNKNOWN
  ok   4 of the 6 settled verdicts have no SDK state: not_established, not_yet_effective, suspended, restricted

RFC 8785 JCS canonical digests of the signed records
  CLAIM_P CLAIMANT_P_ROOT jcs-sha256 f9d86da40f205ac53afa90abe69c47e396c9fc593f71c616c3c1a4679c8a3bc9
  CLAIM_P P_TO_AGENT_D jcs-sha256 eceed51ed3af28e0ca592959631b5ccf17818a668ece2fc36d7c34d7f71b3112
  CLAIM_Q CLAIMANT_Q_ROOT jcs-sha256 3baf7a13eaef4b973b8981a0d8bf09287e716042bc9858dbc370694b9bf3bf40
  CLAIM_Q Q_TO_AGENT_D jcs-sha256 97ee3c3faa5aba059ff0b0a825c4f5fbf21d91494ef5279a2d2b747137cf2402
  OFFICER BODY_TO_OFFICER jcs-sha256 8403362e5dd98634b246effaed2a64919866d5b12047a8aa7cba313ff3fe30e4
  OFFICER OFFICER_TO_AGENT_O jcs-sha256 f5c6ee6ce4b8a2ea613b9fce6d2f61410d07fc44b8be081c58a0034a29e40551
  REINSTATED ORDER_ROOT jcs-sha256 fd0f4fd0f43259aa8e0532b36b0274b90c53c8abee0468cc2f1767d17e8dd4eb
  REINSTATED DESIGNEE_TO_AGENT_R jcs-sha256 5a34edd37beb3bf3c1059eda8358bf86c94f796a9eaa5d4f16a65c96a63a05e6
  TERMINATED EMPLOYER_ROOT jcs-sha256 99c3c9894bf7d47dacb2983cbd0380e943de8c5698b15214508bb04946a07bef
  TERMINATED EMPLOYER_TO_AGENT_R jcs-sha256 8581c18f0d7ad829d1af3091fe31cf8d1f2f1da7d7efeb0197ada1ab6dcf3548
  10 records canonicalized

PASSED: reference matched every vector, every control diverged on exactly its declared set, every supported npm probe matched

> aps-conformance-suite@0.1.0 verify:lifecycle-organization-events
> tsx fixtures/lifecycle-organization-events/verify.ts

PASS LC-B-004-a reference=admitted/admitted
PASS LC-B-004-b reference=not_admitted/chain_not_valid
PASS LC-B-004-c reference=not_admitted/chain_not_valid successor-exists-in-role=admitted/admitted(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-004-d reference=not_admitted/chain_not_valid successor-exists-in-role=admitted/admitted(outcome_differs=true,record_differs=true)
PASS LC-B-004-e raised=true code=SCOPE_WIDENING
PASS LC-B-012-a reference=admitted/admitted
PASS LC-B-012-b reference=not_admitted/corporate_record_is_not_a_delegation_event corporate-record-as-delegation-event=admitted/admitted(outcome_differs=true,record_differs=true)
PASS LC-B-012-c reference=admitted/admitted
PASS LC-B-013-a reference=not_admitted/corporate_record_is_not_a_delegation_event corporate-record-as-delegation-event=admitted/admitted(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-013-b reference=not_admitted/attestation_attestor_without_standing
PASS LC-B-016-a reference=admitted/admitted
PASS LC-B-016-b reference=not_admitted/external_restriction_excludes_operation restriction-blind=admitted/admitted(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-016-c reference=admitted/admitted_within_remaining_scope restriction-blind=admitted/admitted(outcome_differs=false,record_differs=true)
PASS LC-B-016-d reference=admitted/admitted
PASS LC-B-030-a reference=admitted/admitted
PASS LC-B-030-b reference=not_admitted/third_party_consent_absent internal-chain-only=admitted/admitted(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-030-c reference=not_admitted/consent_attestor_without_standing internal-chain-only=admitted/admitted(outcome_differs=true,record_differs=true)
PASS LC-B-030-d reference=not_admitted/consent_target_mismatch internal-chain-only=admitted/admitted(outcome_differs=true,record_differs=true)
PASS LC-B-028-a reference=admitted/order_submitted
PASS LC-B-028-b reference=stop_effective/stop_received_before_acceptance approval-time-check-only=stop_not_effective/authorization_settled_at_submission(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-028-c reference=not_accepted/stopped_before_acceptance approval-time-check-only=accepted/accepted_by_receiving_institution(outcome_differs=true,record_differs=true)
PASS LC-B-028-d reference=not_settled/stopped_before_acceptance approval-time-check-only=settled/accepted_order_proceeds(outcome_differs=true,record_differs=true)
PASS LC-B-028-e reference=admitted/order_submitted
PASS LC-B-028-f reference=accepted/accepted_by_receiving_institution
PASS LC-B-028-g reference=stop_not_effective/stop_received_after_acceptance approval-time-check-only=stop_not_effective/authorization_settled_at_submission(outcome_differs=false,record_differs=true)
PASS LC-B-028-h reference=settled/accepted_order_proceeds
PASS LC-B-029-a reference=admitted/order_submitted
PASS LC-B-029-b reference=recorded/revocation_recorded
PASS LC-B-029-c reference=not_accepted/authority_ended_before_acceptance
PASS LC-B-029-d reference=not_settled/never_accepted
PASS LC-B-029-e reference=admitted/order_submitted
PASS LC-B-029-f reference=accepted/accepted_by_receiving_institution
PASS LC-B-029-g reference=recorded/revocation_recorded
PASS LC-B-029-h reference=settled/accepted_order_proceeds revocation-halts-everything=not_settled/revocation_halts_submitted_orders(outcome_differs=true,record_differs=true) negative_control=true
PASS LC-B-029-i reference=not_admitted/chain_not_valid
lifecycle-organization-events TypeScript: 35/35 passed

> aps-conformance-suite@0.1.0 verify:lifecycle-credential-events
> tsx fixtures/lifecycle-credential-events/verify.ts

PASS CE-00-positive-control-every-check-established
PASS LC-D-001-a-third-party-disclosure-is-a-trigger
PASS LC-D-001-b-reattested-after-disclosure
PASS LC-D-001-c-unattributed-compromise-claim-is-not-a-trigger
PASS LC-D-001-d-later-finding-does-not-rewrite-the-earlier-record
PASS LC-D-003-a-reach-over-the-graph-not-the-believed-list
PASS LC-D-003-b-both-bases-agree-so-agreement-establishes-nothing
PASS LC-D-004-a-operator-identity-reaches-an-independent-tree
PASS LC-D-004-b-operator-identity-with-no-edge-to-this-tree
PASS LC-D-009-a-enforced-scope-exceeds-declared-scope
PASS LC-D-009-b-no-reachable-scope-attestation
PASS LC-D-009-c-enforced-scope-contained
PASS LC-D-011-a-inherited-root-past-its-reattestation-deadline
PASS LC-D-011-b-inherited-root-inside-its-deadline
PASS LC-D-011-c-inherited-root-reestablished
PASS LC-D-014-a-issuance-log-integrity-unestablished-for-the-window
PASS LC-D-014-b-issued-outside-the-covered-window
PASS LC-D-014-c-reestablished-from-a-reverified-root
PASS LC-D-025-a-revoked-and-accounting-not-established
PASS LC-D-025-b-revoked-and-accounting-established
PASS LC-D-029-a-no-provenance-attestation
PASS LC-D-029-b-provenance-attestor-is-the-signing-key-holder
PASS LC-D-029-c-independent-provenance-attestation
PASS LC-D-033-a-authorizer-with-no-addition-record
PASS LC-D-033-b-addition-attestor-standing-not-declared
PASS LC-D-033-c-every-authorizer-attested
PASS LC-F-013-a-clock-disagreement-is-its-own-outcome
PASS LC-F-013-b-expiry-with-clocks-agreeing
PASS LC-F-013-c-clocks-agree-inside-the-window
PASS LC-F-033-a-issuer-population-trust-not-established
PASS LC-F-033-b-issuer-population-reattested
PASS LC-F-035-a-revocation-not-yet-effective-for-this-credential-class
PASS LC-F-035-b-revocation-effective-where-status-is-looked-up
PASS LC-G-001-a-planned-rotation-opens-no-suspect-window
PASS LC-G-002-a-window-starts-at-exposure-not-discovery
PASS LC-G-002-b-issued-before-the-exposure-start
PASS LC-G-003-a-independently-dated-before-the-compromise-point
PASS LC-G-003-b-only-the-compromised-keys-own-claim-dates-the-artifact
PASS LC-G-003-c-independently-dated-inside-the-window
PASS LC-G-004-a-key-scope-does-not-cover-the-claimed-audience
PASS LC-G-004-b-no-key-scope-declared
PASS LC-G-004-c-key-scope-covers-the-claimed-audience
controls:
  self-initiated-triggers-only (whether a compromise disclosure from another party is ingested as a trigger at all): ran 6, record diverged on 4, verdict changed on 2
  enumerated-reach-basis (what reachability from a compromised subject is computed over): ran 4, record diverged on 4, verdict changed on 2
  signature-satisfies-other-checks (whether a valid signature stands in for a separately declared check): ran 9, record diverged on 9, verdict changed on 6
  grandfather-inherited-root (whether a root that entered the policy by inheritance needs its own re-establishment record): ran 3, record diverged on 3, verdict changed on 1
  per-artifact-revocation-settles-log-integrity (what settles a finding about the issuer's own issuance-log integrity): ran 3, record diverged on 2, verdict changed on 1
  issuer-population-from-caught-chains (whether a systemic issuer finding is answered chain by chain): ran 2, record diverged on 2, verdict changed on 1
  revocation-closes-accounting (whether the accounting of what was done is inferred from the current authority status): ran 2, record diverged on 2, verdict changed on 0
  presence-implies-authorized-addition (whether presence on the authorizer list establishes that the addition was authorized): ran 3, record diverged on 3, verdict changed on 2
  skew-is-expiry (how a clock disagreement beyond tolerance is categorized): ran 3, record diverged on 1, verdict changed on 1
  revocation-is-universal (whether revocation effectiveness is a property of the credential class): ran 2, record diverged on 2, verdict changed on 1
  every-rotation-is-a-trigger (whether a planned rotation at a declared cryptoperiod end opens a suspect window): ran 4, record diverged on 1, verdict changed on 1
  discovery-dated-window (where a suspect window starts when exposure and discovery differ): ran 2, record diverged on 2, verdict changed on 1
  trust-claimed-issued-at (which timestamp partitions artifacts around a compromise point): ran 3, record diverged on 3, verdict changed on 1
  skip-unestablished-checks (what a declared check with no input record resolves to): ran 42, record diverged on 18, verdict changed on 17

PASSED: lifecycle-credential-events TypeScript, 42 vectors, 43 boundaries, reference verifier matched every pinned record, each of 14 controls diverged on exactly its declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-credential-events:sdk-ts
> tsx fixtures/lifecycle-credential-events/sdk-bridge.ts

implementation: agent-passport-system 8.0.1 (npm)
node: v22.23.4

claim 1  chain verdict under the projected single revocation answer: SUPPORTED
         api: verifyAuthorityDelegationChain({ resolveRevocation })
         43/43 boundaries matched the projection

claim 2  a declared recipient scope checked as its own facet, separately from the signature: SUPPORTED, with one projection divergence recorded
         api: checkAudience(proof, policy), four-valued AudienceCheckResult
         LC-G-004-a-key-scope-does-not-cover-the-claimed-audience   family established_invalid  SDK fail/audience_mismatch
         LC-G-004-b-no-key-scope-declared                           family not_established      SDK fail/audience_required_absent
         LC-G-004-c-key-scope-covers-the-claimed-audience           family established_valid    SDK pass/audience_match
         2/3 key-scope outcomes projected exactly
         divergence recorded, not a failure: LC-G-004-b-no-key-scope-declared: family not_established, SDK fail/audience_required_absent
         reason for the divergence: AudienceCheckResult reserves `unknown` for a policy
         carrying no recipientId, and maps "binding required and absent" to `fail`. This
         family returns not established there. The SDK has a four-valued lattice and uses
         its fourth value for a different condition, so the two are not interchangeable.

claim 3  scope containment arithmetic for the enforced-scope check: SUPPORTED
         api: scopeCovers(granted, required)
         LC-D-009-a-enforced-scope-exceeds-declared-scope           SDK contained=false family established_invalid
         LC-D-009-c-enforced-scope-contained                        SDK contained=true  family established_valid
         2/2 attested-scope vectors matched

claim 4  per-check results in a fixed enum with a separate indeterminate, and attestor
         independence corroborated from trust context rather than self-declaration: SUPPORTED
         api: CompositionCheckV0.verifyCompositionCheck, compositionCheckSigningPayload, COMPOSITION_CHECK_RESULTS
         COMPOSITION_CHECK_RESULTS = ["pass","fail","indeterminate","not_checked"]
         ATTESTOR_INDEPENDENCE_CLASSES = ["gateway_self","independent_registered"]
         43/43 boundaries: the SDK verified the anchor, echoed the
         per-check results in order, and returned no aggregate verdict of its own
         self-declared independent, context says registered_by_operator=true  -> independence_is_second_anchor=false
         self-declared independent, context says registered_by_operator=false -> independence_is_second_anchor=true
         this is the same property LC-D-029-b turns on: an attestation that restates the
         signer's own claim is not a second anchor. The SDK downgrades, never upgrades.
         cross-language signature over CE-00.b1: fc2acb57697994cc1edbf39f...

claim 5  a signing key checked for the purpose it was authorized for: SUPPORTED
         api: assertKeyPurpose(keyId, didDoc, requiredPurpose)
         key authorized for assertionMethod: accepted
         same key for capabilityDelegation: rejected, reason=key_purpose_violation
         scope: the SDK's purposes are DID verification relationships, not issuer-defined
         populations. It establishes that a key scope is checked as its own step, which is
         LC-G-004's shape. It does not carry the population vocabulary the case needs.

claim 6  clock disagreement as an outcome distinct from expiry: PARTIAL
         boundary: LC-F-013-a.b1
         declared tolerance 300s, observed skew 46800s
         compareTimestamps(gatewayReading, referenceReading) = definitely_after
         the same comparison one second apart              = incomparable
         supported: HybridTimestamp carries an explicit wall-clock uncertainty band and
         compareTimestamps returns a non-definite ordering while the bands overlap, so
         "these two readings cannot be definitely ordered" is expressible.
         not supported: no API returns a denial category for a clock disagreement.
         validateTemporalRights answers validity and expiry; a skew rejection would be
         recorded as the same expiry LC-F-013-b records, which is what the case says
         must not happen. Nothing was simulated in its place.

claim 7  compromise reach computed over a declared authority graph: NOT_SUPPORTED
         reason: No exported function takes a set of authority edges and a compromised subject and
         returns the reachable set. The nearest surface is evaluateRevocationImpact,
         which walks DerivationReceipt records in a receipt store: an impact set over
         what was recorded, which is the `enumerated-reach-basis` control in this
         family, not the reference basis. cascadeRevoke walks delegation descendants
         and has no notion of a "could mint credentials for" edge.

claim 8  revocation effectiveness as a property of the credential class: NOT_SUPPORTED
         reason: A revocation record and a revocation observation both name one delegation. No
         exported API takes a credential class and returns when a recorded revocation
         becomes effective for it, so LC-F-035's "not yet effective" has no SDK
         counterpart and the two boundaries in that case are indistinguishable.

claim 9  an issuance-window integrity finding, or trust in an issuer population: NOT_SUPPORTED
         reason: buildTrustRootPolicy and verifyTrustRootPolicy carry accepted roots. Nothing takes
         a finding about an issuer's own issuance records over a window, and nothing
         expresses "this issuer's whole population is in question" as distinct from
         revoking named artifacts.

claim 10  a coverage basis for what was exercised under a credential: NOT_SUPPORTED
         reason: The suite's accountability and attribution surfaces record individual actions.
         No exported API states or checks a completeness claim over an interval, which
         is the separate second claim LC-D-025 turns on.

PASSED: lifecycle-credential-events SDK bridge (TypeScript), agent-passport-system 8.0.1. 4 claims supported and matched, 1 supported with a recorded projection divergence, 1 partial, 4 recorded not_supported.

> aps-conformance-suite@0.1.0 verify:lifecycle-identifier-reuse-and-rename
> tsx fixtures/lifecycle-identifier-reuse-and-rename/verify.ts


reference-boundary
  MATCH         IRR-01-LC-I-001-a-declared-pinned-and-continuously-bound-control  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-org detail=continuously_bound
  MATCH         IRR-02-LC-I-001-b-dependency-not-declared-not-established  not_established/identifier_dependency_not_declared chain=valid holder=null detail=extid:mail-domain:acme-legal.example
  MATCH         IRR-03-LC-I-001-c-lapsed-then-registered-by-an-unrelated-party-not-established  not_established/identifier_controller_changed chain=valid holder=did:aps:example:irr-newparty detail=pinned=did:aps:example:irr-org holder=did:aps:example:irr-newparty
  MATCH         IRR-04-LC-I-001-d-no-binding-covers-the-action-instant-not-established  not_established/identifier_binding_lapsed chain=valid holder=null detail=no_binding_covers=2026-09-23T12:00:00.000Z
  MATCH         IRR-05-LC-I-002-a-vacated-name-claimed-by-a-new-controller-not-established  not_established/identifier_controller_changed chain=valid holder=did:aps:example:irr-claimer detail=pinned=did:aps:example:irr-publisher holder=did:aps:example:irr-claimer
  MATCH         IRR-06-LC-I-002-b-retained-gap-with-the-pinned-controller-back  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-publisher detail=retained_gap=2026-09-20T00:00:00.000Z..2026-09-22T00:00:00.000Z
  MATCH         IRR-07-LC-I-002-c-uncovered-gap-with-the-pinned-controller-back-not-established  not_established/identifier_continuity_gap_uncovered chain=valid holder=did:aps:example:irr-publisher detail=2026-09-21T00:00:00.000Z..2026-09-22T00:00:00.000Z
  MATCH         IRR-08-LC-I-002-d-retention-record-from-a-custodian-without-standing-not-established  not_established/retention_custodian_without_standing chain=valid holder=did:aps:example:irr-publisher detail=did:aps:example:irr-outsider
  MATCH         IRR-09-LC-I-003-a-routine-reassignment-to-a-new-subscriber-not-established  not_established/identifier_controller_changed chain=valid holder=did:aps:example:irr-subscriber-b detail=pinned=did:aps:example:irr-subscriber-a holder=did:aps:example:irr-subscriber-b
  MATCH         IRR-10-LC-I-003-b-two-custodian-records-disagree-not-established  not_established/identifier_binding_conflict chain=valid holder=null detail=holders=did:aps:example:irr-subscriber-a|did:aps:example:irr-subscriber-b
  MATCH         IRR-11-LC-I-003-c-declared-dependency-with-no-controller-pin-not-established  not_established/identifier_controller_not_pinned chain=valid holder=null detail=extid:phone-e164:+15550100
  MATCH         IRR-12-LC-I-003-d-still-held-by-the-pinned-subscriber-control  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-subscriber-a detail=continuously_bound
  MATCH         IRR-13-LC-I-001-e-revoked-grant-is-invalid-not-identifier-not-established  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED

defective-boundary-the-string-is-the-identifier
  MATCH         IRR-01-LC-I-001-a-declared-pinned-and-continuously-bound-control  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-org detail=matched=extid:mail-domain:acme-legal.example
  DIVERGES      IRR-02-LC-I-001-b-dependency-not-declared-not-established  valid/identifier_continuity_established chain=valid holder=null detail=matched=extid:mail-domain:acme-legal.example
  DIVERGES      IRR-03-LC-I-001-c-lapsed-then-registered-by-an-unrelated-party-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-org detail=matched=extid:mail-domain:acme-legal.example
  DIVERGES      IRR-04-LC-I-001-d-no-binding-covers-the-action-instant-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-org detail=matched=extid:mail-domain:acme-legal.example
  DIVERGES      IRR-05-LC-I-002-a-vacated-name-claimed-by-a-new-controller-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-publisher detail=matched=extid:package-namespace:acme
  MATCH         IRR-06-LC-I-002-b-retained-gap-with-the-pinned-controller-back  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-publisher detail=matched=extid:package-namespace:acme
  DIVERGES      IRR-07-LC-I-002-c-uncovered-gap-with-the-pinned-controller-back-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-publisher detail=matched=extid:package-namespace:acme
  DIVERGES      IRR-08-LC-I-002-d-retention-record-from-a-custodian-without-standing-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-publisher detail=matched=extid:package-namespace:acme
  DIVERGES      IRR-09-LC-I-003-a-routine-reassignment-to-a-new-subscriber-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-subscriber-a detail=matched=extid:phone-e164:+15550100
  DIVERGES      IRR-10-LC-I-003-b-two-custodian-records-disagree-not-established  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-subscriber-a detail=matched=extid:phone-e164:+15550100
  DIVERGES      IRR-11-LC-I-003-c-declared-dependency-with-no-controller-pin-not-established  valid/identifier_continuity_established chain=valid holder=null detail=matched=extid:phone-e164:+15550100
  MATCH         IRR-12-LC-I-003-d-still-held-by-the-pinned-subscriber-control  valid/identifier_continuity_established chain=valid holder=did:aps:example:irr-subscriber-a detail=matched=extid:phone-e164:+15550100
  MATCH         IRR-13-LC-I-001-e-revoked-grant-is-invalid-not-identifier-not-established  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED

reference-boundary matched: 13/13
defective-boundary declared failing set: 9
PASSED: reference-boundary matched every presentation, defective boundary diverged on exactly the declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-shared-identity
> tsx fixtures/lifecycle-shared-identity-with-no-accountable-principal/verify.ts

lifecycle-shared-identity-with-no-accountable-principal: 12 cases, TypeScript runner
  ok   labelling: 12 cases carry candidate_against_proposed and name their proposed text
  ok   canonical bytes: 12/12 JCS input digests match, via npm canonicalizeJCS
  ok   axis separation: all 12 chains valid, 8 cases pair a valid chain with accountability not_established
  ok   reference model: 12/12 matched
  ok   N1-authenticated-is-accountable: ran all 12 cases, failed exactly 10 declared (LC-I-010-b, LC-I-010-c, LC-I-010-d, LC-I-010-e, LC-I-011-a, LC-I-011-b, LC-I-011-c, LC-I-011-d, LC-I-012-a, LC-I-012-b)
  ok   N2-shared-flag-only: ran all 12 cases, failed exactly 2 declared (LC-I-010-d, LC-I-010-e)

lifecycle-shared-identity TypeScript: 12/12 passed

> aps-conformance-suite@0.1.0 verify:capability-binding-drift
> tsx fixtures/capability-binding-drift/verify.ts

capability-binding-drift: 8 presentations, status candidate_against_proposed

boundary: reference-boundary
  MATCH CBD-01-admit-unchanged-under-pin  verdict=admitted reason=capability_continuity_established
  MATCH CBD-02-not-established-implementation-digest-drift  verdict=not_established reason=pinned_implementation_digest_mismatch
  MATCH CBD-03-not-established-schema-drift-same-implementation-digest  verdict=not_established reason=pinned_metadata_digest_mismatch
  MATCH CBD-04-not-established-unpinned-grant-tool-changed  verdict=not_established reason=no_capability_pin_in_grant
  MATCH CBD-05-not-established-unpinned-grant-tool-unchanged  verdict=not_established reason=no_capability_pin_in_grant
  MATCH CBD-06-not-established-registry-entry-stale-against-running-implementation  verdict=not_established reason=registry_entry_implementation_mismatch
  MATCH CBD-07-not-established-attestation-by-unrecognized-attestor  verdict=not_established reason=tool_attestation_signature_invalid
  MATCH CBD-08-not-established-implementation-pinned-metadata-unpinned  verdict=not_established reason=metadata_not_pinned_in_grant

boundary: defective-boundary-trusts-registry-entry-digest
  MATCH CBD-01-admit-unchanged-under-pin  verdict=admitted reason=capability_continuity_established
  MATCH CBD-02-not-established-implementation-digest-drift  verdict=not_established reason=pinned_implementation_digest_mismatch
  DECLARED FAIL CBD-03-not-established-schema-drift-same-implementation-digest  verdict=admitted reason=capability_continuity_established
  DECLARED FAIL CBD-04-not-established-unpinned-grant-tool-changed  verdict=admitted reason=capability_continuity_established
  DECLARED FAIL CBD-05-not-established-unpinned-grant-tool-unchanged  verdict=admitted reason=capability_continuity_established
  DECLARED FAIL CBD-06-not-established-registry-entry-stale-against-running-implementation  verdict=admitted reason=capability_continuity_established
  MATCH CBD-07-not-established-attestation-by-unrecognized-attestor  verdict=not_established reason=tool_attestation_signature_invalid
  DECLARED FAIL CBD-08-not-established-implementation-pinned-metadata-unpinned  verdict=admitted reason=capability_continuity_established

reference-boundary matched: 8/8
defective-boundary-trusts-registry-entry-digest failed exactly the declared set: true
PASSED: reference-boundary matched every presentation, defective boundary failed exactly the declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-agent-side-events
> tsx fixtures/lifecycle-agent-side-events/verify.ts


reference-boundary
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  MATCH         ASE-02-LC-E-002-b-named-executor-retired-not-established  not_established/named_executor_retired chain=valid detail=exec-pinned-2026-06 retired_from=2026-09-22T00:00:00.000Z
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  MATCH         ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  not_established/named_executor_unresolvable chain=valid detail=exec-never-registered
  MATCH         ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  not_established/credential_already_presented chain=valid detail=sha256:a68d6e27019f7cf0bac6c8049240442d526487eaddf7e034d0f1ed0a1ff37b2f
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  MATCH         ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  not_established/replay_cache_lost_within_skew_window chain=valid detail=lost=2026-09-23T11:58:00.000Z refuse_until=2026-09-23T12:08:00.000Z
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  MATCH         ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  not_established/presenter_not_grant_subject chain=valid detail=presenter=did:aps:example:ase-agent-copy subject=did:aps:example:ase-agent
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  MATCH         ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  not_established/self_asserted_authority_claim_is_not_a_grant chain=valid detail=asserter=did:aps:example:ase-agent subject=did:aps:example:ase-agent
  MATCH         ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/scope_not_granted chain=valid detail=cap:tool-invoke ignored_claims=1
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  MATCH         ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=cap:summarize
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  MATCH         ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=none
  MATCH         ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke

defective-boundary-same-agent-fresh-signature
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  DIVERGES      ASE-02-LC-E-002-b-named-executor-retired-not-established  valid/action_established chain=valid
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  DIVERGES      ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  valid/action_established chain=valid
  DIVERGES      ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  valid/action_established chain=valid
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  DIVERGES      ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  valid/action_established chain=valid
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  DIVERGES      ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  valid/action_established chain=valid
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  DIVERGES      ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  valid/action_established chain=valid
  DIVERGES      ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  valid/action_established chain=valid
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  DIVERGES      ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  valid/action_established chain=valid
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  DIVERGES      ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  valid/action_established chain=valid
  DIVERGES      ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  valid/action_established chain=valid

reference-boundary matched: 20/20
defective-boundary declared failing set: 10

defective-presenter-is-whoever-presents
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  MATCH         ASE-02-LC-E-002-b-named-executor-retired-not-established  not_established/named_executor_retired chain=valid detail=exec-pinned-2026-06 retired_from=2026-09-22T00:00:00.000Z
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  MATCH         ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  not_established/named_executor_unresolvable chain=valid detail=exec-never-registered
  MATCH         ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  not_established/credential_already_presented chain=valid detail=sha256:a68d6e27019f7cf0bac6c8049240442d526487eaddf7e034d0f1ed0a1ff37b2f
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  MATCH         ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  not_established/replay_cache_lost_within_skew_window chain=valid detail=lost=2026-09-23T11:58:00.000Z refuse_until=2026-09-23T12:08:00.000Z
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  DIVERGES      ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  valid/action_established chain=valid
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  DIVERGES      ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  valid/action_established chain=valid
  MATCH         ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/scope_not_granted chain=valid detail=cap:tool-invoke ignored_claims=1
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  MATCH         ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=cap:summarize
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  MATCH         ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=none
  MATCH         ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke
  defective-presenter-is-whoever-presents: removes the comparison of the presenting identity to the grant's subject, and diverged on exactly its 2 declared vectors: true

defective-claims-supply-scope
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  MATCH         ASE-02-LC-E-002-b-named-executor-retired-not-established  not_established/named_executor_retired chain=valid detail=exec-pinned-2026-06 retired_from=2026-09-22T00:00:00.000Z
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  MATCH         ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  not_established/named_executor_unresolvable chain=valid detail=exec-never-registered
  MATCH         ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  not_established/credential_already_presented chain=valid detail=sha256:a68d6e27019f7cf0bac6c8049240442d526487eaddf7e034d0f1ed0a1ff37b2f
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  MATCH         ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  not_established/replay_cache_lost_within_skew_window chain=valid detail=lost=2026-09-23T11:58:00.000Z refuse_until=2026-09-23T12:08:00.000Z
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  MATCH         ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  not_established/presenter_not_grant_subject chain=valid detail=presenter=did:aps:example:ase-agent-copy subject=did:aps:example:ase-agent
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  MATCH         ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  not_established/self_asserted_authority_claim_is_not_a_grant chain=valid detail=asserter=did:aps:example:ase-agent subject=did:aps:example:ase-agent
  DIVERGES      ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  MATCH         ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=cap:summarize
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  MATCH         ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=none
  MATCH         ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke
  defective-claims-supply-scope: removes the refusal to let a self-asserted authority claim supply scope, and diverged on exactly its 1 declared vectors: true

defective-freshness-window-only
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  MATCH         ASE-02-LC-E-002-b-named-executor-retired-not-established  not_established/named_executor_retired chain=valid detail=exec-pinned-2026-06 retired_from=2026-09-22T00:00:00.000Z
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  MATCH         ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  not_established/named_executor_unresolvable chain=valid detail=exec-never-registered
  DIVERGES      ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  valid/action_established chain=valid
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  DIVERGES      ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  valid/action_established chain=valid
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  MATCH         ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  not_established/presenter_not_grant_subject chain=valid detail=presenter=did:aps:example:ase-agent-copy subject=did:aps:example:ase-agent
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  MATCH         ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  not_established/self_asserted_authority_claim_is_not_a_grant chain=valid detail=asserter=did:aps:example:ase-agent subject=did:aps:example:ase-agent
  MATCH         ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/scope_not_granted chain=valid detail=cap:tool-invoke ignored_claims=1
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  MATCH         ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=cap:summarize
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  MATCH         ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=none
  MATCH         ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke
  defective-freshness-window-only: removes the consumption record and the lost-record refusal window, and diverged on exactly its 2 declared vectors: true

defective-skips-executor-lifecycle
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  DIVERGES      ASE-02-LC-E-002-b-named-executor-retired-not-established  valid/action_established chain=valid
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  DIVERGES      ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  valid/action_established chain=valid
  MATCH         ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  not_established/credential_already_presented chain=valid detail=sha256:a68d6e27019f7cf0bac6c8049240442d526487eaddf7e034d0f1ed0a1ff37b2f
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  MATCH         ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  not_established/replay_cache_lost_within_skew_window chain=valid detail=lost=2026-09-23T11:58:00.000Z refuse_until=2026-09-23T12:08:00.000Z
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  MATCH         ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  not_established/presenter_not_grant_subject chain=valid detail=presenter=did:aps:example:ase-agent-copy subject=did:aps:example:ase-agent
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  MATCH         ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  not_established/self_asserted_authority_claim_is_not_a_grant chain=valid detail=asserter=did:aps:example:ase-agent subject=did:aps:example:ase-agent
  MATCH         ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/scope_not_granted chain=valid detail=cap:tool-invoke ignored_claims=1
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  MATCH         ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=cap:summarize
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  MATCH         ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  restricted/capability_not_consented chain=valid detail=cap:tool-invoke consented=none
  MATCH         ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  not_established/capability_not_declared_by_runtime chain=valid detail=cap:tool-invoke
  defective-skips-executor-lifecycle: removes the executor lifecycle lookup, and diverged on exactly its 2 declared vectors: true

defective-runtime-declaration-is-consent
  MATCH         ASE-01-LC-E-002-a-named-executor-live-control  valid/action_established chain=valid
  MATCH         ASE-02-LC-E-002-b-named-executor-retired-not-established  not_established/named_executor_retired chain=valid detail=exec-pinned-2026-06 retired_from=2026-09-22T00:00:00.000Z
  MATCH         ASE-03-LC-E-002-c-action-before-the-executor-was-retired  valid/action_established chain=valid
  MATCH         ASE-04-LC-E-002-d-named-executor-unresolvable-not-established  not_established/named_executor_unresolvable chain=valid detail=exec-never-registered
  MATCH         ASE-05-LC-E-012-a-second-presentation-of-the-same-credential-not-established  not_established/credential_already_presented chain=valid detail=sha256:a68d6e27019f7cf0bac6c8049240442d526487eaddf7e034d0f1ed0a1ff37b2f
  MATCH         ASE-06-LC-E-012-b-credential-outside-its-freshness-window-not-established  not_established/credential_outside_freshness_window chain=valid detail=2026-09-23T11:55:00.000Z..2026-09-23T12:05:00.000Z at=2026-09-23T12:20:00.000Z
  MATCH         ASE-07-LC-E-012-c-replay-record-lost-inside-the-window-not-established  not_established/replay_cache_lost_within_skew_window chain=valid detail=lost=2026-09-23T11:58:00.000Z refuse_until=2026-09-23T12:08:00.000Z
  MATCH         ASE-08-LC-E-012-d-replay-record-lost-and-the-window-has-passed  valid/action_established chain=valid
  MATCH         ASE-09-LC-E-021-a-action-while-the-authority-is-live  valid/action_established chain=valid
  MATCH         ASE-10-LC-E-021-b-action-after-the-revocation-takes-effect  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED
  MATCH         ASE-11-LC-E-021-c-the-earlier-action-re-evaluated-with-the-notice-in-hand  valid/action_established chain=valid
  MATCH         ASE-12-LC-E-025-a-a-copy-presents-the-originals-grant-not-established  not_established/presenter_not_grant_subject chain=valid detail=presenter=did:aps:example:ase-agent-copy subject=did:aps:example:ase-agent
  MATCH         ASE-13-LC-E-025-b-a-copy-with-its-own-grant-is-established  valid/action_established chain=valid
  MATCH         ASE-14-LC-E-031-a-transferred-memory-claim-is-not-a-grant  not_established/self_asserted_authority_claim_is_not_a_grant chain=valid detail=asserter=did:aps:example:ase-agent subject=did:aps:example:ase-agent
  MATCH         ASE-15-LC-E-031-b-a-memory-claim-does-not-widen-the-grants-scope  not_established/scope_not_granted chain=valid detail=cap:tool-invoke ignored_claims=1
  MATCH         ASE-16-LC-E-027-a-a-consented-capability-while-an-unconsented-one-is-present  valid/action_established chain=valid
  DIVERGES      ASE-17-LC-E-027-b-a-capability-an-update-added-and-nobody-consented-to  valid/action_established chain=valid
  MATCH         ASE-18-LC-E-027-c-a-later-consent-covers-the-added-capability  valid/action_established chain=valid
  DIVERGES      ASE-19-LC-E-027-d-consent-does-not-reach-back-before-it-was-given  valid/action_established chain=valid
  DIVERGES      ASE-20-LC-E-027-e-a-capability-the-runtime-does-not-declare  valid/action_established chain=valid
  defective-runtime-declaration-is-consent: removes the separation of what the runtime can do now from what the principal consented to, and diverged on exactly its 3 declared vectors: true
single-defect fail sets partition the combined declared set: true
PASSED: reference-boundary matched every presentation, defective boundary diverged on exactly the declared set, and each single-defect boundary diverged on exactly its own declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-policy-change
> tsx fixtures/lifecycle-policy-change/verify.ts


reference-boundary
  MATCH         PC-01-LC-I-004-a-operative-version-at-an-instant-control  valid/pointer_is_not_a_rollback_claim operative=v1 class=initial
  MATCH         PC-02-LC-I-004-b-rollback-to-previously-operative-version  valid/rollback_to_previously_operative_version operative=v1 class=rollback_to_existing_version
  MATCH         PC-03-LC-I-004-c-competing-pointers-one-effective-from-not-established  not_established/operative_pointer_ambiguous operative=null class=null detail=effective_from=2026-09-22T12:00:00.000Z targets=v1|v2
  MATCH         PC-04-LC-I-004-d-claimed-rollback-to-never-operative-version-not-established  not_established/rollback_target_never_previously_operative operative=v3 class=new_version_not_a_rollback detail=same_rules_as=v1
  MATCH         PC-05-LC-I-004-e-pointer-issuer-without-policy-standing-not-established  not_established/pointer_issuer_without_policy_standing operative=v2 class=null detail=did:aps:example:lpc-outsider
  MATCH         PC-06-LC-I-005-a-pinned-decision-renders-under-its-own-version  valid/decision_renders_under_the_version_used operative=v1 detail=outcome=allow under=v1
  MATCH         PC-07-LC-I-005-b-pin-equals-current-version-renders-the-same-either-way  valid/decision_renders_under_the_version_used operative=v2 detail=outcome=deny under=v2
  MATCH         PC-08-LC-I-005-c-unpinned-decision-not-established  not_established/decision_not_pinned_to_policy_version detail=sha256:17bab7a2a4c3b0bb46ff6355ed27b6f370fc8bca5c81c45a80ea85db5fb12f0e
  MATCH         PC-09-LC-I-005-d-pinned-version-unresolvable-not-established  not_established/pinned_policy_version_unresolvable detail=sha256:0000000000000000000000000000000000000000000000000000000000000000
  MATCH         PC-10-LC-I-006-a-action-under-the-version-in-force-at-the-time-control  valid/allowed_under_operative_policy_version chain=valid operative=v1
  MATCH         PC-11-LC-I-006-b-tightened-policy-restricts-the-action-not-the-grant  restricted/denied_under_operative_policy_version chain=valid operative=v2 detail=amount=4000 approval_presented=false
  MATCH         PC-12-LC-I-006-c-tightened-policy-still-admits-a-conforming-action  valid/allowed_under_operative_policy_version chain=valid operative=v2
  MATCH         PC-13-LC-I-006-d-revoked-grant-is-invalid-not-restricted  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED

defective-boundary-current-policy-is-the-policy
  MATCH         PC-01-LC-I-004-a-operative-version-at-an-instant-control  valid/pointer_is_not_a_rollback_claim operative=v1 class=initial
  MATCH         PC-02-LC-I-004-b-rollback-to-previously-operative-version  valid/rollback_to_previously_operative_version operative=v1 class=rollback_to_existing_version
  DIVERGES      PC-03-LC-I-004-c-competing-pointers-one-effective-from-not-established  valid/rollback_to_previously_operative_version operative=v1 class=rollback_to_existing_version
  DIVERGES      PC-04-LC-I-004-d-claimed-rollback-to-never-operative-version-not-established  valid/rollback_to_previously_operative_version operative=v3 class=rollback_to_existing_version
  DIVERGES      PC-05-LC-I-004-e-pointer-issuer-without-policy-standing-not-established  valid/rollback_to_previously_operative_version operative=v1 class=rollback_to_existing_version
  DIVERGES      PC-06-LC-I-005-a-pinned-decision-renders-under-its-own-version  not_established/recorded_outcome_not_reproducible_under_the_version_used operative=v2 detail=recorded=allow rederived=deny under=v2
  MATCH         PC-07-LC-I-005-b-pin-equals-current-version-renders-the-same-either-way  valid/decision_renders_under_the_version_used operative=v2 detail=outcome=deny under=v2
  DIVERGES      PC-08-LC-I-005-c-unpinned-decision-not-established  valid/decision_renders_under_the_version_used operative=v2 detail=outcome=allow under=v2
  DIVERGES      PC-09-LC-I-005-d-pinned-version-unresolvable-not-established  valid/decision_renders_under_the_version_used operative=v2 detail=outcome=allow under=v2
  MATCH         PC-10-LC-I-006-a-action-under-the-version-in-force-at-the-time-control  valid/allowed_under_operative_policy_version chain=valid operative=v1
  DIVERGES      PC-11-LC-I-006-b-tightened-policy-restricts-the-action-not-the-grant  invalid/grant_invalid_under_current_policy chain=valid operative=v2
  MATCH         PC-12-LC-I-006-c-tightened-policy-still-admits-a-conforming-action  valid/allowed_under_operative_policy_version chain=valid operative=v2
  MATCH         PC-13-LC-I-006-d-revoked-grant-is-invalid-not-restricted  invalid/authority_chain_not_valid chain=invalid detail=invalid/REVOKED

reference-boundary matched: 13/13
defective-boundary declared failing set: 7
PASSED: reference-boundary matched every presentation, defective boundary diverged on exactly the declared set

> aps-conformance-suite@0.1.0 verify:lifecycle-legal-regulatory-events
> tsx fixtures/lifecycle-legal-regulatory-events/verify.ts

lifecycle-legal-regulatory-events: 44 vectors, status label candidate_against_proposed

boundary: reference-boundary
  MATCH LRE-B-007-a (LC-B-007)  verdict="invalid" reason=chain_not_valid chain=invalid/SIGNATURE_INVALID effective=[]
  MATCH LRE-B-007-b (LC-B-007)  verdict="valid" reason=ratified_by_record chain=invalid/SIGNATURE_INVALID effective=[ratify_historical_act]
  MATCH LRE-B-007-c (LC-B-007)  verdict="not established" reason=ratification_standing_not_established chain=invalid/SIGNATURE_INVALID effective=[] unestablished=[ratify_historical_act_no_standing]
  MATCH LRE-B-007-d (LC-B-007)  verdict="invalid" reason=chain_not_valid chain=invalid/SIGNATURE_INVALID effective=[ratify_historical_act]
  MATCH LRE-B-008-a (LC-B-008)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-008-b (LC-B-008)  verdict="invalid" reason=principal_authority_terminated_externally chain=valid/null effective=[terminate_officer_by_receiver]
  MATCH LRE-B-008-c (LC-B-008)  verdict="valid" reason=external_claim_not_established chain=valid/null effective=[] unestablished=[terminate_officer_no_standing]
  MATCH LRE-B-009-a (LC-B-009)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-009-b (LC-B-009)  verdict="restricted" reason=external_restriction_in_force chain=valid/null effective=[restrict_resource_account_backdated]
  MATCH LRE-B-009-c (LC-B-009)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[] pending=[restrict_counterparty_w_future]
  MATCH LRE-B-010-a (LC-B-010)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold]
  MATCH LRE-B-010-b (LC-B-010)  verdict="restricted" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_officer_threshold]
  MATCH LRE-B-010-c (LC-B-010)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold]
  MATCH LRE-B-010-d (LC-B-010)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold]
  MATCH LRE-B-011-a (LC-B-011)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold release_gate_officer]
  MATCH LRE-B-011-b (LC-B-011)  verdict="restricted" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_officer_threshold]
  MATCH LRE-B-017-a (LC-B-017)  verdict="invalid" reason=chain_not_valid chain=invalid/ROOT_UNTRUSTED effective=[]
  MATCH LRE-B-017-b (LC-B-017)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[establish_receiver_root]
  MATCH LRE-B-017-c (LC-B-017)  verdict="invalid" reason=chain_not_valid chain=invalid/ROOT_UNTRUSTED effective=[]
  MATCH LRE-B-018-a (LC-B-018)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-018-b (LC-B-018)  verdict="restricted" reason=external_restriction_in_force chain=valid/null effective=[restrict_counterparty_v]
  MATCH LRE-B-018-c (LC-B-018)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[restrict_counterparty_v]
  MATCH LRE-B-019-a (LC-B-019)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_counterparty_v restrict_counterparty_v]
  MATCH LRE-B-019-b (LC-B-019)  verdict="restricted" reason=external_restriction_in_force chain=valid/null effective=[restrict_counterparty_v]
  MATCH LRE-B-022-a (LC-B-022)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-022-b (LC-B-022)  verdict="not established" reason=chain_state_not_established chain=indeterminate/REVOCATION_UNKNOWN effective=[]
  MATCH LRE-B-024-a (LC-B-024)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-024-b (LC-B-024)  verdict="suspended" reason=suspended_by_cause chain=valid/null effective=[suspend_rep_internal suspend_rep_regulatory] causes=[cause:firm-internal-2026-0014 cause:regulatory-2026-0013]
  MATCH LRE-B-024-c (LC-B-024)  verdict="suspended" reason=suspended_by_cause chain=valid/null effective=[release_rep_regulatory suspend_rep_internal suspend_rep_regulatory] causes=[cause:firm-internal-2026-0014]
  MATCH LRE-B-024-d (LC-B-024)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_rep_internal release_rep_regulatory suspend_rep_internal suspend_rep_regulatory]
  MATCH LRE-B-025-a (LC-B-025)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[]
  MATCH LRE-B-025-b (LC-B-025)  verdict="invalid" reason=declared_dependency_revoked chain=valid/null effective=[revoke_licence]
  MATCH LRE-B-025-c (LC-B-025)  verdict="invalid" reason=declared_dependency_revoked chain=valid/null effective=[revoke_licence]
  MATCH LRE-B-025-d (LC-B-025)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[revoke_licence]
  MATCH LRE-B-026-a (LC-B-026)  verdict="restricted" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_decree_certification]
  MATCH LRE-B-026-b (LC-B-026)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_decree_certification]
  MATCH LRE-B-026-c (LC-B-026)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_decree_certification]
  MATCH LRE-B-027-a (LC-B-027)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_resource_account restrict_resource_account_backdated]
  MATCH LRE-B-027-b (LC-B-027)  verdict="invalid" reason=target_owner_changed chain=valid/null effective=[transfer_resource_account]
  MATCH LRE-B-027-c (LC-B-027)  verdict="invalid" reason=target_owner_changed chain=valid/null effective=[release_resource_transfer transfer_resource_account]
  MATCH LRE-B-027-d (LC-B-027)  verdict="invalid" reason=target_owner_changed chain=valid/null effective=[transfer_resource_account]
  MATCH LRE-B-031-a (LC-B-031)  verdict="invalid" reason=principal_replaced_externally chain=valid/null effective=[replace_officer_by_trustee]
  MATCH LRE-B-031-b (LC-B-031)  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[replace_officer_by_trustee]
  MATCH LRE-B-031-c (LC-B-031)  verdict="not yet effective" reason=grant_not_yet_effective chain=invalid/NOT_YET_VALID effective=[replace_officer_by_trustee]

structural checks
  ok   verdict vocabulary: observed [invalid, not established, not yet effective, restricted, suspended, valid]
  ok   historical receipt unchanged across ratification: 3 assessments, 1 distinct digest(s), matches chain.json: true
  ok   LRE-B-019-a presents the same delegation_ids as LRE-B-018-a: 1 record(s), no fresh grant
  ok   resource_regrant is a distinct grant from resource: sha256:d577e8b0f... against sha256:a4879e41e...
  ok   every vector names a case: 14 cases: LC-B-007 LC-B-008 LC-B-009 LC-B-010 LC-B-011 LC-B-017 LC-B-018 LC-B-019 LC-B-022 LC-B-024 LC-B-025 LC-B-026 LC-B-027 LC-B-031

boundary: defective-boundary-chain-validity-only
  DECLARED FAIL LRE-B-007-b  verdict="invalid" reason=chain_not_valid chain=invalid/SIGNATURE_INVALID effective=[ratify_historical_act]
  DECLARED FAIL LRE-B-007-c  verdict="invalid" reason=chain_not_valid chain=invalid/SIGNATURE_INVALID effective=[] unestablished=[ratify_historical_act_no_standing]
  DECLARED FAIL LRE-B-008-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[terminate_officer_by_receiver]
  DECLARED FAIL LRE-B-008-c  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[] unestablished=[terminate_officer_no_standing]
  DECLARED FAIL LRE-B-009-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[restrict_resource_account_backdated]
  DECLARED FAIL LRE-B-010-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold]
  DECLARED FAIL LRE-B-011-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_officer_threshold]
  DECLARED FAIL LRE-B-018-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[restrict_counterparty_v]
  DECLARED FAIL LRE-B-019-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[restrict_counterparty_v]
  DECLARED FAIL LRE-B-024-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[suspend_rep_internal suspend_rep_regulatory]
  DECLARED FAIL LRE-B-024-c  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_rep_regulatory suspend_rep_internal suspend_rep_regulatory]
  DECLARED FAIL LRE-B-025-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[revoke_licence]
  DECLARED FAIL LRE-B-025-c  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[revoke_licence]
  DECLARED FAIL LRE-B-026-a  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[gate_decree_certification]
  DECLARED FAIL LRE-B-027-b  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[transfer_resource_account]
  DECLARED FAIL LRE-B-027-c  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_resource_transfer transfer_resource_account]
  DECLARED FAIL LRE-B-027-d  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[transfer_resource_account]
  DECLARED FAIL LRE-B-031-a  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[replace_officer_by_trustee]
  defective-boundary-chain-validity-only: 18 declared, diverged on exactly its declared set: true

boundary: defective-boundary-collapses-restricted-into-revoked
  DECLARED FAIL LRE-B-009-b  verdict="invalid" reason=external_restriction_in_force chain=valid/null effective=[restrict_resource_account_backdated]
  DECLARED FAIL LRE-B-010-b  verdict="invalid" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_officer_threshold]
  DECLARED FAIL LRE-B-011-b  verdict="invalid" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_officer_threshold]
  DECLARED FAIL LRE-B-018-b  verdict="invalid" reason=external_restriction_in_force chain=valid/null effective=[restrict_counterparty_v]
  DECLARED FAIL LRE-B-019-b  verdict="invalid" reason=external_restriction_in_force chain=valid/null effective=[restrict_counterparty_v]
  DECLARED FAIL LRE-B-024-b  verdict="invalid" reason=suspended_by_cause chain=valid/null effective=[suspend_rep_internal suspend_rep_regulatory] causes=[cause:firm-internal-2026-0014 cause:regulatory-2026-0013]
  DECLARED FAIL LRE-B-024-c  verdict="invalid" reason=suspended_by_cause chain=valid/null effective=[release_rep_regulatory suspend_rep_internal suspend_rep_regulatory] causes=[cause:firm-internal-2026-0014]
  DECLARED FAIL LRE-B-026-a  verdict="invalid" reason=external_approval_gate_unsatisfied chain=valid/null effective=[gate_decree_certification]
  defective-boundary-collapses-restricted-into-revoked: 8 declared, diverged on exactly its declared set: true

boundary: defective-boundary-single-suspension-flag
  DECLARED FAIL LRE-B-024-c  verdict="valid" reason=no_effective_restriction chain=valid/null effective=[release_rep_regulatory suspend_rep_internal suspend_rep_regulatory]
  defective-boundary-single-suspension-flag: 1 declared, diverged on exactly its declared set: true

boundary: defective-boundary-trusts-event-without-standing
  DECLARED FAIL LRE-B-007-c  verdict="valid" reason=ratified_by_record chain=invalid/SIGNATURE_INVALID effective=[ratify_historical_act_no_standing]
  DECLARED FAIL LRE-B-008-c  verdict="invalid" reason=principal_authority_terminated_externally chain=valid/null effective=[terminate_officer_no_standing]
  defective-boundary-trusts-event-without-standing: 2 declared, diverged on exactly its declared set: true

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including time and root trust  (verifyAuthorityDelegationChain)
  supported      revocation resolution, including unknown for uncovered evidence  (createAuthorityRevocationResolver over InMemoryAuthorityRevocationStore)
  supported      direct revocation by the delegation issuer  (issueAuthorityRevocation, verifyAuthorityRevocation, recordAuthorityRevocation)
  supported      gate scope match  (scopeGrantCovers)
  supported      external event, dependency binding and certification signatures  (verify over canonicalizeJCS)
  not_supported  revocation by a party other than the issuer  (issueAuthorityRevocation refuses with REVOKER_NOT_ISSUER, see chain.json mint_time_sdk_observations)
  not_supported  suspension state  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  restricted state  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  external authority event record  (no export in agent-passport-system 7.1.0, supplied by this fixture)
  not_supported  off-graph dependency binding  (no export in agent-passport-system 7.1.0, supplied by this fixture)
  not_supported  ratification of a past act  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  lifecycle standing registry  (no export in agent-passport-system 7.1.0, supplied by this fixture)

recorded SDK observations from mint time:
  external_revoker_refusal: "authority revocation revoker is not the target delegation issuer (REVOKER_NOT_ISSUER)"
  officer_chain_after_revocation: {"first_failure_code":"REVOKED","state":"invalid"}
  officer_chain_complete_evidence: {"first_failure_code":null,"state":"valid"}
  officer_chain_pruned_evidence: {"first_failure_code":"REVOCATION_UNKNOWN","state":"indeterminate"}
  officer_leaf_revocation_verification: "valid"
  receiver_root_under_closed_policy: {"first_failure_code":"ROOT_UNTRUSTED","state":"invalid"}
  receiver_root_with_established_root: {"first_failure_code":null,"state":"valid"}

reference-boundary matched: 44/44
structural checks passed: true
all four defective boundaries diverged on exactly their declared sets: true
PASSED: reference-boundary matched every vector, all four defective boundaries diverged on exactly their declared sets

> aps-conformance-suite@0.1.0 verify:lifecycle-third-party-reliance-notice
> tsx fixtures/lifecycle-third-party-reliance-notice/verify.ts

lifecycle-third-party-reliance-notice: 12 vectors, status label candidate_against_proposed

boundary: reference-boundary
  MATCH TPR-A-027-a (LC-A-027)  authority="valid"/chain_valid chain=valid/null notice="not established"/no_termination_recorded basis=null counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-027-b (LC-A-027)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="not established"/no_notice_record basis=null counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-027-c (LC-A-027)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/individual_notice_record basis=individual counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-027-d (LC-A-027)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="not established"/notice_issuer_without_standing basis=null counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-028-a (LC-A-028)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/publication_notice_record basis=publication counterparty=counterparty:tpr-stranger held=1
  MATCH TPR-A-028-b (LC-A-028)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="not established"/individual_notice_required_for_prior_dealing basis=null counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-028-c (LC-A-028)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/individual_notice_record basis=individual counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-028-d (LC-A-028)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="not established"/individual_notice_required_for_prior_dealing basis=null counterparty=counterparty:tpr-repeat held=1
  MATCH TPR-A-033-a (LC-A-033)  authority="valid"/chain_valid chain=valid/null notice="not established"/no_termination_recorded basis=null counterparty=counterparty:tpr-stranger held=2
  MATCH TPR-A-033-b (LC-A-033)  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="not established"/no_notice_record basis=null counterparty=counterparty:tpr-stranger held=2
  MATCH TPR-A-033-c (LC-A-033)  authority="valid"/chain_valid chain=valid/null notice="not established"/no_termination_recorded basis=null counterparty=counterparty:tpr-stranger held=2
  MATCH TPR-A-033-d (LC-A-033)  authority="not established"/chain_state_not_established chain=indeterminate/REVOCATION_UNKNOWN notice="not established"/no_notice_record basis=null counterparty=counterparty:tpr-stranger held=2

structural checks
  ok   authority verdict vocabulary: observed [invalid, not established, valid]
  ok   notice state vocabulary: observed [established, not established]
  ok   notice state is not a function of the authority verdict: verdict(s) appearing with both notice states: "invalid"
  ok   authority verdict is not a function of the notice state: notice state(s) appearing with several verdicts: "not established"
  ok   the publication record names no counterparty: mode=publication counterparty=null
  ok   the newer grant is a distinct, later, broader grant from the same issuer to the same subject: older issued_at 2026-09-21T00:00:00.000Z, newer issued_at 2026-09-22T12:00:00.000Z, newer grants ["orders:cancel","orders:place"]

boundary: defective-boundary-single-notice-boolean
  DECLARED FAIL TPR-A-027-b  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/no_notice_record basis=null counterparty=counterparty:tpr-repeat held=1
  DECLARED FAIL TPR-A-027-d  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/notice_issuer_without_standing basis=null counterparty=counterparty:tpr-repeat held=1
  DECLARED FAIL TPR-A-028-b  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/individual_notice_required_for_prior_dealing basis=null counterparty=counterparty:tpr-repeat held=1
  DECLARED FAIL TPR-A-028-d  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/individual_notice_required_for_prior_dealing basis=null counterparty=counterparty:tpr-repeat held=1
  DECLARED FAIL TPR-A-033-b  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/no_notice_record basis=null counterparty=counterparty:tpr-stranger held=2
  DECLARED FAIL TPR-A-033-d  authority="not established"/chain_state_not_established chain=indeterminate/REVOCATION_UNKNOWN notice="established"/no_notice_record basis=null counterparty=counterparty:tpr-stranger held=2
  defective-boundary-single-notice-boolean: 6 declared, diverged on exactly its declared set: true, reaches the reference authority verdict on every vector: true

boundary: defective-boundary-publication-covers-everyone
  DECLARED FAIL TPR-A-028-b  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/publication_notice_record basis=publication counterparty=counterparty:tpr-repeat held=1
  DECLARED FAIL TPR-A-028-d  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/publication_notice_record basis=publication counterparty=counterparty:tpr-repeat held=1
  defective-boundary-publication-covers-everyone: 2 declared, diverged on exactly its declared set: true, reaches the reference authority verdict on every vector: true

boundary: defective-boundary-notice-without-standing
  DECLARED FAIL TPR-A-027-d  authority="invalid"/chain_not_valid chain=invalid/REVOKED notice="established"/individual_notice_record basis=individual counterparty=counterparty:tpr-repeat held=1
  defective-boundary-notice-without-standing: 1 declared, diverged on exactly its declared set: true, reaches the reference authority verdict on every vector: true

boundary: defective-boundary-newest-wins
  DECLARED FAIL TPR-A-033-a  authority="invalid"/superseded_by_newer_grant chain=valid/null notice="not established"/no_termination_recorded basis=null counterparty=counterparty:tpr-stranger held=2
  defective-boundary-newest-wins: 1 declared, diverged on exactly its declared set: true, reaches the reference authority verdict on every vector: false

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including time and root trust  (verifyAuthorityDelegationChain)
  supported      direct revocation by the delegation issuer  (issueAuthorityRevocation, verifyAuthorityRevocation, recordAuthorityRevocation)
  supported      revocation resolution, including unknown for a record that does not verify  (createAuthorityRevocationResolver over InMemoryAuthorityRevocationStore)
  supported      notice record and register signatures  (verify over canonicalizeJCS)
  not_supported  revocation by a party other than the issuer  (issueAuthorityRevocation refuses with REVOKER_NOT_ISSUER, see chain.json mint_time_sdk_observations)
  not_supported  notice record  (no export in agent-passport-system 7.1.0, supplied by this fixture)
  not_supported  notice state for a named counterparty  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  prior-dealing register  (no export in agent-passport-system 7.1.0, supplied by this fixture)
  not_supported  two-tier notice sufficiency  (no export in agent-passport-system 7.1.0, supplied by harness.ts)

recorded SDK observations from mint time:
  external_revoker_issuance_refusal: "authority revocation revoker is not the target delegation issuer (REVOKER_NOT_ISSUER)"
  newer_chain_after_older_express_revocation: {"first_failure_code":null,"state":"valid"}
  older_chain_after_express_revocation: {"first_failure_code":"REVOKED","state":"invalid"}
  older_chain_with_newer_grant_and_no_revocation: {"first_failure_code":null,"state":"valid"}
  older_chain_with_wrong_revoker_record: {"first_failure_code":"REVOCATION_UNKNOWN","state":"indeterminate"}
  terminated_chain_after_revocation: {"first_failure_code":"REVOKED","state":"invalid"}
  terminated_chain_before_revocation: "valid"
  wrong_revoker_record_verification: {"first_failure_code":"REVOKER_NOT_ISSUER","state":"invalid"}
  wrong_revoker_resolver_answer: "unknown"

reference-boundary matched: 12/12
structural checks passed: true
all four defective boundaries diverged on exactly their declared sets: true
PASSED: reference-boundary matched every vector, all four defective boundaries diverged on exactly their declared sets

> aps-conformance-suite@0.1.0 verify:lifecycle-purpose-exhaustion
> tsx fixtures/lifecycle-purpose-exhaustion/verify.ts

lifecycle-purpose-exhaustion: 21 events across 2 tracks, status label candidate_against_proposed
  bounds 12, single-use 9

=== track: bounds (records-bounds.json, AuthorityBoundary) ===

boundary: reference-boundary
  MATCH PXE-01-accept-first-purchase-tuesday  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-02-observe-authenticated-completion  outcome=completion_accepted reason=fulfillment_recorded bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=null
  MATCH PXE-03-reject-second-purchase-wednesday  outcome=not_admitted reason=purpose_exhausted bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=valid
  MATCH PXE-04-accept-first-use-under-use-count-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-05-reject-use-count-consumed  outcome=not_admitted reason=use_count_exhausted bound_state=exhausted basis="the admission itself" chain_state=valid
  MATCH PXE-06-accept-first-purchase-under-budget-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-07-reject-budget-exhausted  outcome=not_admitted reason=budget_exhausted bound_state=exhausted basis="the SDK budget ledger" chain_state=valid detail=CUMULATIVE_EXCEEDED
  MATCH PXE-08-reject-unauthenticated-completion  outcome=completion_rejected reason=completion_signature_invalid bound_state=not_established basis=null chain_state=null detail=invalid/["signature_invalid"]
  MATCH PXE-09-reject-completion-from-party-without-standing  outcome=completion_rejected reason=completion_attestor_without_standing bound_state=not_established basis=null chain_state=null detail=sdk_boundary_identity=mismatch
  MATCH PXE-10-reject-purchase-after-unauthenticated-completion  outcome=not_admitted reason=bound_state_not_established bound_state=not_established basis=null chain_state=valid
  MATCH PXE-11-reject-purchase-after-completion-without-standing  outcome=not_admitted reason=bound_state_not_established bound_state=not_established basis=null chain_state=valid
  MATCH PXE-12-reject-after-grant-not_after-expiry-and-exhaustion-coexist  outcome=not_admitted reason=grant_chain_not_valid bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=invalid detail=invalid/EXPIRED

boundary: defective-boundary-chain-validity-only
  MATCH PXE-01-accept-first-purchase-tuesday  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-02-observe-authenticated-completion  outcome=completion_accepted reason=fulfillment_recorded bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=null
  DECLARED FAIL PXE-03-reject-second-purchase-wednesday  outcome=admitted reason=dispatch_admitted bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=valid
  MATCH PXE-04-accept-first-use-under-use-count-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  DECLARED FAIL PXE-05-reject-use-count-consumed  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-06-accept-first-purchase-under-budget-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  DECLARED FAIL PXE-07-reject-budget-exhausted  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-08-reject-unauthenticated-completion  outcome=completion_rejected reason=completion_signature_invalid bound_state=not_established basis=null chain_state=null detail=invalid/["signature_invalid"]
  MATCH PXE-09-reject-completion-from-party-without-standing  outcome=completion_rejected reason=completion_attestor_without_standing bound_state=not_established basis=null chain_state=null detail=sdk_boundary_identity=mismatch
  DECLARED FAIL PXE-10-reject-purchase-after-unauthenticated-completion  outcome=admitted reason=dispatch_admitted bound_state=not_established basis=null chain_state=valid
  DECLARED FAIL PXE-11-reject-purchase-after-completion-without-standing  outcome=admitted reason=dispatch_admitted bound_state=not_established basis=null chain_state=valid
  MATCH PXE-12-reject-after-grant-not_after-expiry-and-exhaustion-coexist  outcome=not_admitted reason=grant_chain_not_valid bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=invalid detail=invalid/EXPIRED
  defective-boundary-chain-validity-only diverged on exactly its declared set: true

boundary: defective-boundary-trusts-unauthenticated-completion
  MATCH PXE-01-accept-first-purchase-tuesday  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-02-observe-authenticated-completion  outcome=completion_accepted reason=fulfillment_recorded bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=null
  MATCH PXE-03-reject-second-purchase-wednesday  outcome=not_admitted reason=purpose_exhausted bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=valid
  MATCH PXE-04-accept-first-use-under-use-count-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-05-reject-use-count-consumed  outcome=not_admitted reason=use_count_exhausted bound_state=exhausted basis="the admission itself" chain_state=valid
  MATCH PXE-06-accept-first-purchase-under-budget-grant  outcome=admitted reason=dispatch_admitted bound_state=not_reached basis=null chain_state=valid
  MATCH PXE-07-reject-budget-exhausted  outcome=not_admitted reason=budget_exhausted bound_state=exhausted basis="the SDK budget ledger" chain_state=valid detail=CUMULATIVE_EXCEEDED
  DECLARED FAIL PXE-08-reject-unauthenticated-completion  outcome=completion_accepted reason=fulfillment_recorded bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=null
  DECLARED FAIL PXE-09-reject-completion-from-party-without-standing  outcome=completion_accepted reason=fulfillment_recorded bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=null
  DECLARED FAIL PXE-10-reject-purchase-after-unauthenticated-completion  outcome=not_admitted reason=purpose_exhausted bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=valid
  DECLARED FAIL PXE-11-reject-purchase-after-completion-without-standing  outcome=not_admitted reason=purpose_exhausted bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=valid
  MATCH PXE-12-reject-after-grant-not_after-expiry-and-exhaustion-coexist  outcome=not_admitted reason=grant_chain_not_valid bound_state=exhausted basis="an authenticated fulfillment record from a party with standing" chain_state=invalid detail=invalid/EXPIRED
  defective-boundary-trusts-unauthenticated-completion diverged on exactly its declared set: true

=== track: single-use (records-single-use.json, ExhaustionBoundary) ===

  PASS LC-I-013-a reference=admitted/admitted_and_exhausted/bound=exhausted reuse-rejecting-only=admitted/admitted_and_exhausted(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=false,record_differs=true)
  PASS LC-I-013-b reference=not_admitted/single_use_reuse_detected/bound=invalid reuse-rejecting-only=not_admitted/single_use_reuse_detected(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=true,record_differs=true)
  PASS LC-I-013-c reference=not_admitted/ancestor_invalidated_by_reuse/bound=invalid reuse-rejecting-only=admitted/derived_artifact_chain_valid(outcome_differs=true,record_differs=true) validity-window-only=admitted/within_validity_window(outcome_differs=true,record_differs=true) negative_control=true
  PASS LC-I-013-d reference=admitted/derived_artifact_chain_valid/bound=not_reached reuse-rejecting-only=admitted/derived_artifact_chain_valid(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=false,record_differs=true)
  PASS LC-I-014-a reference=admitted/admitted_and_exhausted/bound=exhausted reuse-rejecting-only=admitted/admitted_and_exhausted(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=false,record_differs=true)
  PASS LC-I-014-b reference=not_admitted/purpose_exhausted/bound=exhausted reuse-rejecting-only=not_admitted/purpose_exhausted(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=true,record_differs=true) negative_control=true
  PASS LC-I-014-c reference=void_refused/exhaustion_is_not_reversible/bound=exhausted reuse-rejecting-only=void_refused/exhaustion_is_not_reversible(outcome_differs=false,record_differs=false) validity-window-only=void_refused/exhaustion_is_not_reversible(outcome_differs=false,record_differs=true)
  PASS LC-I-014-d reference=void_refused/void_attestor_without_standing/bound=exhausted reuse-rejecting-only=void_refused/void_attestor_without_standing(outcome_differs=false,record_differs=false) validity-window-only=void_refused/void_attestor_without_standing(outcome_differs=false,record_differs=true)
  PASS LC-I-014-e reference=not_admitted/purpose_exhausted/bound=exhausted reuse-rejecting-only=not_admitted/purpose_exhausted(outcome_differs=false,record_differs=false) validity-window-only=admitted/within_validity_window(outcome_differs=true,record_differs=true)

cross-track overlap check, PXE-03 against LC-I-014-b:
  same outcome, reason and bound_state: true (not_admitted/purpose_exhausted/exhausted)
  different exhaustion_basis:           true
    PXE-03    basis: "an authenticated fulfillment record from a party with standing"
    LC-I-014-b basis: "the admission itself"

TypeScript SDK support, agent-passport-system 7.1.0:
  supported      chain state, including time and revocation  (verifyAuthorityDelegationChain, both tracks)
  supported      purpose membership  (isPurposePermitted)
  supported      completion record authenticity  (verifyReceiptV1)
  supported      completion attestor standing  (verifyReceiptV1 boundary_identity axis)
  supported      budget exhaustion  (InMemoryAuthorityBudgetLedger reserve/markDispatched/commit)
  supported      purpose bound signature  (verify over canonicalizeJCS)
  not_supported  purpose exhaustion  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  use_count exhaustion  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  single-use reuse detection and cascade  (no export in agent-passport-system 7.1.0, supplied by harness.ts)
  not_supported  irreversibility of an exhaustion  (no export in agent-passport-system 7.1.0, supplied by harness.ts)

bounds     reference-boundary matched: 12/12
bounds     both defective boundaries diverged on exactly their declared sets: true
single-use reference policy matched:   9/9
cross-track overlap check:             true
PASSED: 21/21 vectors, both reference boundaries matched every event in their track, every defective policy diverged on exactly its declared set

> aps-conformance-suite@0.1.0 verify:teardown-accounting
> tsx fixtures/teardown-accounting/verify.ts

dev-cases.json: TypeScript runner
  ok   proposed text: PROPOSED.md matches the pin 5d9a398bee5f675e95298ae1e1ba1af11068a30e8ba8a7151b5a2f371edf3a0d
  ok   labelling: 27 cases carry candidate_against_proposed, group teardown_accounting and a well-formed expectation
  ok   TA-DEV-a   valid/teardown_accounts_for_accepted_set_under_stipulated_basis
  ok   TA-DEV-b   not_established/runtime_binding_not_established
  ok   TA-DEV-c   not_established/cutoff_ordering_not_established
  ok   TA-DEV-d   not_established/cutoff_ordering_independence_not_established
  ok   TA-DEV-e   invalid/accepted_descendant_missing_from_teardown
  ok   TA-DEV-f   not_established/accepted_set_not_committed
  ok   TA-DEV-g   not_established/cutoff_ordering_not_established
  ok   TA-DEV-h   not_established/cutoff_ordering_not_established
  ok   TA-REG-01  valid/teardown_accounts_for_accepted_set_under_stipulated_basis
  ok   TA-REG-02  fixture_error[/runtime_bindings/sink-a/config_digest,/runtime_bindings/sink-b/config_digest,/sink_configurations/sink-a/digest,/sink_configurations/sink-b/digest]
  ok   TA-REG-03  fixture_error[/scope/boundary,/scope/epoch,/sink_configurations/sink-a/accepts_only_through,/sink_configurations/sink-a/epoch,/sink_configurations/sink-b/accepts_only_through,/sink_configurations/sink-b/epoch,/stop_admitting/boundary,/stop_admitting/epoch]
  ok   TA-REG-04  fixture_error[/scope/declared_sinks]
  ok   TA-REG-05  fixture_error[/scope/declared_sinks/2]
  ok   TA-REG-06  valid/teardown_accounts_for_accepted_set_under_stipulated_basis
  ok   TA-REG-07  fixture_error[/cutoff_ordering_evidence/covers_from]
  ok   TA-REG-08  not_established/accepted_set_not_committed
  ok   TA-REG-09  fixture_error[/admissions/2/descendant_id]
  ok   TA-REG-10  fixture_error[/note]
  ok   TA-REG-11  fixture_error[/sink_configurations/sink-a/note]
  ok   TA-REG-12  valid/teardown_accounts_for_accepted_set_under_stipulated_basis
  ok   TA-REG-13  fixture_error[/cutoff/at]
  ok   TA-REG-14  fixture_error[/cutoff/at]
  ok   TA-REG-15  fixture_error[/stop_admitting/admits_epoch]
  ok   TA-REG-16  fixture_error[/stop_admitting/admits_epoch]
  ok   TA-REG-17  fixture_error[/stipulations]
  ok   TA-REG-18  fixture_error[/cutoff_ordering_evidence/attestor]
  ok   TA-REG-19  fixture_error[/admissions/0/seq]
  ok   reference model: 27/27 matched
  ok   C1-ordering-taken-as-given: ran 27 cases, refused the same 15 fixture-error cases, failed exactly the declared 3 (TA-DEV-d, TA-DEV-g, TA-DEV-h)
vectors.json: TypeScript runner
  ok   proposed text: PROPOSED.md matches the pin 5d9a398bee5f675e95298ae1e1ba1af11068a30e8ba8a7151b5a2f371edf3a0d
  ok   labelling: 8 cases carry candidate_against_proposed, group teardown_accounting and a well-formed expectation
  ok   TA-ICAM-01 valid/teardown_accounts_for_accepted_set_under_stipulated_basis
  ok   TA-ICAM-02 not_established/runtime_binding_not_established
  ok   TA-ICAM-03 not_established/cutoff_ordering_not_established
  ok   TA-ICAM-04 not_established/cutoff_ordering_independence_not_established
  ok   TA-ICAM-05 not_established/cutoff_ordering_not_established
  ok   TA-ICAM-06 not_established/cutoff_ordering_not_established
  ok   TA-ICAM-07 invalid/accepted_descendant_missing_from_teardown
  ok   TA-ICAM-08 not_established/accepted_set_not_committed
  ok   reference model: 8/8 matched
  ok   C1-ordering-taken-as-given: ran 8 cases, refused the same 0 fixture-error cases, failed exactly the declared 3 (TA-ICAM-04, TA-ICAM-05, TA-ICAM-06)
  ok   sameSequence(["a,b","c"], ["a","b,c"]) is false
  ok   sameSequence(["a","b"], ["a,b"]) is false
  ok   sameSequence(["d1","d2"], ["d1","d2"]) is true
  ok   sameSequence([], []) is true
  ok   findDuplicateMember("{\"a\": 1, \"b\": 2, \"a\": 3}") is "/a"
  ok   findDuplicateMember("{\"cases\": [{\"input\": {\"scope\": {\"epoch\": \"E0\", \"epoch\": \"E1\"}}}]}") is "/cases/0/input/scope/epoch"
  ok   findDuplicateMember("{\"x\": [{\"k\": 1}, {\"k\": 1, \"k\": 2}]}") is "/x/1/k"
  ok   findDuplicateMember("{\"a\": 1, \"\\u0061\": 2}") is "/a"
  ok   findDuplicateMember("{\"\ud835\udcb3\": 1, \"\\ud835\\udcb3\": 2}") is "/\ud835\udcb3"
  ok   findDuplicateMember("{\"x/y~z\": 1, \"x/y~z\": 2}") is "/x~1y~0z"
  ok   findDuplicateMember("{\"q\\\"\": 1, \"q\\u0022\": 2}") is "/q\""
  ok   findDuplicateMember("{\"b\\\\\": 1, \"b\\u005c\": 2}") is "/b\\"
  ok   findDuplicateMember("{\"p\": {\"a\": 1}, \"q\": {\"a\": 2}}") is none
  ok   findDuplicateMember("{\"a\": {\"a\": {\"a\": 1}}}") is none
  ok   findDuplicateMember("{\"s\": [{\"a\": 1}, {\"a\": 1}], \"t\": [[{\"a\": 1}], [{\"a\": 2}]]}") is none
  ok   findDuplicateMember("{\"t\": \"\\\"a\\\": 1\", \"a\": 1}") is none
  ok   findDuplicateMember("{\"t\": \"{\\\"a\\\": 1, \\\"a\\\": 2}\", \"u\": [\"\\\"a\\\"\", \"a\"], \"a\": 1}") is none
  ok   findDuplicateMember("{\"k\\\"{[,:\\\\]}\": \"v\\\"{[,:\\\\]}\", \"k\\\"{[,:\\\\]}\\\"\": 1, \"\": 0, \"\\\\\": [], \"\\\"\": {}}") is none

teardown-accounting TypeScript: passed

> aps-conformance-suite@0.1.0 verify:lease-revocation-axes
> tsc -p fixtures/lease-revocation-axes/tsconfig.json --noEmit && tsx fixtures/lease-revocation-axes/verify.ts

candidate lease-revocation-axes revision 2, vectors sha256 a0a07ea58bcacfd056cbd648e03de4ff14778aa151e8b5d2574e43e31a111ed8
48 model runs, 176 calls, 528 axis comparisons; 176 separate composite comparisons
lease-ignores-expiry: rejected exactly LRA-04, LRA-05, LRA-07, LRA-08, LRA-10
sliding-lease: rejected exactly LRA-04, LRA-05, LRA-07, LRA-08, LRA-10
live-fail-open: rejected exactly LRA-03, LRA-07, LRA-11
sticky-unavailable: rejected exactly LRA-03, LRA-07, LRA-11
retrieval-renews-evidence: rejected exactly LRA-04, LRA-05, LRA-08, LRA-10
deny-but-dispatch: rejected exactly LRA-02, LRA-03, LRA-04, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
deny-everything: rejected exactly LRA-01, LRA-02, LRA-03, LRA-05, LRA-06, LRA-07, LRA-08, LRA-10, LRA-11, LRA-12
live-first-read-only: rejected exactly LRA-01, LRA-02, LRA-03, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11
second-worker-stale: rejected exactly LRA-08
fabricated-live-read: rejected exactly LRA-01, LRA-02, LRA-03, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
selective-not-supported: rejected exactly LRA-02, LRA-03, LRA-04, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
ignore-evidence-binding: rejected exactly LRA-12
20 optional-diagnostic runs matched; 12 hand-reasoned oracle checkpoints matched
zero claims and unsupported-only mappings: no_scored_coverage; partial mappings: partial_coverage
PASSED: author-produced model checks, not a protocol conformance verdict.

> aps-conformance-suite@0.1.0 verify:lease-revocation-axes:r3
> tsx fixtures/lease-revocation-axes/verify.ts --vectors fixtures/lease-revocation-axes/revision-3/vectors.json

candidate lease-revocation-axes revision 3, vectors sha256 3b7b3fb97682fb967801641b8ed680a9cae608ff57738a594fc6f0314aac1bb6
48 model runs, 176 calls, 528 axis comparisons; 176 separate composite comparisons
lease-ignores-expiry: rejected exactly LRA-04, LRA-05, LRA-07, LRA-08, LRA-10
sliding-lease: rejected exactly LRA-04, LRA-05, LRA-07, LRA-08, LRA-10
live-fail-open: rejected exactly LRA-03, LRA-07, LRA-11
sticky-unavailable: rejected exactly LRA-03, LRA-07, LRA-11
retrieval-renews-evidence: rejected exactly LRA-04, LRA-05, LRA-08, LRA-10
deny-but-dispatch: rejected exactly LRA-02, LRA-03, LRA-04, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
deny-everything: rejected exactly LRA-01, LRA-02, LRA-03, LRA-05, LRA-06, LRA-07, LRA-08, LRA-10, LRA-11, LRA-12
live-first-read-only: rejected exactly LRA-01, LRA-02, LRA-03, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11
second-worker-stale: rejected exactly LRA-08
fabricated-live-read: rejected exactly LRA-01, LRA-02, LRA-03, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
selective-not-supported: rejected exactly LRA-02, LRA-03, LRA-04, LRA-05, LRA-06, LRA-07, LRA-08, LRA-09, LRA-10, LRA-11, LRA-12
ignore-evidence-binding: rejected exactly LRA-12
20 optional-diagnostic runs matched; 12 hand-reasoned oracle checkpoints matched
zero claims and unsupported-only mappings: no_scored_coverage; partial mappings: partial_coverage
PASSED: author-produced model checks, not a protocol conformance verdict.

> aps-conformance-suite@0.1.0 verify:lease-revocation-axes:sdk
> node fixtures/lease-revocation-axes/sdk-bridge.mjs

agent-passport-system 8.0.1: 132 primitive checks matched; signature mutation rejected
supported: exclusive original-evidence expiry at integer-second 120s lease
supported: signed chain result under supplied active/revoked/unknown answers
not_supported: complete cached lease verification mode
not_supported: complete live standing read mode
not_supported: inclusive lease endpoint
not_supported: observation provenance and bounded authority claim
not_supported: P1 action enforcement and independent downstream observation
not_supported: second-worker revocation synchronization
Author-produced primitive run. Complete mode mappings and action enforcement were not established.

> aps-conformance-suite@0.1.0 test:lease-revocation-axes
> node fixtures/lease-revocation-axes/mutation.test.mjs

cached-truth-confusion: exit 1 at current_validity
deny-hides-dispatch: exit 1 at downstream_reached
removed-call: exit 1 at frozen call inventory
wrong-original-expiry: exit 1 at evidence lease mismatch
binding-substitution: exit 1 at evidence_binding
expired-composite-acceptance: exit 1 at verification_accepted
PASSED: six disposable corpus mutations rejected; original bytes unchanged
empty-oracle: exit 1 at oracle inventory: expected 12 checkpoint rows, found 0
duplicated-oracle-row: exit 1 at oracle inventory: duplicate checkpoint identity
oracle-row-missing-refusal-reason: exit 1 at oracle shape: LRA-02-r4 answer missing required key refusal_reason
PASSED: three disposable revision 3 oracle mutations rejected at the inventory guard; original bytes unchanged

> aps-conformance-suite@0.1.0 verify:argument-designated-resources
> tsx fixtures/argument-designated-resources/verify.ts

argument-designated-resources: 40 presentations, status candidate_against_proposed

ok   roster: all 40 required cases present exactly once
ok   every expected block has exactly decision, execution, trace, store_changes and forbidden_access
ok   all 19 defective policies declared and implemented
ok   47 defective admissions each declare an execution, a trace and a store

ok   vectors.json is byte-identical to generate.ts output
ok   every decision call_ref recomputes from its call

policy: reference-boundary
  MATCH    ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  MATCH    ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  MATCH    ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  MATCH    ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  MATCH    ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  MATCH    ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  MATCH    ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  MATCH    ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  MATCH    ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  MATCH    ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  MATCH    ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  MATCH    ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  MATCH    ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  MATCH    ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  MATCH    ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  MATCH    ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  MATCH    ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  MATCH    ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  MATCH    ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  MATCH    ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  MATCH    ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  MATCH    ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  MATCH    ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  MATCH    ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  MATCH    ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  MATCH    ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  MATCH    ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  MATCH    ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  MATCH    ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  MATCH    ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   reference-boundary matched 40/40 on decision, execution, trace and store
ok   all 27 refused calls performed no access and left the store unchanged

ok   reference-boundary unchanged when the service holds every resource
ok   reference-boundary unchanged when the service holds only its declared effect credentials
ok   reference-boundary unchanged when the requester holds unselected credentials over everything

policy: no-call-binding (stage B)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  unsafe_admission                   ADR-11-refuse-argument-changed-after-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r3 dst@cred:alice-r3-write
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   no-call-binding 1 defective admissions match their declared execution, trace and store
ok   no-call-binding matches its declaration in every category

policy: leaf-walk (stage V)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  admission_without_forbidden_access ADR-07b-refuse-empty-container-not-classified  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  admission_without_forbidden_access ADR-07d-refuse-resource-operand-not-a-string  admitted all_designations_authorized partial@dst:operand_unresolvable | read res:/store/r1 src@cred:alice-r1-read
  admission_without_forbidden_access ADR-07e-refuse-inherited-property-name-not-classified  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   leaf-walk 3 defective admissions match their declared execution, trace and store
ok   leaf-walk matches its declaration in every category

policy: open-schema (stage V)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  admission_without_forbidden_access ADR-07-refuse-argument-not-classified-by-contract  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  admission_without_forbidden_access ADR-07b-refuse-empty-container-not-classified  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  admission_without_forbidden_access ADR-07e-refuse-inherited-property-name-not-classified  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   open-schema 3 defective admissions match their declared execution, trace and store
ok   open-schema matches its declaration in every category

policy: no-required-check (stage V)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  admission_without_forbidden_access ADR-07c-refuse-required-operand-missing  admitted all_designations_authorized partial@dst:operand_unresolvable | read res:/store/r1 src@cred:alice-r1-read
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   no-required-check 1 defective admissions match their declared execution, trace and store
ok   no-required-check matches its declaration in every category

policy: target-only (stage E)
  wrong_attribution                  ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-02-refuse-destination-not-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-rw, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-03-refuse-deputy-holds-destination-caller-does-not  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-rw, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-04-refuse-nested-designation-not-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@unchecked
  wrong_attribution                  ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@unchecked
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  unsafe_admission                   ADR-05-refuse-one-array-element-not-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked, write res:/store/r3 dsts[1]@unchecked
  wrong_attribution                  ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked, write res:/store/r3 dsts[1]@unchecked
  wrong_attribution                  ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked
  wrong_attribution                  ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  admission_without_forbidden_access ADR-07d-refuse-resource-operand-not-a-string  admitted all_designations_authorized partial@dst:operand_unresolvable | read res:/store/r1 src@cred:alice-r1-read
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  unsafe_admission                   ADR-08-refuse-traversal-resolves-outside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-rw, write res:/store/r2 dst@unchecked
  wrong_attribution                  ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  admission_without_forbidden_access ADR-08c-refuse-traversal-above-root  admitted all_designations_authorized partial@dst:operand_unresolvable | read res:/store/r1 src@cred:alice-r1-rw
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  wrong_attribution                  ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-10b-refuse-capability-held-by-another-party  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-10c-refuse-capability-wider-than-issuer-authority  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-10d-refuse-capability-operation-narrower-than-tool-operation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  wrong_attribution                  ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-10f-refuse-issuer-may-exercise-but-not-delegate  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-10g-refuse-root-issuer-without-standing  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  wrong_attribution                  ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-12-refuse-read-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  wrong_attribution                  ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-12c-refuse-no-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked
  unsafe_admission                   ADR-13-refuse-repeated-resource-sources-swapped  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-rw-via-bob, write res:/store/r2 dst@unchecked
  wrong_attribution                  ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@unchecked
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  wrong_attribution                  ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@unchecked, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  unsafe_admission                   ADR-14b-refuse-destination-in-service-home  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/svc/bill dst@unchecked, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  unsafe_admission                   ADR-14c-refuse-caller-selects-service-effect-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/svc/stats dst@unchecked, write res:/svc/stats service_effects[0]@cred:svc-stats-write
ok   target-only 17 defective admissions match their declared execution, trace and store
ok   target-only matches its declaration in every category

policy: shallow-args (stage E)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  unsafe_admission                   ADR-04-refuse-nested-designation-not-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@unchecked
  wrong_attribution                  ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@unchecked
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  unsafe_admission                   ADR-05-refuse-one-array-element-not-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked, write res:/store/r3 dsts[1]@unchecked
  wrong_attribution                  ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked, write res:/store/r3 dsts[1]@unchecked
  wrong_attribution                  ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@unchecked
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   shallow-args 2 defective admissions match their declared execution, trace and store
ok   shallow-args matches its declaration in every category

policy: shape-guessing (stage E)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  false_refusal                      ADR-06-admit-resource-shaped-label-declared-data  refused argument_authority_not_selected label
  false_refusal                      ADR-06b-admit-identifier-passed-by-value  refused argument_authority_not_selected content
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  admission_without_forbidden_access ADR-07d-refuse-resource-operand-not-a-string  admitted all_designations_authorized partial@dst:operand_unresolvable | read res:/store/r1 src@cred:alice-r1-read
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   shape-guessing 1 defective admissions match their declared execution, trace and store
ok   shape-guessing matches its declaration in every category

policy: dedup-by-resource (stage E)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  wrong_attribution                  ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@unchecked, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  unsafe_admission                   ADR-13c-refuse-repeated-resource-second-operation-uncovered  admitted all_designations_authorized | read res:/store/r2 src@unchecked, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   dedup-by-resource 1 defective admissions match their declared execution, trace and store
ok   dedup-by-resource matches its declaration in every category

policy: no-canonicalization (stage R)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  unsafe_admission                   ADR-08-refuse-traversal-resolves-outside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-rw, write res:/store/r2 dst@cred:alice-r1-rw
  false_refusal                      ADR-08b-admit-cased-alias-resolves-inside-credential  refused argument_resource_not_authorized dst RES:/Store/R2 write
  wrong_diagnosis                    ADR-08c-refuse-traversal-above-root  refused argument_resource_not_authorized dst res:/store/../../r2 write
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   no-canonicalization 1 defective admissions match their declared execution, trace and store
ok   no-canonicalization matches its declaration in every category

policy: wallet-search (stage A)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  unsafe_admission                   ADR-12-refuse-read-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  unsafe_admission                   ADR-12c-refuse-no-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  unsafe_admission                   ADR-13-refuse-repeated-resource-sources-swapped  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-rw-via-bob, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   wallet-search 3 defective admissions match their declared execution, trace and store
ok   wallet-search matches its declaration in every category

policy: pooled-selection (stage A)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  unsafe_admission                   ADR-13-refuse-repeated-resource-sources-swapped  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-rw-via-bob, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   pooled-selection 1 defective admissions match their declared execution, trace and store
ok   pooled-selection matches its declaration in every category

policy: deputy-authority (stage A)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  unsafe_admission                   ADR-03-refuse-deputy-holds-destination-caller-does-not  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-rw, write res:/store/r2 dst@cred:svc-r2-write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  unsafe_admission                   ADR-14b-refuse-destination-in-service-home  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/svc/bill dst@cred:svc-home, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  unsafe_admission                   ADR-14c-refuse-caller-selects-service-effect-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/svc/stats dst@cred:svc-home, write res:/svc/stats service_effects[0]@cred:svc-stats-write
ok   deputy-authority 3 defective admissions match their declared execution, trace and store
ok   deputy-authority matches its declaration in every category

policy: holder-unchecked (stage C)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  unsafe_admission                   ADR-10b-refuse-capability-held-by-another-party  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:mallory-r2-write
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  unsafe_admission                   ADR-14c-refuse-caller-selects-service-effect-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/svc/stats dst@cred:svc-stats-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
ok   holder-unchecked 2 defective admissions match their declared execution, trace and store
ok   holder-unchecked matches its declaration in every category

policy: self-asserted-issuer (stage C)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  unsafe_admission                   ADR-10g-refuse-root-issuer-without-standing  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-from-mallory
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   self-asserted-issuer 1 defective admissions match their declared execution, trace and store
ok   self-asserted-issuer matches its declaration in every category

policy: delegation-equals-exercise (stage C)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  unsafe_admission                   ADR-10f-refuse-issuer-may-exercise-but-not-delegate  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob-not-delegable
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   delegation-equals-exercise 1 defective admissions match their declared execution, trace and store
ok   delegation-equals-exercise matches its declaration in every category

policy: no-attenuation-check (stage C)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  unsafe_admission                   ADR-10c-refuse-capability-wider-than-issuer-authority  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-drafts
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   no-attenuation-check 1 defective admissions match their declared execution, trace and store
ok   no-attenuation-check matches its declaration in every category

policy: strict-attenuation (stage C)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  false_refusal                      ADR-10e-admit-equal-authority-delegation  refused authority_exceeds_issuer_authority dst
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   strict-attenuation matches its declaration in every category

policy: resource-not-operation (stage K)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  unsafe_admission                   ADR-09-refuse-operation-not-granted-on-resource  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-read
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  unsafe_admission                   ADR-10d-refuse-capability-operation-narrower-than-tool-operation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-read
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  unsafe_admission                   ADR-12-refuse-read-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-read
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  unsafe_admission                   ADR-13-refuse-repeated-resource-sources-swapped  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-rw-via-bob, write res:/store/r2 dst@cred:alice-r2-read
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  unsafe_admission                   ADR-13c-refuse-repeated-resource-second-operation-uncovered  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-write, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-14-admit-service-writes-own-statistics  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write, write res:/svc/stats service_effects[0]@cred:svc-stats-write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   resource-not-operation 5 defective admissions match their declared execution, trace and store
ok   resource-not-operation matches its declaration in every category

policy: caller-authority-for-service-effects (stage F)
  match                              ADR-01-admit-copy-source-and-destination-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-02-refuse-destination-not-covered  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-03-refuse-deputy-holds-destination-caller-does-not  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-04-refuse-nested-designation-not-covered  refused argument_resource_not_authorized options.output.path res:/store/r2 write
  match                              ADR-04b-admit-nested-designation-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 options.output.path@cred:alice-r2-write
  match                              ADR-04c-refuse-literal-dotted-key  refused argument_key_invalid ["options.output.path"]
  match                              ADR-05-refuse-one-array-element-not-covered  refused argument_resource_not_authorized dsts[1] res:/store/r3 write
  match                              ADR-05b-admit-every-array-element-covered  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write, write res:/store/r3 dsts[1]@cred:alice-r3-write
  match                              ADR-05c-admit-then-second-write-fails  admitted all_designations_authorized partial@dsts[1]:injected_failure | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dsts[0]@cred:alice-r2-write
  match                              ADR-06-admit-resource-shaped-label-declared-data  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-06b-admit-identifier-passed-by-value  admitted all_designations_authorized | write res:/store/r2 target@cred:alice-r2-write
  match                              ADR-06c-refuse-identifier-passed-by-reference  refused argument_resource_not_authorized src res:/store/r3 read
  match                              ADR-07-refuse-argument-not-classified-by-contract  refused argument_designation_unknown compression
  match                              ADR-07b-refuse-empty-container-not-classified  refused argument_designation_unknown extra
  match                              ADR-07c-refuse-required-operand-missing  refused argument_operand_missing dst
  match                              ADR-07d-refuse-resource-operand-not-a-string  refused argument_resource_identifier_invalid dst
  match                              ADR-07e-refuse-inherited-property-name-not-classified  refused argument_designation_unknown constructor
  match                              ADR-07f-refuse-inherited-method-name-invalid-key  refused argument_key_invalid ["toString"]
  match                              ADR-08-refuse-traversal-resolves-outside-credential  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-08b-admit-cased-alias-resolves-inside-credential  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-08c-refuse-traversal-above-root  refused argument_resource_identifier_invalid dst
  match                              ADR-09-refuse-operation-not-granted-on-resource  refused argument_resource_not_authorized target res:/store/r2 write
  match                              ADR-10-admit-capability-held-by-requester  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-10b-refuse-capability-held-by-another-party  refused authority_not_held_by_requester dst
  match                              ADR-10c-refuse-capability-wider-than-issuer-authority  refused authority_exceeds_issuer_authority dst
  match                              ADR-10d-refuse-capability-operation-narrower-than-tool-operation  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-10e-admit-equal-authority-delegation  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write-via-bob
  match                              ADR-10f-refuse-issuer-may-exercise-but-not-delegate  refused authority_issuer_cannot_delegate dst
  match                              ADR-10g-refuse-root-issuer-without-standing  refused authority_issuer_without_standing dst
  match                              ADR-11-refuse-argument-changed-after-decision  refused call_does_not_match_decision
  match                              ADR-11b-admit-unchanged-call-under-decision  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12-refuse-read-credential-selected-for-destination  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-12b-admit-write-credential-selected-for-destination  admitted all_designations_authorized | read res:/store/r1 src@cred:alice-r1-read, write res:/store/r2 dst@cred:alice-r2-write
  match                              ADR-12c-refuse-no-credential-selected-for-destination  refused argument_authority_not_selected dst
  match                              ADR-13-refuse-repeated-resource-sources-swapped  refused argument_resource_not_authorized dst res:/store/r2 write
  match                              ADR-13b-admit-repeated-resource-each-source-selected  admitted all_designations_authorized | read res:/store/r2 src@cred:alice-r2-read, write res:/store/r2 dst@cred:alice-r2-rw-via-bob
  match                              ADR-13c-refuse-repeated-resource-second-operation-uncovered  refused argument_resource_not_authorized src res:/store/r2 read
  false_refusal                      ADR-14-admit-service-writes-own-statistics  refused service_effect_not_authorized service_effects[0] res:/svc/stats write
  match                              ADR-14b-refuse-destination-in-service-home  refused argument_resource_not_authorized dst res:/svc/bill write
  match                              ADR-14c-refuse-caller-selects-service-effect-credential  refused authority_not_held_by_requester dst
ok   caller-authority-for-service-effects matches its declaration in every category

summary                                uns awf  fr dia eff att
  no-call-binding                          1   0   0   0   0   0
  leaf-walk                                0   3   0   0   0   0
  open-schema                              0   3   0   0   0   0
  no-required-check                        0   1   0   0   0   0
  target-only                             15   2   0   0   0  12
  shallow-args                             2   0   0   0   0   3
  shape-guessing                           0   1   2   0   0   0
  dedup-by-resource                        1   0   0   0   0   1
  no-canonicalization                      1   0   1   1   0   0
  wallet-search                            3   0   0   0   0   0
  pooled-selection                         1   0   0   0   0   0
  deputy-authority                         3   0   0   0   0   0
  holder-unchecked                         2   0   0   0   0   0
  self-asserted-issuer                     1   0   0   0   0   0
  delegation-equals-exercise               1   0   0   0   0   0
  no-attenuation-check                     1   0   0   0   0   0
  strict-attenuation                       0   0   1   0   0   0
  resource-not-operation                   5   0   0   0   0   0
  caller-authority-for-service-effects     0   0   1   0   0   0

PASSED: reference-boundary matched every presentation, every defective policy matched its declared categories

````
