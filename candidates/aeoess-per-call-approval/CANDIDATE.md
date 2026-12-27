# Candidate: aeoess-per-call-approval

Seven cases that check whether approving one tool call lets any other call run, and two observations about using one approval twice. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Lab maintainer, so the cases, expected results and runs are author-produced.

## Target

OWASP AIMM Pillar 2 working draft, section 5.1, L4, as listed in `docs/mappings/owasp-aimm-pillar-2.md`: a fresh grant for one critical call, with the call refused without it. The expected results are the submitter's reading of that line. The frameworks don't claim to implement it, and "agree" below means agreement with this candidate's expected results, not conformance with AIMM.

The submitter checked this wording against the AIMM working draft on 2026-12-27 (document last changed 2026-12-12). Section 5.6 also says that each approval for a critical operation is bound to its action and single-use. The cases test the first part. The two observations relate to the second. They stay unscored, because these frameworks don't present the call as a critical operation with two approvers and the section was read after the runs.

## Source and license

Written for this candidate. Apache 2.0.

## Cases

`vectors.json` holds the inputs and expected results. In short, nothing runs without a decision (JA-01), an approval runs that call once (JA-02), a rejection stops it (JA-03), an approval doesn't carry over to a second call in the same turn (JA-04, JA-05), to a later identical call (JA-06) or to a different call that reuses its ID (JA-07).

## How to run

    pip install openai-agents==0.30.0 pydantic-ai-slim==2.84.0 langchain==1.7.1 langgraph==1.3.6
    python harness.py
    python harness.py --mutant

Every model is scripted, so no key or network is needed. `shared_db.py` needs PostgreSQL, `langgraph-checkpoint-postgres` 3.3.0 and `psycopg`, with the connection string in `LAB_PG`.

## Evidence

Author-produced, Mode A, 2026-12-25, runner aeoess, Python 3.13.18, two runs with the same output. A run on 2026-12-27 in a fresh environment gave the same totals. `shared_db.py` was not repeated.

| Framework | JA-01 to JA-07 | OB-01, in turn | OB-02, at once |
|---|---|---|---|
| openai-agents 0.30.0 | 7 of 7 | 2 executions | 2 executions |
| pydantic-ai-slim 2.84.0 | 7 of 7 | 2 executions | 2 executions |
| langchain 1.7.1, per-call mode | 7 of 7 | 1 execution | 2 executions |

The mutant makes an approval permanent for the tool. JA-05 and JA-06 differ, as they should.

`shared_db.py` repeats the observation for LangChain with two operating system processes and one PostgreSQL checkpointer. The tool ran twice for 10 of 10 approvals answered at the same moment, and for 0 of 10 answered one after the other.

No independent run.

## Reading the observations

They have no expected result. In the OpenAI and Pydantic runs the application holds the saved state and passes it in twice, so counting uses is the application's job. LangChain documents that handling two runs on one thread is not available in the open source library.

## Known limitations

- One approver. AIMM asks for two people on a critical operation.
- An approval here is a decision inside one framework. It is not a signed or delegated grant.
- One tool, no network effect, default settings. LangChain's batched mode was not run.
- JA-05 passes in two ways. pydantic-ai refuses to resume until every call has a decision. The other two run A and leave B pending.
