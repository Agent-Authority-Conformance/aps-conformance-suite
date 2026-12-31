# Candidate: aeoess-relinquished-authority

Sixteen cases for one property of delegated authority. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Property

Authority given up earlier in a delegation chain must not become available again through a later delegation.

For example, the first agent may create and read payments. It delegates only reading. If a later agent hands on "create" again, a request to create a payment must be refused, even though the first agent could do it.

The property is stated for any system that passes authority along a chain. It doesn't require a particular record format or verifier. It is the submitter's wording, and no published specification is claimed.

## Submitter and credits

Submitted by Tymofii Pidlisnyi (Agent Passport System), a lab maintainer. The cases follow a discussion on cosai-oasis/ws4-secure-design-agentic-systems#410.

- nimadflow [found](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8239631594) that the position in the chain matters: suites with the violation only at the last step miss a verifier that skips the steps before it. That verifier is `last_step_only` here, and RA-10 to RA-16 answer it.
- flying-coyote [measured](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8221173536) that a check against the first grant alone misses authority that is given up and taken back.
- giskard09 [proposed](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8224780251) the payment actions used here.
- danielcarredano (ADAE) and stafordtituss (AMEP) [added](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8226177358) [cases](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-8229903515) to their own suites and proposed publishing how weak verifiers score.

None of them has reviewed this candidate.

## Cases

Every chain has five grants. `grants[0]` is the first one, and each later grant is made by the holder of the one before it. A grant has three limits: actions, an amount and an end time.

| Cases | What happens | Expected |
|---|---|---|
| RA-01 to RA-04 | Valid controls. Nothing is given up, or the request stays inside what was kept | allow |
| RA-05 | An action is given up and stays given up | refuse |
| RA-06 to RA-09 | An action, an amount or time is taken back by the last agent. In RA-09 the agent just before it had given the action up | refuse |
| RA-10 to RA-16 | An action, an amount or time is taken back in the middle of the chain, at each of the two middle places | refuse |

Every refused request asks for the authority that was given up. A system may refuse the whole chain, or allow only what every grant allows, and both agree with all 16 cases.

They differ on OB-01, where the request uses an action that nobody gave up. That is a design choice, so OB-01 has no expected result.

## How to run

    python3 candidates/aeoess-relinquished-authority/check.py

This runs the example checkers. To score your own system, answer `allow` or `refuse` for each case and pass the file:

    python3 candidates/aeoess-relinquished-authority/check.py results.json

It needs only the Python standard library. `build.py` writes `cases.json` again. For APS, run `node <path to this directory>/aps/run.mjs > results.json` from a directory where `agent-passport-system` is installed.

## What the middle cases add

`check.py` includes 13 defective checkers. With RA-01 to RA-09 only, five of them pass everything:

| Defective checker | RA-01 to RA-09 | All 16 |
|---|---|---|
| `last_step_only`: compares the last grant with the one before it, and the others with the first grant | passes | caught by RA-10 to RA-16 |
| `skips_step_2`: never compares the third grant with the second | passes | caught by RA-10 to RA-12 |
| `skips_step_3`: never compares the fourth grant with the third | passes | caught by RA-13 to RA-16 |
| `skips_step_3_amount`: the same, for the amount only | passes | caught by RA-14 |
| `skips_step_3_time`: the same, for time only | passes | caught by RA-15 |

The other eight are caught either way. All 13 are caught with the full set.

## Evidence

- Author-produced, Mode A, 2026-12-30: two example checkers that respect the property agree with 16 of 16. Each of the 13 defective checkers disagrees with at least one case.
- Author-produced, Mode A, 2026-12-30: agent-passport-system 10.0.5 from npm agrees with 16 of 16. It rejected every chain in this set where authority was taken back. The package judges the chain, and `aps/run.mjs` compares the request with the last grant. This covers one property and these cases, not the verifier in general.
- No independent run.

`initial-finding/` records what the lab covered before these cases, and is kept as it was. `follow-up/` adds the chains that scripts build and the ones stored as encoded text.

## Known limitations

- Three kinds of limit, one chain length. The cases were chosen against the defective checkers listed here, and another defect may pass them. The first delegation can't take anything back, so a verifier that skips only that step isn't tested.
- Taking an action back after a second agent gives it up again isn't covered.
- A system that checks a request against every grant will refuse these requests without comparing grants. That respects the property.
- The grants are taken as true. Signatures, identity and revocation aren't tested, apart from the signed records that `aps/run.mjs` builds with test keys.

## License

Written for this candidate. Apache 2.0.
