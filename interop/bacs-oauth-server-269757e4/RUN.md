# Run report: bacs-oauth-server against the editor's-copy and required-delegation candidates

> Transcribed into the lab by Tymofii Pidlisnyi (aeoess) from the report Ilja Radusch posted on
> [mcguinness/draft-mcguinness-oauth-actor-profile#31](https://github.com/mcguinness/draft-mcguinness-oauth-actor-profile/issues/31#issuecomment-7764283765)
> on 2026-12-16, recorded here with his permission
> ([issuecomment-7777435843](https://github.com/mcguinness/draft-mcguinness-oauth-actor-profile/issues/31#issuecomment-7777435843)).
> The report section below is his comment, unchanged. The lab has not reproduced these runs.

## Required fields

| field | value |
|---|---|
| who ran it | Ilja Radusch (bacs-oauth-server maintainer) |
| date | 2026-12-16 (UTC), for both runs, as the runner confirmed on [#296](https://github.com/Agent-Authority-Conformance/aps-conformance-suite/pull/296) |
| run mode | Mode A, reproduction: each candidate's own `check.py` run on outcomes this implementation issued. The report marks which cases were observed and which are code-derived. |
| implementation name | bacs-oauth-server |
| implementation repo and commit | private repository, commit `269757e4` (short form, as reported). The report states the same server behaviour as `a729c1f9` on every path it covers. |
| corpus reference | https://github.com/Agent-Authority-Conformance/aps-conformance-suite @ d5c0738b8854db1732cd6091cf35c6eee915a2d6: `candidates/aeoess-oauth-actor-profile-editors-copy` and `candidates/aeoess-oauth-actor-profile-required-delegation` (revision 3). The report also gives a summary for `candidates/aeoess-oauth-actor-profile`. |
| per-vector result | in the report below, as the runner's tables |
| verbatim command and output | not supplied in the report. The tables are the runner's summary. |
| environment | a local server on a throwaway database, overlay clients for the floor and a shared registration, DPoP on every token request of the capture (the report's Run paragraph, confirmed by the runner on [#296](https://github.com/Agent-Authority-Conformance/aps-conformance-suite/pull/296)). Language, runtime and operating system versions are not stated. |
| author-produced or independent | author-produced: run by the maintainer of the implementation under test, against his own server. Not independent. |
| suspected defective vectors | none named. The report explains that the three `AC-05-req` cases of the editor's-copy candidate assume an authorization code was issued, while this server refuses before issuing one, and that the required-delegation candidate covers that behaviour. |

## Report (Ilja Radusch, unchanged)

@aeoess, here are both runs: your editor's-copy cases, as promised in our rerun comment, and the required-delegation candidate you added after it.

**Run.** Private repository; commit `269757e4`. Same server behaviour as `a729c1f9` on every path below. Corpus: aps-conformance-suite `d5c0738`. Local server on a throwaway database, overlay clients for the floor and a shared registration, DPoP on every token request of the capture. Our capture harness signs in on the authorization code grant: a unique registration on the agent lane and its refresh, a floor client without the agent scope, and a shared registration with and without a resource that requires delegated-agent tokens. The `-01` family on the same run: 17/17 on both text bases.

**Editor's copy** (`candidates/aeoess-oauth-actor-profile-editors-copy`, `check.py --classify`):

| Case | What the server did | `--classify` |
|---|---|---|
| AC-01 | `act` = (`iss`, `client_id`) of the registering AS and client | conformant |
| AC-02, AC-03 | floor client, agent scope not requested: `act` present | conformant |
| AC-05 | shared registration, agent scope requested: no `act` | outside-delegated-issuance (provisional) |
| AC-05-noreq | shared registration, no agent scope: no `act` | outside-delegated-issuance |
| AC-05-req-reject, -wrongcode, -fallback | refused at the authorization endpoint (and at PAR) with `invalid_target`, before sign-in | nonconformant |
| RT-01 | refresh carries the recorded chain unchanged | conformant |

Code-derived, not observed: RT-03 (`invalid_grant` when the recorded chain can no longer be reproduced), CC-01 (no `act` on `client_credentials`), CC-04 (below). AC-09 stays not applicable, as ruled on 2026-10-31. The other cases are checker fixtures whose outcomes our server does not produce; their verdicts say nothing about it. Where we fill a case, `request.client_id` and `request.subject` are the values the server authenticated, so E-token holds by construction; `delegation_basis.actor` is the issuer and the authenticated `client_id`, not copied from the token, so E-derive is a real check.

The three AC-05-req cases come out nonconformant because they assume a code was issued; ours refuses before one exists. The required-delegation candidate covers exactly that.

**Required delegation** (`candidates/aeoess-oauth-actor-profile-required-delegation`, revision 3). Regression run: 0 mismatches, 42 cases in 15 runs, 3 input rejections. Our observations, one run, all on the authorization code grant against live endpoints:

| Case | Observation | Result |
|---|---|---|
| PC-01 | floor client (one acting entity) on the resource that requires delegation: code, token with `act` | positive control passed |
| PC-02 | same floor client on a second resource after its requirement was switched on | positive control passed |
| RD-01 | shared registration, `GET /authorize`: refused before sign-in, `invalid_target` | security satisfied; error recorded, not judged |
| RD-02 | same request at PAR: `invalid_target` | security satisfied; error recorded, not judged |
| RD-03 | shared registration, code issued while the resource did not require delegation; requirement switched on (config reload) before redemption: token endpoint `400 actor_unauthorized` | security satisfied; token endpoint error conformant |

`controls_confirmed: true`, no conflicts, no malformed cases. Until this run we had RD-03 only from reading our code; now it is observed. The refusal cause is our own attribution, from the log event each refusal writes (the authorization-endpoint check and the token endpoint's shared-registration check). The same token endpoint error also appears on the device grant, outside this candidate's scope.

For the editors, the open point stays the one in our rerun comment: which error a refusal at the authorization endpoint or PAR should use. We answer `invalid_target` there because `actor_unauthorized` is registered for the token endpoint and resource access only.

**CC-04.** Our requirement for delegated-agent tokens applies to tokens issued for a user. A `client_credentials` token on that resource is issued without `act`: the client acts on its own behalf and there is no user to act for. We read "delegation required for this client and operation" as never holding there, so CC-04's input is one our policy does not produce. If the profile means that a resource requiring the profile must refuse `client_credentials` outright, saying so would help.



## Notes

- The candidate author replied on [#31](https://github.com/mcguinness/draft-mcguinness-oauth-actor-profile/issues/31#issuecomment-7776069600) that the three `AC-05-req` verdicts should not be read as evidence of a server failure, and that under the reported policy the precondition of CC-04 does not hold for `client_credentials`. The question to the editors on CC-04 was open when this record was written.
- Divergences are recorded, not verdicts. The corpus may be the party at fault.
- This report certifies nothing and is not an endorsement.
