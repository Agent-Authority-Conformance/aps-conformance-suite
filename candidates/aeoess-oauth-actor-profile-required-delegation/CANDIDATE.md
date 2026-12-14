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

Each case is one authorization code flow attempt. The observations stay separate: code issued,
token issued, actor claim present (`token_act` says only that the claim is there, not that it
names the right actor or that delegation was validly established), where the refusal happened,
the reported error and the implementer's attributed cause.

- **security**: was a token issued without the required delegation (L169, L348)? `satisfied`
  only when no token was issued and the implementer attributes the refusal to the delegation
  requirement. A reported error never overrides the attributed cause. A token endpoint refusal
  with no code issued is `not-evaluated`, because the valid-code test was not reached.
- **token_endpoint_error**: `actor_unauthorized` at the token endpoint (L279, L710), judged only
  when a code was issued, the refusal happened there and the cause is the delegation
  requirement. With an unknown cause, or `actor_unauthorized` reported for another cause, the
  result is `applicability-unresolved`. With an unrelated cause and another error it is
  `not-evaluated`.
- **early_refusal_error**: the error at the authorization endpoint or PAR, recorded and not
  judged until the editors say which error applies there.
- **conflict**: contradictions between the reported error and the attributed cause.
- **positive_control**: a declared control passes only with a code issued, a token issued with
  an actor claim and no error. Every declared control must pass, and case ids must be unique,
  or the run reports satisfied results as `satisfied-unconfirmed`. Violations are reported as
  violations whatever the controls show.

## Text base

Repository https://github.com/mcguinness/draft-mcguinness-oauth-actor-profile, file
`draft-mcguinness-oauth-actor-profile.md` at commit `1c59fbb74d637ad41d321a37a35681623ffb498a`
(sha256 `dc0bf14aa555c05a3c063cd8cde0e786d743bd3f9fda4783b428efe4a5bd745f`), the same text as
the companion family. Rules used: L169 and L348 (no fallback to non-delegated issuance), L279
and L710 (`actor_unauthorized` at the token endpoint).

## Source

Written for this candidate: `CANDIDATE.md`, `vectors.json`, `check.py`.

## Running it

    python3 -I check.py vectors.json             regression, 42 cases in 15 runs, 3 input rejections
    python3 -I check.py vectors.json --classify  results for your own observations
    python3 -I check.py vectors.json --mutants   14 built-in mutants, each must be caught

## Revisions

Revision 3 validates the input before classifying it. Run ids and case ids must be non-empty
unique strings and every role must be recognized, otherwise the input is rejected or the run is
not confirmed. A refusal must report no actor claim. Runs I to O and the input rejections cover
these cases.

Revision 2 corrects the checker before publication. Revision 1 confirmed controls while a
declared control was malformed or duplicated, let `actor_unauthorized` override an attributed
cause, judged the token endpoint error without establishing that the delegation requirement
applied, and did not enforce the authorization code flow in observations. Runs C to G reproduce
those cases. RD-07 now expects `applicability-unresolved` instead of `nonconformant`.

## Evidence

None yet. The vectors test the checker's classification logic, not an authorization server.

## Limits

The checker classifies reported observations. It does not execute an authorization server. The
cause of a refusal is the implementer's statement from its own evidence, and this candidate does
not establish it. The checker does not independently establish that the reported observations
came from the specified requests or that the positive controls were run under comparable
conditions. It judges no error for refusals before code issuance, does not cover Token
Exchange, and does not judge a token that carries `act` in a required-delegation case.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Apache 2.0, the license of this repository.
