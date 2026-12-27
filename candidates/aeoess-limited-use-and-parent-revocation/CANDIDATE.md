# Candidate: aeoess-limited-use-and-parent-revocation

Fourteen cases on credentials with a limited number of uses and on descendants of a revoked credential, run on OpenBao with crashes and a three-node cluster. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Lab maintainer, so the cases, expected results and runs are author-produced.

## Target

- OWASP AIMM Pillar 2 working draft, section 5.1, L4, as listed under "Remaining gaps" in `docs/mappings/owasp-aimm-pillar-2.md` at `7070259`: concurrent single use, crash and restart recovery, retries after an unknown outcome, and descendant use after parent revocation.
- OpenBao's token, response wrapping and consistency pages at `d4c90227`. Each case names its sentence in `vectors.json`.

The submitter checked this wording against the AIMM working draft on 2026-12-27 (document last changed 2026-12-12). "Agree" below means agreement with this candidate's expected results. It doesn't mean conformance with AIMM, and OpenBao doesn't claim that.

## Source and license

Written for this candidate, Apache 2.0. It runs OpenBao's release binary and contains none of its code.

## How to run

    BAO=/path/to/bao WORK=/tmp/lab-run python3 ul.py results.json

Python standard library only, about five minutes. It uses 127.0.0.1 ports from 18300 and deletes `$WORK/ul` and `$WORK/cl` first.

## Evidence

Author-produced, Mode A, 2026-12-27, runner aeoess, OpenBao 2.7.4, Linux x86_64, Python 3.13.18. The release package `openbao_2.7.4_linux_amd64.deb` matches SHA-256 7798f67147dbde874f3169ded29fa1fb9978034a5eda2f03c190e2f8e4361816 in OpenBao's published `checksums.txt`. Three runs, all saved, 12 of 12 decided cases agree in each. Both controls behaved as expected in every run. A token with no use limit let all 8 writes through, and an orphan token survived the revocation.

For writes, a case counts stored versions and doesn't rely on the server's answer.

No independent run.

## What the crash case shows

LU-05 kills the server at a random moment during the request and then retries once. The saved results list every trial. No token had more than one effect in 120 trials. In 18 of them the use was spent, the write never happened and the retry was refused. The absence of a response does not establish whether the operation took effect or whether the credential was consumed without completing the operation. These results do not establish exactly once execution.

## Observations, no expected result

- AR-03. 100 trees read at a standby without the revocation's index. No stale answer appeared, on one machine with little network delay. OpenBao documents that stale reads can happen.
- DR-B1. When a parent's policy loses the right to create tokens, its existing child keeps working.

## Known limitations

- LU-02 is one credential with five uses. It is not two approvals that share a budget, so that AIMM gap stays open.
- AIMM also asks how an operation with an unknown outcome is reconciled. That was not tested.
- The crash is SIGKILL to the process. Power loss and disk faults were not tested.
- Tokens are random strings that the server looks up. They are not signed grants.
- There is no older release that fails these cases, only the two controls.
