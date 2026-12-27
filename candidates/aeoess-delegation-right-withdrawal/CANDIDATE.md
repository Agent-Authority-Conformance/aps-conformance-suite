# Candidate: aeoess-delegation-right-withdrawal

Ten cases examine withdrawal of credential issuance authority while the issuer retains access through a separate credential. They run on three NATS servers. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Lab maintainer, so the cases, expected results and runs are author-produced.

## Target

- OWASP AIMM Pillar 2 working draft, section 5.1, L4, as listed under "Remaining gaps" in `docs/mappings/owasp-aimm-pillar-2.md` at `7070259`. Two lines: a derived grant used after the delegator's right to delegate is removed, and derived authority used after its upstream authority stops covering the operation.
- The NATS documentation at nats.docs `f115becf`, `signing_keys.md` and `resolver.md`. Each case names its sentence in `vectors.json`.

The submitter checked this wording against the AIMM working draft on 2026-12-27 (document last changed 2026-12-12). "Agree" below means agreement with this candidate's expected results. It doesn't mean conformance with AIMM, and NATS doesn't claim that.

## Source and license

Written for this candidate, Apache 2.0. It runs the nats-server release binary and contains none of its code.

## The setup

A NATS account can list signing keys, and whoever holds one can issue users for that account. In these cases D holds a signing key and also has a user credential of its own, issued with a different key. Removing D's signing key from the account takes away the right to issue users and leaves D's own credential alone. The users D already issued are the derived grants.

The operation is publishing a message. A subscriber counts what is delivered.

## How to run

    pip install nats-py==2.17.0 nkeys==0.2.1 pynacl==1.6.2
    NATS=/path/to/nats-server WORK=/tmp/lab-run python3 dr.py results.json

It starts three clustered servers on 127.0.0.1 and deletes `$WORK/dr` first. Every key is generated during the run and none is saved in the results.

## Evidence

Author-produced, Mode A, 2026-12-27, runner aeoess, nats-server 2.15.4, Linux x86_64, Python 3.13.18. The release archive `nats-server-v2.15.4-linux-amd64.tar.gz` matches SHA-256 f18e89a0646174fef4eae3ba9f6e8bec96f277657f089f1c2e6b51d3f37b9d85 in the published `SHA256SUMS`. Two runs, both saved, 8 of 8 decided cases agree in each.

In 20 rounds with a user connected to all three servers, nothing sent after the last server acknowledged the removal was delivered, and all 60 connections were closed. In the control, an account update that keeps the key left the connections open and messages kept arriving.

No independent run.

## Observations, no expected result

- DR-07. If the same key is listed again, the old derived credentials work again.
- DR-10. A server that was down during the withdrawal and starts alone accepts the derived credential. About one second after the other two returned, it refused the credential and closed the connection. The exchange interval was set to 2 seconds for this test. The documentation's example uses 2 minutes.

## Known limitations

- The 1 second limit in DR-02 and DR-08 is a test criterion chosen by the submitter. It isn't a NATS guarantee or an AIMM value. AIMM asks each system to define its own propagation limit.
- All servers ran on one machine with little network delay.
- One level of delegation. A user can't delegate further.
- The full resolver only. The cache, memory and URL resolvers were not tested.
