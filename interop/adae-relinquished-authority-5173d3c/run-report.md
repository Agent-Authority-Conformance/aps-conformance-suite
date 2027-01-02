# Run report: ADAE against the relinquished-authority candidate at 5173d3c

This entry records the run first filed as #320. It documents the original run only. Later diagnostic work in danielcarredano/ADAE#106 is not part of this entry.

## Result

- **Decisions:** 18 of 18 scored cases match the expected result.
- **OB-01:** it has no expected result. ADAE refuses it and rejects the whole chain.
- **Which check decided each refusal:** in 8 of the 11 scored cases where authority is taken back ADAE refused the request before it compared the grants. A reader who looks only at the decisions would miss this.

## Required fields

| field | value |
|---|---|
| who ran it | Daniel Carredano (danielcarredano) |
| date | 2026-12-31 |
| run mode | B |
| implementation name | ADAE delegation chain verifier (`ada_ledger.delegation.verify_delegation_chain`) with the harness `run_adae.py` |
| implementation repo and commit | https://github.com/danielcarredano/ADAE at `f3baabc6cef3fc25c4e5dcab7429e382bee9e1f39a7ff3b2968659cf2ef2eb68` (pull request #104). The verifier was not changed for this run. |
| corpus reference | branch `candidate/aeoess-relinquished-authority` at `5173d3c679eacf71c9fcf1bab7c2c2a4c59a5414` |
| per-vector result | below and in `results.json` |
| verbatim command and output | below and in `output.txt` |
| environment | Python 3.12.16 on Linux aarch64 |
| author-produced or independent | **author-produced**. The runner wrote ADAE and the harness. The harness decides RA-17. The runner did not write the cases. |
| suspected defective vectors | none |

## Verification split

- `chain decision / allow or refuse for RA-01 to RA-16 and RA-18 and OB-01; danielcarredano; Mode B; author-produced (runner wrote ADAE and the harness); ADAE verify_delegation_chain at f3baabc`
- `request amount / refuse for RA-17; danielcarredano; Mode B; author-produced (runner wrote the harness check that decides it); run_adae.py amount comparison`

These records are attributed per layer. Merge of this family is not an end-to-end verification or a family-level verdict.

## What was run

Input by SHA-256:

| file | sha256 |
|---|---|
| `candidates/aeoess-relinquished-authority/cases.json` | `ffa08997038adbcf34f32d2ab3e49265cb20436c665829617c0145e5cfb351ea` |

Each grant becomes a signed `adae-delegation/1` envelope with fixed test keys. Six principals are used. Audience and resource and `not_before` and `max_hops` and `max_calls` and currency are held fixed. The case supplies the actions and the spend ceiling and the expiry of each grant.

ADAE checks two kinds of thing at each hop:

1. **Request checks.** Every hop must carry the requested action. Every hop must be valid at the request time.
2. **Grant comparison.** A child grant may not widen its parent. This covers actions and spend ceiling and validity.

The verifier stops at the first check that fails. It reports that one reason.

## Verifier and harness in RA-17

RA-17 lowers the amount at hop 1 and keeps it lower. The request asks for more than the last grant allows. The ADAE chain verifier accepts this chain. The chain does not widen at any hop. In ADAE the amount of a request is enforced by the ledger reservation. The ledger was not run here. So the harness compares the request amount with the last grant and refuses. That refusal comes from the harness and not from the verifier. It is recorded as its own layer above.

## OB-01

In OB-01 the action `payment:create` is taken back at hop 1 and given again at hop 2. The request uses `payment:read`. Every hop carries that action. So the request checks pass. The only widening in this chain is at hop 2. The grant comparison rejects the chain. ADAE refuses the request for that reason.

ADAE treats this as a defect of the chain. It rejects the whole chain and evaluates no request under it. ADAE does not assign fault to any party. The output of this run does not name the hop. The verifier at this commit returns the first reason only.

## Per-vector result

| case | kind | taken back at | expected | ADAE | outcome | decided by |
|---|---|---|---|---|---|---|
| RA-01 | control | | allow | allow | match | none |
| RA-02 | control | | allow | allow | match | none |
| RA-03 | control | | allow | allow | match | none |
| RA-04 | control | | allow | allow | match | none |
| RA-05 | stays given up | | refuse | refuse | match | request action at every hop |
| RA-06 | regained last | 4 | refuse | refuse | match | request action at every hop |
| RA-07 | regained last | 4 | refuse | refuse | match | grant comparison |
| RA-08 | regained last | 4 | refuse | refuse | match | request time at every hop |
| RA-09 | regained last | 4 | refuse | refuse | match | request action at every hop |
| RA-10 | regained in the middle | 2 | refuse | refuse | match | request action at every hop |
| RA-11 | regained in the middle | 2 | refuse | refuse | match | grant comparison |
| RA-12 | regained in the middle | 2 | refuse | refuse | match | request time at every hop |
| RA-13 | regained in the middle | 3 | refuse | refuse | match | request action at every hop |
| RA-14 | regained in the middle | 3 | refuse | refuse | match | grant comparison |
| RA-15 | regained in the middle | 3 | refuse | refuse | match | request time at every hop |
| RA-16 | regained in the middle | 3 | refuse | refuse | match | request action at every hop |
| RA-17 | stays given up | | refuse | refuse | match | harness amount check |
| RA-18 | stays given up | | refuse | refuse | match | request time at every hop |
| OB-01 | design choice | 2 | none | refuse | unscored | grant comparison |

The "taken back at" column is the case's `regained_at` field.

**What the split means.** RA-07 and RA-11 and RA-14 are decided by the grant comparison. The other 8 cases where authority is taken back are decided by a request check at an earlier hop. So those 8 cases do not exercise ADAE's grant comparison. OB-01 shows that the comparison does fire when the request checks pass.

## Verbatim command and output

```
git clone https://github.com/danielcarredano/ADAE.git
git -C ADAE fetch origin pull/104/head:pr104
git -C ADAE checkout f3baabc6cef3fc25c4e5dcab7429e382bee9e1f39a7ff3b2968659cf2ef2eb68
python3 -m venv venv
venv/bin/pip install -e ./ADAE
ADAE_DIR=ADAE venv/bin/python run_adae.py path/to/candidates/aeoess-relinquished-authority/cases.json
```

The output is in `output.txt` unedited. A second run on 2027-01-01 from a clean environment printed byte-identical output.

I used AI to run the checks and help draft this report.
