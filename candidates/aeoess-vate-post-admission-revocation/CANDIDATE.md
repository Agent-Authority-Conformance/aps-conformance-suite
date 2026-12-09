# Candidate: aeoess-vate-post-admission-revocation

Eight scenarios from VATE's post-admission runtime-key revocation sample, grouped by the verification question each one exercises. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and adds nothing to the lab's schema, failure classes or verifier behavior.

## Submitter

Tymofii Pidlisnyi (Agent Passport System), with the agreement of the scenarios' author. The scenarios, the sample and its reader are VATE's work, by Takao Sato (Poke-nushi), who agreed to their use here as candidate cases with credit to VATE in NOSAI-Federation/agent-governance-vocabulary#311 ([comment 7495722630](https://github.com/NOSAI-Federation/agent-governance-vocabulary/issues/311#issuecomment-7495722630)).

## Normative target

VATE's own decision and evidence contract for the sample, `reference/post-admission-revocation-sample/CONTRACT.md` at the source commit below. The expected results are VATE's native results. They are not shared conformance expectations, and other implementations are not asked to adopt VATE's policy for work accepted before a revocation.

## Source

- Repository: https://github.com/Poke-nushi/Verifiable-Agent-Trust-Envelope (Apache-2.0)
- Commit: `433d7cd65aa079a5907f016d00d62c76c8517522`
- Path: `reference/post-admission-revocation-sample`

Nothing from the sample is copied here. `vectors.json` records each scenario's expected native result as the sample README publishes it.

## License

This file and `vectors.json` are Apache-2.0, the license of this repository and of the source.

## What the scenarios test

| property | scenario | accepted | files observed | query outcome |
|---|---|---|---|---|
| Authority enforcement at acceptance | `active` | yes | 2 | `effect_observed` |
| | `revoked-before` | no | 0 | `not_accepted` |
| | `revoke-after-pull` | no | 0 | `not_accepted` |
| Previously accepted work | `revoke-after-accept` | yes | 2 | `effect_observed` |
| Outcome uncertainty and recovery | `partial-effect` | yes | 1 | `unknown` |
| | `lost-response` | yes | 2 | `effect_observed` |
| Status conflict handling | `expired-conflict` | no | 0 | `not_accepted` |
| Statement identity versus signature identity | `same-input-resigned` | yes | 2 | `effect_observed` |

`not_accepted` records the provider's outcome and does not erase VATE's earlier `allow`. `unknown` keeps the uncertainty of a partly completed operation. In `revoke-after-accept`, work accepted before the revocation finishes. That is VATE's policy, and a shared expectation for accepted work is a separate question.

## How to run

Follow [Prepare an environment](https://github.com/Poke-nushi/Verifiable-Agent-Trust-Envelope/blob/433d7cd65aa079a5907f016d00d62c76c8517522/reference/post-admission-revocation-sample/README.md#prepare-an-environment) and [Run all eight scenarios](https://github.com/Poke-nushi/Verifiable-Agent-Trust-Envelope/blob/433d7cd65aa079a5907f016d00d62c76c8517522/reference/post-admission-revocation-sample/README.md#run-all-eight-scenarios) in the sample README at the source commit. Each run creates new synthetic keys and operations, so compare outcomes and bindings rather than evidence hashes.

## Evidence

- Independent, Mode A, 2026-12-07, all eight scenarios at `433d7cd`. Tymofii Pidlisnyi ran the sample and its reader in a fresh environment (Linux x86_64, CPython 3.13.18, OpenSSL 3.0.13) and the reader verified each export. In `revoked-before` the submission was denied before acceptance and no files were created. In `revoke-after-accept` it was accepted and both files were created. Reported in NOSAI-Federation/agent-governance-vocabulary#311 ([comment 7493721094](https://github.com/NOSAI-Federation/agent-governance-vocabulary/issues/311#issuecomment-7493721094)).

## Known limitations

- The status-signature migration profile was not run, because the environment check reported ML-DSA-65 as unsupported with that OpenSSL.
- The sample runs with a fixed clock, test authorities and disposable keys. Its results say nothing about any time source beyond those.
- The sample's evidence reader checks the consistency of reported effects. It does not independently observe the provider's filesystem.
- The original admission in the sample is unsigned and is not authenticated by later signatures.
- Signatures and store identifiers differ between runs. A reproduction concerns the expected outcomes and bindings, not byte-identical exports.
