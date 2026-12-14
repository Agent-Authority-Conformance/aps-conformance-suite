# Candidate: aeoess-oauth-actor-profile-required-delegation

Cases for where an authorization server enforces a delegation requirement on the authorization
code grant, judged against the editor's copy of draft-mcguinness-oauth-actor-profile. This is a
candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and adds nothing to the lab's
schema, failure classes or verifier behavior.

## Why it exists

The required-delegation cases in [aeoess-oauth-actor-profile-editors-copy](../aeoess-oauth-actor-profile-editors-copy/CANDIDATE.md)
(`AC-05-req-reject`, `AC-05-req-wrongcode`, `AC-05-req-fallback`) assume an authorization code
was issued and judge the token endpoint. Ilja Radusch reported on
mcguinness/draft-mcguinness-oauth-actor-profile#31 (issuecomment-7706383077) that his server
refuses a shared registration at the authorization endpoint and at PAR, before a code exists,
answering `invalid_target`. Those cases cannot evaluate that behavior. They stay unchanged, with
their recorded results, and this candidate adds the cases they could not express.

## What it judges, separately

- **security**: was a token issued without the required delegation (L169, L348)? A refusal
  counts only when it is attributed to the delegation requirement.
- **token_endpoint_error**: `actor_unauthorized` at the token endpoint (L279, L710), judged only
  when the request reached it.
- **early_refusal_error**: the error at the authorization endpoint or PAR, recorded and not
  judged until the editors say which error applies there.
- **positive_control**: a request whose delegation requirement can be met gets a token with
  `act`. A run whose controls do not all pass reports satisfied results as
  `satisfied-unconfirmed`, because refusing everything also issues no token.

Each case records code issued, token issued, `act` present, where the refusal happened, the error
and the implementer's stated cause as separate observations.

## Text base

draft-mcguinness-oauth-actor-profile.md at commit `1c59fbb74d637ad41d321a37a35681623ffb498a`
(sha256 `dc0bf14aa555c05a3c063cd8cde0e786d743bd3f9fda4783b428efe4a5bd745f`), the same text as
the companion family.

## Running it

    python3 -I check.py vectors.json             regression, 11 cases in 2 runs
    python3 -I check.py vectors.json --classify  results for your own observations
    python3 -I check.py vectors.json --mutants   5 built-in mutants, each must be caught

## Limits

The cause of a refusal is the implementer's statement from its own evidence. This candidate does
not establish it. It judges no error for refusals before code issuance, does not cover Token
Exchange, and does not judge a token that carries `act` in a required-delegation case.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Apache 2.0, the license of this repository.
