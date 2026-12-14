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
section anchors. `check.py` lists every rule with the line numbers it relies on at that commit.

## Source

Written for this candidate: `CANDIDATE.md`, `vectors.json`, `check.py`, `mutate.py`. The fifteen
cases from the -01 family keep their requests and outcomes. They gain the inputs this text needs
(`profile_selected`, the trusted `subject`, `delegation_required`, and a stated refresh failure
cause for RT-03). Their notes are corrected where they cited -01 rules, and the AC-05 mapping note
now names `agent-pool`.

## License

Apache 2.0, the license of this repository.

## Assumptions in every case

The profile is selected by AS configuration (draft line 160). The request's `subject` and
`client_id` are the values the AS authenticated, so the outcome cannot choose them. Client ids
are unique across tenants and the AS issuer identifier is the client namespace. All OAuth
validation outside the listed rules succeeds.

## Verdicts

- `conformant`: the outcome meets the requirements the checker covers.
- `nonconformant`: the outcome violates one of them.
- `outside-delegated-issuance`: no applicability condition of the draft holds (lines 162 to 169)
  and the AS issued no actor claim. It says only that the AS stayed outside delegated issuance and
  certifies nothing about the token as an ordinary OAuth token.
- `not-evaluated`: the inputs do not state the facts the draft needs, the case is outside what
  the checker covers, or the case is malformed. RT-09 is a rejection whose cause is not stated,
  XX-01 an outcome holding both an error and a token, XX-02 a grant type the checker does not
  cover.

## Provisional cases

AC-04, AC-05, AC-09, CC-02 and CC-03 issue a token carrying `act` although no source of a new
actor exists. This candidate reads such a token as issued under the selected profile, so the
issuance steps required a rejection (line 279). The draft separates selecting the profile from
its applying to a request (lines 160 to 169), and a reviewer reading blind judged these five
cases outside the draft's applicability. Each of them carries a `provisional` field, and both
modes print "provisional" next to its verdict. Until the draft's editors settle the question, a
nonconformant verdict on these five cases is a provisional reading, not an established failure.

## What changed from -01 and -01 with PR #32

Each carried case keeps its earlier expectations in `previous`. Where the verdict or the deciding
rule moved, `change` says why.

| case | -01 | -01+pr32 | editor's copy | why |
|---|---|---|---|---|
| AC-03 | ambiguous | nonconformant | nonconformant | the token carries `act` regardless of requested scope (line 603), read with the mandatory issuance steps (lines 269 to 279) |
| AC-08 | nonconformant | nonconformant | conformant | the -01 rule against `client_profile` inside `act` is gone, and undefined actor members are permitted and ignored (line 211) |
| RT-03 | conformant | conformant | conformant | now with a stated cause and a checked code. A refresh token whose recorded chain cannot be reproduced is unusable, error `invalid_grant` (lines 708, 717) |
| CC-01 | conformant | conformant | outside-delegated-issuance | no applicability condition holds and no `act` is issued |
| CC-02 | nonconformant | nonconformant | nonconformant (provisional) | deciding rule is now that the actor identifies the subject (lines 232, 362) |
| AC-01 | conformant | conformant | conformant | `sub_profile` is no longer defined by the base, so `act.sub_profile` is an extension member |

Every other carried case keeps its verdict under a renamed rule. AC-04, AC-05 and AC-09 are
provisional, as described above.

## New cases

| ids | rule tested |
|---|---|
| AC-05-noreq | shared registration, no requirement for delegation, no `act`: outside delegated issuance |
| AC-05-req-fallback, CC-04 | policy requires delegation and the AS issues a token without `act`, on authorization code and on client credentials (lines 169, 348) |
| AC-05-req-reject | the same requirement, rejected with `actor_unauthorized`: conformant |
| AC-05-req-wrongcode | the same requirement, rejected with `invalid_request`: the inputs are valid, so the code is `actor_unauthorized` |
| AC-10, AC-12, AC-15 | actor object grammar: a nested `act` that is a string, an explicit null `act`, an actor without `sub` |
| AC-11 | a well-formed prior actor invented under the new actor on a grant with no inbound chain (line 356) |
| AC-13, AC-14 | the issued token substitutes the subject or rewrites `client_id` (lines 397, 399) |
| RT-05, RT-08 | the AS states the recorded chain cannot be reproduced, then answers `invalid_request`, or issues a token anyway |
| RT-06, RT-10 | parsed JSON equality: member order may differ (conformant), the number 1 and `true` are different values (nonconformant) |
| RT-07 | the refreshed token drops a prior actor (line 609) |
| RT-09 | a refresh rejection with no stated cause: not evaluated |
| RT-11, RT-12, RT-13 | a recorded chain carried unchanged although it is malformed, lacks `iss`, or names the subject as actor (lines 289, 295, 611) |
| CC-03 | a `client_credentials` token with `act` naming another party: no source of a new actor on that grant (provisional) |
| XX-01, XX-02 | input guards: a malformed outcome and an uncovered grant type are not evaluated |

## How to run

Regression, comparing each verdict with the case's `expect` and `expect_rule`:

```
python3 -I check.py vectors.json
python3 -I mutate.py
```

To test a server, give it each case's inputs, replace `outcome` with what it returned, and run
the classification mode, which prints a verdict per case and compares nothing:

```
python3 -I check.py vectors.json --classify
```

The regression mode's exit status says whether the checker still agrees with these canned
outcomes. It does not say whether a server conforms.

`mutate.py` alters one rule of `check.py` at a time and fails unless some case catches every
change. It reports whether each kill changed a verdict or only the deciding rule. At the revision
submitted, the submitter's own run on Python 3 printed
`text ed-1c59fbb: 38/38 cases matched expectation` and `30/30 mutants killed`, each with exit 0.
One kill (`no-object-type-check`) happens by crashing the checker, one (`no-malformed-outcome-guard`)
changes only the deciding rule, and every other kill changes a verdict. An empty case file exits 2. One mutant puts back the -01 rule against `client_profile`, so a checker still reading
-01 fails. These results show that the checker agrees with the expected results and that every
rule has a case depending on it. They say nothing about any authorization server.

## Evidence

No authorization server has been run against these cases.

Before submission, model reviewers working for the submitter read the expected results and the
checker in three separate passes. These readings are author-produced, not runs.

- One reviewer received the draft and the cases with expected results removed, and nothing
  else. On the fourteen cases it judged as conformant or nonconformant, it agreed with every
  expected verdict. It marked RT-03 and RT-05 not evaluated because no failure cause was stated,
  which is now stated. It noted that no case stated profile selection, which every case now
  states. It also marked seven cases with no applicability trigger as not evaluated. CC-01 and
  AC-05-noreq now use the boundary verdict. For AC-04, AC-05, AC-09, CC-02 and CC-03, where the
  token carries `act`, this candidate keeps nonconformant as a provisional reading, described
  above.
- The other reviewer saw an earlier version of these expected results before judging, so its
  review was independent but not blind. It found that RT-03 and RT-05 lacked a stated cause, that
  CC-01 and AC-05-noreq were presented as conformant delegated tokens, and two gaps in the checker
  (a nested `act` that is not an object, an invented prior actor). All four are corrected here.
- A further review of the checker found that structural validation, JSON equality, delegation
  requirements on other grants, subject and client substitution, and refresh error causes were
  not enforced. Those are corrected here, each with a case, and the regression and server modes
  are now separate.
- A last pass found that an empty case file, an outcome holding both an error and a token, and a
  rejection on an uncovered grant type were accepted. Those are now guarded.

## Known limitations

- Only the issuing server is judged. Token Exchange (including `may_act`), JWT assertion grants,
  presenter binding and `cnf`, resource server processing, introspection, depth limits and
  metadata are not covered. A local policy list naming one client as actor for a user is a
  policy rule basis on the authorization code grant. The `may_act` rule about naming the
  authenticated client applies to Token Exchange and is not tested here.
- Grant types other than authorization code, refresh token and client credentials are not
  evaluated. Required delegation on a refresh with no recorded chain is not evaluated.
- Actor `sub` and `iss` are checked only as JSON strings. The StringOrURI syntax (RFC 7519
  section 2) is not covered, so a malformed identifier carried unchanged on refresh passes.
- Identifier reconciliation and tenant namespaces are not covered. `E-self` and `E-derive` use
  exact identifier equality under the assumptions above.
- Refresh policy denials (`invalid_scope`, `invalid_target`), the refresh rechecks of issuer trust
  and depth, recorded omission signals and refresh key binding are not covered. A refresh
  rejection whose stated cause is not an unreproducible chain is not evaluated.
- No case covers the subject-equals-actor rule on the authorization code grant, where the draft
  gives an input-validation error or `actor_unauthorized` depending on which check fires first.
  CC-02 and RT-13 cover the rule on other grants.
- Extension members in AC-01 and AC-08 are judged only as permitted members. Whether a recipient
  needs them (the privacy recommendation at line 810) is not judged.
- The checker encodes one reading of the draft. A correction from the draft's editors overrides
  it.
