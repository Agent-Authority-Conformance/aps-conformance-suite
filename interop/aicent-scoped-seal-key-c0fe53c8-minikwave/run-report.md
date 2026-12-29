# aicent-scoped-seal-key-c0fe53c8-minikwave

Run record for the `aicent-scoped-seal-key` candidate checker, by Minik Kim (@minikwave), Blockwave Labs. The candidate is under review in #303 and isn't merged.

| field | value |
|---|---|
| who ran it | Minik Kim (@minikwave), Blockwave Labs |
| date | first run 2026-12-26. The output below is from a rerun of the same files on 2026-12-27 KST |
| run mode | A, reproduction with the candidate's own checker |
| implementation | `check.py` and `mutate.py` in `candidates/aicent-scoped-seal-key/` of `Aicent-Stack/conformance` at `c0fe53c8208a0b1b06dad21810e4bbf0fa4e8942` |
| corpus reference | #303 at `1ad73c77e8dd55899a66133353e6bea09eba0aef`, as the runner states it. The files he ran are the `c0fe53c8` files |
| result | 33 of 33 cases agree. 14 of 14 mutants are killed |
| environment | Python 3.12.16, standard library only, Linux x86_64 |
| author-produced or independent | independent. The runner wrote neither the vectors, the claim inputs nor the checker |
| source | [#304](https://github.com/Agent-Authority-Conformance/aps-conformance-suite/issues/304), captured 2026-12-29, body sha256 `7e96b020e38ff4e43d41c798d395dcb95c620ee2719789357a5f520bd6a05b27` without the final newline |

## Limits

- The run covers revision 2 of the candidate, with 33 cases. #303 has since moved to a revision with 42 cases, which this record doesn't cover.
- Mode A reruns the author's checker, so it isn't a second implementation.
- @aeoess prepared this record and hasn't rerun the checker. The SHA-256 values of the three files at `c0fe53c8` were recomputed and match the runner's.
- The record isn't an endorsement of the candidate or of draft-li-rttp-iqa-addressing-04.

## The runner's report, verbatim

### Who ran it

Minik Kim (@minikwave), Blockwave Labs

### Date

2026-12-26

### Run mode

A: reproduction, this repository's runner in my environment

### Implementation name

aicent-scoped-seal-key candidate checker: `check.py` (standard-library-only RFC 8032 Ed25519 verifier, 33 declared cases) with `mutate.py` (14 mutants)

### Implementation repo and commit or version

Aicent-Stack/conformance at commit `c0fe53c8208a0b1b06dad21810e4bbf0fa4e8942`, path `candidates/aicent-scoped-seal-key/`: https://github.com/Aicent-Stack/conformance/tree/c0fe53c8208a0b1b06dad21810e4bbf0fa4e8942/candidates/aicent-scoped-seal-key | SHA-256 of the files executed: `check.py` `4ac72e51daaea7514383b63334c693a4c286044293bcd434ec0c959aae1c2710`, `vectors.json` `4176eb51c32e38723e423b41a1c8002a22e6ffb99f34ec1d05ec47ca6473574f`, `mutate.py` `02836888aaf1595027712c90fb4ae20c409df62a32d2652cfd84a008b20041c0` | At PR #303 head `1ad73c77e8dd55899a66133353e6bea09eba0aef`, `check.py` and `mutate.py` are identical to these pins; `vectors.json` there (sha256 `9da4ddc82d3d9b0cc1b1e48839d35f55d3194939df679b9abf25bfc2c5909566`) differs only in the `edit` text of case SS-N19 ("absence is not a supplied value..." vs "absence is not checked-empty...") and gives the same results (Tymofii Pidlisnyi, 2026-12-26; we diffed the two files and confirmed SS-N19's description is the only difference).

### Corpus reference

PR #303 head `1ad73c77e8dd55899a66133353e6bea09eba0aef` in Agent-Authority-Conformance/aps-conformance-suite (`candidates/aicent-scoped-seal-key/`; candidate not merged to main); main at `707025950a2864fc54877c4d99576d4aa53fd951`. The pins actually executed are the c0fe53c8 files listed above.

### Environment

Python 3.12.16 (standard library only), Linux x86_64 (Linux 6.12.123-guest-1.2, glibc 2.41)

### Per-vector results

```text
`python3 check.py` (33 cases):


SS-P01    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P02    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P03    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P04    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P05    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P06    R-SEALED-RECORD          frame_accepted                               OK
SS-N01    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N02    R-CRED-ROOT-SIG          credential_missing_field                     OK
SS-N03    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N04    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N05    R-CRED-ROOT-SIG          credential_bad_length                        OK
SS-N18    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N06    R-SCOPE-BIND             scope_validity_window_exceeded               OK
SS-N07    R-SCOPE-BIND             credential_root_sig_bad                      OK
SS-N08    R-SCOPE-COVERS           subject_out_of_scope                         OK
SS-N09    R-SCOPE-COVERS           intent_template_bad                          OK
SS-N10    R-SCOPE-COVERS           seq_out_of_alloc                             OK
SS-N11    R-OFFLINE-REVOCATION     authority_revoked                            OK
SS-N12    R-OFFLINE-REVOCATION     signing_epoch_public_material_unavailable    OK
SS-N13    R-SIGNING-CAPABILITY-ONLY role_transfer_claimed                        OK
SS-N14    R-ROOT-RETAIN            root_authority_delegated                     OK
SS-N15    R-SEALED-RECORD          lease_expired                                OK
SS-N16    R-SEALED-RECORD          canonical_digest_bad                         OK
SS-N17    R-SEALED-RECORD          record_sig_bad                               OK
SS-N19    R-OFFLINE-REVOCATION     context_missing_field                        OK
SS-N20    R-OFFLINE-REVOCATION     context_missing_field                        OK
SS-N21    R-SEALED-RECORD          context_missing_field                        OK
SS-N22    R-SCOPE-BIND             context_missing_field                        OK
SS-N23    R-SCOPE-BIND             root_epoch_mismatch                          OK
SS-N24    R-CRED-ROOT-SIG          context_null_field                           OK
SS-N25    R-OFFLINE-REVOCATION     context_bad_type                             OK
SS-N26    R-SEALED-RECORD          context_bad_mode                             OK
SS-N27    R-SEALED-RECORD          context_missing_field                        OK
CASES 33 / AGREE 33 / FAIL 0


`python3 mutate.py` (14 mutants):


R-CRED-ROOT-SIG: accept any root signature                               KILLED by SS-N01,SS-N03,SS-N04,SS-N18,SS-N07
R-CRED-ROOT-SIG: assume missing sig                                      KILLED by SS-N02
R-CRED-ROOT-SIG: accept bad length or encoding                           KILLED by SS-N05
R-ROOT-RETAIN: allow root authority delegation                           KILLED by SS-N14
R-SCOPE-BIND: ignore validity window                                     KILLED by SS-N06
R-SCOPE-COVERS: ignore subject scope                                     KILLED by SS-N08
R-SCOPE-COVERS: ignore intent template                                   KILLED by SS-N09
R-SCOPE-COVERS: ignore seq_alloc                                         KILLED by SS-N10
R-OFFLINE-REVOCATION: ignore revocation record                           KILLED by SS-N11
R-OFFLINE-REVOCATION: ignore epoch public material availability          KILLED by SS-N12
R-SIGNING-CAPABILITY-ONLY: allow role or operator transfer               KILLED by SS-N13
R-SEALED-RECORD: apply live-lease step (2) to sealed records             KILLED by SS-P06,SS-N16,SS-N17
R-SEALED-RECORD: skip evidence axis for sealed records                   KILLED by SS-N16,SS-N17
R-OFFLINE-REVOCATION: supply omitted context fields by assumption        KILLED by SS-N19,SS-N20,SS-N21
MUTANTS 14 / KILLED 14 / ALIVE 0
```

### Verbatim command and output

```text
Run in `candidates/aicent-scoped-seal-key/` (Aicent-Stack/conformance at `c0fe53c8`):


$ cd candidates/aicent-scoped-seal-key
$ sha256sum check.py vectors.json mutate.py
4ac72e51daaea7514383b63334c693a4c286044293bcd434ec0c959aae1c2710  check.py
4176eb51c32e38723e423b41a1c8002a22e6ffb99f34ec1d05ec47ca6473574f  vectors.json
02836888aaf1595027712c90fb4ae20c409df62a32d2652cfd84a008b20041c0  mutate.py
$ python3 check.py
SS-P01    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P02    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P03    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P04    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P05    R-CRED-ROOT-SIG          frame_accepted                               OK
SS-P06    R-SEALED-RECORD          frame_accepted                               OK
SS-N01    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N02    R-CRED-ROOT-SIG          credential_missing_field                     OK
SS-N03    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N04    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N05    R-CRED-ROOT-SIG          credential_bad_length                        OK
SS-N18    R-CRED-ROOT-SIG          credential_root_sig_bad                      OK
SS-N06    R-SCOPE-BIND             scope_validity_window_exceeded               OK
SS-N07    R-SCOPE-BIND             credential_root_sig_bad                      OK
SS-N08    R-SCOPE-COVERS           subject_out_of_scope                         OK
SS-N09    R-SCOPE-COVERS           intent_template_bad                          OK
SS-N10    R-SCOPE-COVERS           seq_out_of_alloc                             OK
SS-N11    R-OFFLINE-REVOCATION     authority_revoked                            OK
SS-N12    R-OFFLINE-REVOCATION     signing_epoch_public_material_unavailable    OK
SS-N13    R-SIGNING-CAPABILITY-ONLY role_transfer_claimed                        OK
SS-N14    R-ROOT-RETAIN            root_authority_delegated                     OK
SS-N15    R-SEALED-RECORD          lease_expired                                OK
SS-N16    R-SEALED-RECORD          canonical_digest_bad                         OK
SS-N17    R-SEALED-RECORD          record_sig_bad                               OK
SS-N19    R-OFFLINE-REVOCATION     context_missing_field                        OK
SS-N20    R-OFFLINE-REVOCATION     context_missing_field                        OK
SS-N21    R-SEALED-RECORD          context_missing_field                        OK
SS-N22    R-SCOPE-BIND             context_missing_field                        OK
SS-N23    R-SCOPE-BIND             root_epoch_mismatch                          OK
SS-N24    R-CRED-ROOT-SIG          context_null_field                           OK
SS-N25    R-OFFLINE-REVOCATION     context_bad_type                             OK
SS-N26    R-SEALED-RECORD          context_bad_mode                             OK
SS-N27    R-SEALED-RECORD          context_missing_field                        OK
CASES 33 / AGREE 33 / FAIL 0
exit=0
$ python3 mutate.py
R-CRED-ROOT-SIG: accept any root signature                               KILLED by SS-N01,SS-N03,SS-N04,SS-N18,SS-N07
R-CRED-ROOT-SIG: assume missing sig                                      KILLED by SS-N02
R-CRED-ROOT-SIG: accept bad length or encoding                           KILLED by SS-N05
R-ROOT-RETAIN: allow root authority delegation                           KILLED by SS-N14
R-SCOPE-BIND: ignore validity window                                     KILLED by SS-N06
R-SCOPE-COVERS: ignore subject scope                                     KILLED by SS-N08
R-SCOPE-COVERS: ignore intent template                                   KILLED by SS-N09
R-SCOPE-COVERS: ignore seq_alloc                                         KILLED by SS-N10
R-OFFLINE-REVOCATION: ignore revocation record                           KILLED by SS-N11
R-OFFLINE-REVOCATION: ignore epoch public material availability          KILLED by SS-N12
R-SIGNING-CAPABILITY-ONLY: allow role or operator transfer               KILLED by SS-N13
R-SEALED-RECORD: apply live-lease step (2) to sealed records             KILLED by SS-P06,SS-N16,SS-N17
R-SEALED-RECORD: skip evidence axis for sealed records                   KILLED by SS-N16,SS-N17
R-OFFLINE-REVOCATION: supply omitted context fields by assumption        KILLED by SS-N19,SS-N20,SS-N21
MUTANTS 14 / KILLED 14 / ALIVE 0
exit=0


Both commands exited 0 and printed nothing on stderr; two consecutive executions were byte-identical. The 2026-12-26 run of these pins produced the same results (reported on the W3C public-agentprotocol list: https://lists.w3.org/Archives/Public/public-agentprotocol/2026Dec/0061.html). The transcript above was captured by re-executing the same sha256-verified files on 2026-12-27 (KST).
```

### Author-produced or independent

independent

### Suspected defective vectors

None. We did not review the normative text or the new cases line by line; this records the runner's output only and is not an endorsement of draft-li-rttp-iqa-addressing-04.

Disclosure: we maintain MIT-licensed verification tools of our own (verification-core, arc-evidence-check); they are independent and not part of this candidate.
AI use: drafted with an AI assistant from the run output; I reviewed the wording and take responsibility for it.

---

Separate run in the same thread (not part of this record): in the same public-agentprotocol thread on 2026-12-26, Chris Hopley reported an independent local run at the same c0fe53c8 pins (Windows, Python 3.12.10): CASES 33 / AGREE 33 / FAIL 0 and MUTANTS 14 / KILLED 14 / ALIVE 0, and that PR #303 head (1ad73c77) `check.py` and `mutate.py` match those pins and its `vectors.json` differs in one case description only (SS-N19) and gives the same results.
