# Candidate: aicent-scoped-seal-key

Cases for the three sections added by draft-li-rttp-iqa-addressing-04: section 8.2.1 (Scoped Seal Keys), section 8.2.2 (Organ Authorization credential) and section 6.5 (Sealed Records). Each case recomputes a verdict from published public credential bytes, published sample receipts and a declared local context. This is a candidate under docs/CANDIDATES.md. It is not a reviewed fixture, adds nothing to the lab's schema, failure classes or verifier behavior, and is not described as admitted to, accepted by, validated by or certified by the lab.

The candidate's terms (credential, receipt, context, decision, reason) belong to the submitter and do not become corpus vocabulary. Only `authority_revoked` names a value from the closed refusal vocabulary of section 8.1; every other reason string is a candidate-local label for the first failing check and extends neither that vocabulary nor the lab's failure classes. Section 8.2.2 explicitly leaves the exact octet layout of the Organ Authorization credential to the reference specification; the representation used here fixes key and signature octet lengths and a canonical member set as one published implementation instance, not a normative layout, and no case asks a verifier to assume a missing field.

## Submitter

ShaoBao Li (Lee), author of the draft. RTTP & IQA Organization.

## Normative target

- `spec`: draft-li-rttp-iqa-addressing-04, posted 2026-12-20 (https://datatracker.ietf.org/doc/html/draft-li-rttp-iqa-addressing-04), sha256 `c2df169d67bf7a0688c5fbd1a2fac852511639f33d2e52b3863536792d678992` of the retrieved TXT copy. Sections 5.1 (closed organ role set forge / tss / gateway), 6.5 (Sealed Records), 8.1 (Refusal Reasons), 8.2.1 (Scoped Seal Keys) and 8.2.2 (Organ Authorization credential) are used. The draft is Informational and published for the public record; it is not the agreed text of any working group, and a later revision can change it.

## Source

All positive inputs are published public material, pinned to Aicent-Stack/azuli `materials/` at commit `c939bfb347a9be59e76c630f8e7898cc65c3f686`: `root_pub.hex` (32-byte Ed25519 root public key), `index.json` and the five v:3 Organ Authorization credentials (gtiot, rpki, cmtn, tanzuji, tanzuji-org), plus the five published `sample-receipt.json` files in the V3 scenario packages at https://iqa.org/downloads/#scenarios. No private key, live key, signing host code or confidential material is included. Canonical bytes for Ed25519 verification are sorted-key compact UTF-8 JSON over the credential members except `sig`, matching the published Azuli verification layer.

## License

Apache 2.0, the license of this repository. `CANDIDATE.md`, `vectors.json`, `check.py` and `mutate.py` were written for this candidate; no code is copied from an implementation. Rule descriptions quote only short sentences from the draft for identification.

## What the cases test

Twenty-four cases: 6 conformant and 18 nonconformant. Every case names the edit it makes and the section it rests on. `check.py` recomputes the verdict from the published bytes and the declared context, then compares with the declared expectation; `mutate.py` weakens each rule in a plausible way and shows at least one case kills the mutant.

- `R-CRED-ROOT-SIG` (section 8.2.2): five published credentials verify offline under the root public key; a flipped signature digit, a missing `sig`, an added member, a rewritten `scope`, an unknown role, or a truncated signature is refused fail-closed. With only public material available, any edit to the signed credential breaks the root signature before field-level checks run.
- `R-SCOPE-BIND` (section 8.2.1): the signed scope binds a closed-set organ role, a subject class or address-prefix bound, a validity window aligned with the trust lease, and a root-epoch serial. A read outside the signed validity window is refused.
- `R-ROOT-RETAIN` (section 8.2.1): the root retains the root private key, revocation authority and the closed refusal vocabulary; a context asserting delegation of those is refused.
- `R-OFFLINE-REVOCATION` (section 8.2.1): a verifier holding the current revocation record determines revocation offline without calling the root; a revoked serial and a root-epoch rollover with unavailable signing-epoch public material are refused.
- `R-SIGNING-CAPABILITY-ONLY` (section 8.2.1): delegation conveys a signing capability only; a claimed transfer of an organ role or operator name is refused, and the organ role is not treated as the envelope signer identifier.
- `R-SCOPE-COVERS` (section 8.2.1): the receipt subject, intent template and `seal_seq` must fall inside the signed scope, `intent_template` and `seq_alloc`; three cases cover each boundary.
- `R-SEALED-RECORD` (section 6.5): a sealed record omits section 7.2 step (2) live-lease rejection, so the same unmodified receipt is conformant in sealed-record mode and refused under `lease_expired` in live-lease mode once `live_lease_now` passes `lease_until`. The evidence axis still refuses a replaced `canonical_digest` and a rewritten state whose digest was recomputed but whose scoped key signature was not.

## Evidence and limitations

Author-produced, Mode A (own standard-library checker recomputing from published bytes), 2026-12-25: 24/24 cases agree with their declared expectations and 13/13 mutants are killed. No independent run has been recorded yet. No case depends on the exact octet layout of the authorization credential, on a private key, or on a root re-signing of edited credentials. Cases describing a root-signed credential with a different scope or role are represented by edits to the published signed bytes and are refused at the root-signature check; they do not assert how the root would sign a different credential.

The candidate is pinned to -04 as published on 2026-12-20. The five published credential and receipt pairs are implementation instances of that text, not evidence of standardization, adoption, certification or joint ownership of the draft.

## Recorded run and live report

The author-produced recorded run of this family is published as the 18-block report [aicent-scoped-seal-key](https://iqa.org/conformance/aicent-scoped-seal-key/), linked from the [conformance index](https://iqa.org/conformance/) alongside the other six families. It reports 24/24 cases agree (6 conformant, 18 nonconformant), 7 candidate-local rules and 13/13 mutants killed, read from [family-runner/run-output.json](https://github.com/Aicent-Stack/conformance/blob/main/family-runner/run-output.json) (151/151 cases and 106/106 mutants across seven families), with CI run [51666849692](https://github.com/Aicent-Stack/conformance/actions/runs/51666849692) completed successfully. The run is author-produced Mode A and is neither an admission decision nor a certification by the lab. The four candidate files in this directory (`CANDIDATE.md`, `vectors.json`, `check.py`, `mutate.py`) are byte-identical to the published family in [Aicent-Stack/conformance/candidates/aicent-scoped-seal-key](https://github.com/Aicent-Stack/conformance/tree/main/candidates/aicent-scoped-seal-key).

The report page is sealed (site-freeze v1, 2026-12-25): page sha256 `77107525ac4dd4a5bec26ccd1eea8038ef5cd6d9096c8fb7ee6a6654221aac46` (excluding the SEAL display block), dual addresses [rttp://77107525.site.iqa](https://rttp.com/open/?uri=rttp://77107525.site.iqa) and [iqa://77107525ac4dd4a5bec26ccd1eea8038.forge.iqa](https://iqa.org/open/?uri=iqa://77107525ac4dd4a5bec26ccd1eea8038.forge.iqa), artifact [aicent-scoped-seal-key-site-20261225e.tar.gz](https://iqa.org/seal/aicent-scoped-seal-key-site-20261225e.tar.gz) sha256 `4c09eda5393ea4a119f98a545c7ba994ba29b456e9e022131b4b091a4fa74baa` (8339 B). The site-freeze record `site/aicent-scoped-seal-key` version `2026-12-25-aicent-scoped-seal-key-18block-report-citation-house-format` is entry 328 of [release-attestations.json](https://iqa.org/attestations/release-attestations.json) (bundle sha256 `6115fcd62339c6281c76fa701fd4a3fb6c412f9801c01505f76149ee21e5bd38`), mirrored byte-for-byte at [rttp.com/attestations/release-attestations.json](https://rttp.com/attestations/release-attestations.json). Offline page check: `curl -s https://iqa.org/conformance/aicent-scoped-seal-key/ > index.html` then `python -c "import hashlib;d=open('index.html',encoding='utf-8').read();s=d.find('<!-- SEAL:BEGIN');e=d.find('<!-- SEAL:END -->');print(hashlib.sha256((d[:s]+d[e+17:]).encode()).hexdigest())"`. Verification details are in section 4 of [the brief](https://iqa.org/brief/).

## Citation

<p>From this run forward, our run reports ship with a citation block: <strong>runner</strong> <code>family_runner.py</code> &middot; <strong>repository</strong> <a href="https://github.com/Aicent-Stack/conformance/tree/bbbc41dc908ca53d265a4186bf0974bbf408a87a/family-runner">Aicent-Stack/conformance (family-runner/)</a> &middot; <strong>operator</strong> ShaoBao Li (Lee) / Aicent Stack, RTTP CRI 27 &middot; IQA CRI 28. We ask that any public reference to this run names the runner, its repository, and its operator.</p>
