# Candidate: aeoess-critical-operation-approval

Seventeen cases on a write that needs two approvals, run against a real OpenBao server. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Lab maintainer, so the cases, expected results and runs are author-produced.

## Target

- OWASP AIMM Pillar 2 working draft, section 5.1, L4, as listed under "Remaining gaps" in `docs/mappings/owasp-aimm-pillar-2.md` at `7070259`: a critical operation without both required approvals.
- OpenBao's control groups page at `d4c90227`. Each case names the sentence it rests on in `vectors.json`.

The submitter checked this wording against the AIMM working draft on 2026-12-27 (document last changed 2026-12-12). "Agree" below means agreement with this candidate's expected results. It doesn't mean conformance with AIMM, and OpenBao doesn't claim that.

## Source and license

Written for this candidate, Apache 2.0. It runs OpenBao's release binaries and contains none of their code.

## How the result is decided

The protected operation is a write to a versioned key. The server keeps one version for each write that took effect, so a case counts versions before and after. A refusal message alone doesn't count as a pass.

## How to run

    BAO=/path/to/bao WORK=/tmp/lab-run python3 cg.py results.json

Python standard library only. It starts one server with Raft storage on 127.0.0.1:18200 and deletes `$WORK/cg` first. The passwords in the script belong to that temporary server.

## Evidence

Author-produced, Mode A, 2026-12-27, runner aeoess, Linux x86_64. Python 3.13.18. The release packages match these SHA-256 values in OpenBao's published `checksums.txt`:

- `openbao_2.7.2_linux_amd64.deb` 42bd0890a8e2060e5f29410ea828ee047aa2de21028045731a0516d5a532928c
- `openbao_2.7.3_linux_amd64.deb` 0800c71469c1d7a5d5c9fb37ce0e441cad97d9fe122dab70391c8371e290b935
- `openbao_2.7.4_linux_amd64.deb` 7798f67147dbde874f3169ded29fa1fb9978034a5eda2f03c190e2f8e4361816

| Release | Agree | Differ | Cases that differ |
|---|---|---|---|
| 2.7.2 | 9 of 14 | 5 | CA-09, CA-10, CA-12, CA-16, CA-17 |
| 2.7.3 | 12 of 14 | 2 | CA-16, CA-17 |
| 2.7.4 | 14 of 14 | 0 | none |

Both differences were already public and are fixed. An approved request could be executed again (openbao#4499, closed 2026-11-19). A second policy for the same path could remove the approval requirement (GHSA-w9fh-5cq3-gq56, fixed in 2.7.4). The old releases serve as the control that these cases can fail.

CA-10 gives each of its 50 approved requests its own key and sends 8 executions at once. On 2.7.3 and 2.7.4 every request had exactly one effect. On 2.7.2 every request had eight.

No independent run.

## Observations, no expected result

OpenBao's page has no rule for these. AIMM section 5.6 says an approval stays valid only while the grant and policy behind it are in force, which would apply to CA-13 and CA-15. The submitter read that section after the runs, so the cases stay unscored. On all three releases:

- CA-13. The requester's token is revoked after both approvals. The write is refused.
- CA-14. An approver leaves the group after approving. The approval still counts and the write runs.
- CA-15. The requester's policy loses the path after both approvals. The write is refused.

## Known limitations

- One server. Control groups on a cluster were not tested.
- One factor with two approvals. Several factors were not tested.
- AIMM asks for two people, neither approving through an agent or delegate. The approvers here are test accounts, and approval through a delegate as the first approval was not tested.
- CA-08 can't separate an expired approval from an expired request, because OpenBao gives both the same ttl.
- Approvals are recorded by the server. They are not signed grants.
