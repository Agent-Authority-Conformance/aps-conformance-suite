# Candidate: aeoess-oauth-actor-profile-editors-copy

Cases for how an authorization server issues the `act` claim in JWT access tokens outside Token
Exchange, judged against the editor's copy of draft-mcguinness-oauth-actor-profile. This is a
separate family from [aeoess-oauth-actor-profile](../aeoess-oauth-actor-profile/CANDIDATE.md),
which still judges -01 and -01 with PR #32 and is unchanged, so runs recorded against it stay
reproducible. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and
adds nothing to the lab's schema, failure classes or verifier behavior.

## Submitter

Tymofii Pidlisnyi (Agent Passport System).

## Normative target

draft-mcguinness-oauth-actor-profile, editor's copy: repository
https://github.com/mcguinness/draft-mcguinness-oauth-actor-profile, file
`draft-mcguinness-oauth-actor-profile.md` at commit
`1c59fbb74d637ad41d321a37a35681623ffb498a` (sha256
`dc0bf14aa555c05a3c063cd8cde0e786d743bd3f9fda4783b428efe4a5bd745f`). This is unpublished text
and will need a new revision when the next draft is posted. Rule ids name the editor's copy
section anchors, and `check.py` gives the line numbers at that commit.

## Source

Written for this candidate: `CANDIDATE.md`, `vectors.json`, `check.py`, `mutate.py`. The fifteen
cases carried over from the -01 family keep their inputs and outcomes. The authorization code
cases gain one input, `delegation_required: false`, because the editor's copy makes the outcome
depend on whether policy requires delegation. Rule references quote single sentences of the draft.

## License

Apache 2.0, the license of this repository.

## What changed from -01 and -01 with PR #32

Each carried case keeps its earlier expectations in `previous`. Where the verdict or the deciding
rule moved, `change` says why.

| case | -01 | -01+pr32 | editor's copy | why |
|---|---|---|---|---|
| AC-03 | ambiguous | nonconformant | nonconformant | the token carries `act` "regardless of requested scope", so the -01 conflict is gone |
| AC-08 | nonconformant | nonconformant | conformant | the -01 rule against `client_profile` inside `act` is gone, and undefined actor members are permitted and ignored by recipients |
| RT-03 | conformant | conformant | conformant | now with a checked code. A refresh token whose chain cannot be reproduced is unusable, error `invalid_grant` |
| CC-02 | nonconformant | nonconformant | nonconformant | deciding rule is now that the actor identifies the subject, so the AS must not issue the token |
| AC-01 | conformant | conformant | conformant | `sub_profile` is no longer defined by the base, so `act.sub_profile` is an extension member |

Every other carried case keeps its verdict under a renamed rule.

## New cases

| ids | rule tested |
|---|---|
| AC-05-noreq | shared registration, no requirement for delegation, no `act`: conformant |
| AC-05-req-fallback | shared registration, policy requires delegation, token issued without `act`: the AS fell back to non-delegated issuance |
| AC-05-req-reject | same requirement, rejected with `actor_unauthorized`: conformant |
| AC-05-req-wrongcode | same requirement, rejected with `invalid_request`: the inputs are valid, so the code must be `actor_unauthorized` |
| RT-05 | chain cannot be reproduced, rejected with `invalid_request` instead of `invalid_grant` |
| RT-06 | recorded chain carried with members in another order: conformant, because unchanged means equal parsed JSON values |
| RT-07 | recorded chain with a prior actor, refreshed token drops it: refresh must not omit actors |
| CC-03 | `client_credentials` token with `act` naming another party: no source of a new actor exists on that grant |

## How to run

```
python3 -I check.py vectors.json
python3 -I mutate.py
```

`check.py` judges each case's `outcome` and compares the verdict and the deciding rule with
`expect` and `expect_rule`. To test a server, give it each case's inputs, replace `outcome` with
what it returned, and run `check.py`. `mutate.py` alters one rule of `check.py` at a time and
fails unless some case catches every change. One mutant puts back the -01 rule against
`client_profile`, so a checker still reading -01 fails.

At the revision submitted, the submitter's own run on Python 3 printed
`text ed-1c59fbb: 23/23 cases matched expectation` and `17/17 mutants killed`, each with exit 0.
These show that the checker agrees with the expected results and that every rule has a case
depending on it. They say nothing about any authorization server.

## Evidence

No authorization server has been run against these cases.

## Known limitations

- Only the issuing server is judged. Token Exchange (including `may_act`), JWT assertion grants,
  presenter binding and `cnf`, resource server processing, introspection, depth limits and
  metadata are not covered. A local policy list naming one client as actor for a user is a
  policy rule basis on the authorization code grant. The `may_act` rule about naming the
  authenticated client applies to Token Exchange and is not tested here.
- Refresh policy denials (`invalid_scope`, `invalid_target`) and the refresh rechecks of issuer
  trust and depth are not covered.
- No case covers the subject-equals-actor rule on the authorization code grant, where the draft
  gives an input-validation error or `actor_unauthorized` depending on which check fires first.
  CC-02 covers the same rule on `client_credentials`.
- The checker encodes one reading of the draft. A correction from the draft's editors overrides
  it.
