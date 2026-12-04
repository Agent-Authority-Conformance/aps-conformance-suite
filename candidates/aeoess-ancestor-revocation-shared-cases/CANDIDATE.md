# Candidate: aeoess-ancestor-revocation-shared-cases

Five scenarios on what a relying party decides when the parent of a presented delegation is
revoked, has a status that cannot be established, cannot be obtained at all, or is fine. They are stated without any one protocol's record
format, so that several projects can write the same scenarios in their own records and report
their results side by side. This directory also holds APS run records for both revisions, against the Agent Passport
System SDK. This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture and
adds nothing to the lab's schema, failure classes or verifier behavior.

## Submitter

Tymofii Pidlisnyi (Agent Passport System), who also wrote draft-pidlisnyi-aps and the SDK the
included run uses.

## Normative target

There is no single normative text. The scenarios come from a thread on the W3C Agent Trust
Protocol Community Group list, public-agentprotocol@w3.org, 2026-11-28, subject "The
Accountable Agents Framework (AAF)", where the chair asked to keep an unavailable parent status
apart from a known revoked parent and to pin one shared set. `scenarios.json` is the
submitter's wording of the five revision 2 cases, developed from the original three. Each project that runs them names its own normative
text for its expected outcomes.

The included APS run reports what the SDK does. This revision does not tie each APS outcome to
a numbered clause of draft-pidlisnyi-aps.

## Source

This directory. `scenarios.json` holds the shared scenarios. `aps/run.mts` writes them as APS
records and runs the published npm package `agent-passport-system` 9.0.4
(https://github.com/agent-passport-system/agent-passport-system, tag v9.0.4, commit
`96d2bd98f205bae3ab58fa3d53a2f0c662a3dbce`), imported from the package root only. The version is
pinned in this directory's own `package.json` and `package-lock.json`, because the lab root
pins an earlier SDK version.

## License

Apache-2.0, the license of this repository.

## What the cases test

A principal authorizes a delegator for `payments:send`. The delegator authorizes a sub-agent
for the same action class. The sub-agent presents the chain and asks to act. The child
authorization is never revoked. Unless a case says otherwise, the verifier holds the
authenticated parent and can check the child against it.

| case | condition | what is asked |
|---|---|---|
| AR-1 | the principal revoked the parent, and the verifier holds that revocation. The parent itself asks for no status check | does a known revoked ancestor end the sub-agent's authority, with no such instruction in the parent |
| AR-2a | the verifier cannot establish the parent's current status, and the parent itself requires a status check | what status and decision follow |
| AR-2b | the same, and the parent itself states no status check requirement | does the project's own verification rule still require the status, or does the chain go on to its remaining conditions |
| AR-3 | both authorizations have a known, active status | positive control, what status and decision follow for the otherwise valid chain |
| AR-4 | the child names a parent whose record the verifier cannot obtain | what follows when the verifier holds the child alone |

Each project reports its authority status in its own vocabulary, the authorization decision
where it defines one, and the reason. It may add diagnostics about the verification activity,
for example whether a status check was attempted. No shared reason vocabulary is defined. Two
projects may legitimately report different outcomes for the same case, and AR-2b is where the
list discussion expects that.

`control.mjs` is the harness control proposed on the list by Lars Kroehl. It reruns the APS
adapter with the ancestor status check bypassed, with the scenario inputs and the expected
outcomes left unchanged, and requires the suite to fail on exactly the cases the adapter
declares as depending on that check. Which cases a control like this must fail is for each
project's adapter to declare from its own rules.

## Revisions

- **Revision 1**, commit `f48237a`. Three cases, AR-1, AR-2 and AR-3. Its run is kept as
  `runs/aps-9.0.4-revision-1.json`.
- **Revision 2**, after feedback on the list on 2026-11-28. AR-2 now says the verifier holds
  the authenticated parent and lacks only its current status, as Larry Lewis clarified in
  answer to Alan Karp. AR-2 is split into AR-2a and AR-2b by whether the parent itself requires
  a status check, a distinction Lars Kroehl raised. AR-4 is added for a parent record that
  cannot be obtained, as Larry Lewis proposed. The report gains optional diagnostics, after
  Xinghua Zhao's point that not checking and being unable to establish status are different.
  AR-1 now says the parent asks for no status check.

## Run

```
cd candidates/aeoess-ancestor-revocation-shared-cases
npm ci
node --import tsx aps/run.mts
node control.mjs
```

Tested with Node 24.11.1 on macOS. Both commands exit 0. The first prints the result as JSON
and writes `runs/aps-9.0.4-revision-2.json`.

## Results by project

| case | APS 9.0.4, authority status | APS harness decision | APS reason |
|---|---|---|---|
| AR-1 | `invalid` | deny | `REVOKED` at chain position 0, the parent |
| AR-2a | `indeterminate` | deny | `REVOCATION_UNKNOWN` at chain position 0, the parent |
| AR-2b | `indeterminate` | deny | `REVOCATION_UNKNOWN` at chain position 0, the parent |
| AR-3 | `valid` | allow | chain valid, scope covers the action class |
| AR-4 | `invalid` | deny | `ROOT_UNTRUSTED` at chain position 0, which here is the child |

The authority status comes from the SDK. For AR-1, AR-2a, AR-2b and AR-4 the harness formats
the SDK's failure code and chain position as the reason. For AR-3 the harness supplies the
reason text. The decision is also a rule of the harness, allow only when the chain is valid and
the leaf scope covers the action class. In draft-pidlisnyi-aps a valid chain is admissibility
and not authorization to dispatch.

`invalid`, `indeterminate` and `valid` are the SDK's own status words, reported as returned.
They are not offered as shared vocabulary, and this candidate does not equate them with the
terms of any specification, including draft-pidlisnyi-aps.

Three things about the APS rows:

- AR-2a and AR-2b are the same APS records. An APS delegation has no field that asks for a
  status check, and the adapter invents none. The SDK's chain verification requires an active status for every member
  once revocation checking is reached, so the two cases give the same result.
- In AR-4 the SDK does not say that a parent is missing. Given the child alone, it reports that
  the first record presented is not a root the verifier accepts. The expected value for AR-4
  was set after the first run of that case and then read against the SDK's chain rules. The
  code depends on the verifier's trust policy. With a policy that accepts the child's issuer as
  a root, the SDK returns `PARENT_MISMATCH` at position 0, because a full chain's first record
  must name no parent. The request is denied either way.
- The run records, under `diagnostics`, each status question the SDK put to the harness: the
  chain position, the answer given, whether the control bypassed the check, and whether the
  backing resolver was called. In AR-2a and AR-2b the parent was asked about and the resolver
  answered `unknown`. In bypass mode the harness answers `active` for the parent without
  calling the resolver, and the record says so. This is harness instrumentation, not an SDK
  output.

The control declares AR-1, AR-2a and AR-2b as depending on the ancestor status check. With the
check bypassed those three are observed as `valid` and allow and the suite fails on exactly
them. For AR-3 and AR-4 the authority status, decision and reason are unchanged. The control
also requires the inputs of every case to be identical in both modes, by digest.

Other projects, not run here:

- **AAE (draft-kroehl-agentic-trust-aae-03).** Reported by the draft's author on the list and
  not run in this candidate: a known revoked parent makes every descendant invalid under the
  relying-party rule of Section 7.5, and a parent whose status cannot be established is refused
  under the fail-closed treatment of `revocation_check` in Sections 2.4 and 6.1, where the
  mandate carries that member. The author said he would supply matching vectors and their
  commit. No AAE row is entered until that pin exists.
- **ATP.** The Community Group chair offered to map these cases once the set is pinned. No row
  yet.

## Evidence

| date (UTC, as recorded by the runner) | runner | revision | claims | mode | relationship | result |
|---|---|---|---|---|---|---|
| 2026-11-28 | Tymofii Pidlisnyi, macOS arm64, Node 24.11.1 | `agent-passport-system` 9.0.4, revision 1 of this candidate | AR-1, AR-2, AR-3 for APS, and the harness control | Mode A | author-produced: the runner wrote the scenarios, the harness and the SDK | 3 of 3 as expected, control 8 of 8, `runs/aps-9.0.4-revision-1.json` |
| 2026-11-29 | Tymofii Pidlisnyi, macOS arm64, Node 24.11.1 | `agent-passport-system` 9.0.4, revision 2 of this candidate | AR-1, AR-2a, AR-2b, AR-3, AR-4 for APS, and the harness control | Mode A | author-produced: the runner wrote the scenarios, the harness and the SDK | 5 of 5 as expected, control 10 of 10, `runs/aps-9.0.4-revision-2.json` |

## Known limitations

- One implementation is run, and its author wrote the scenarios, the harness and the expected
  values. Nothing here is an independent run and nothing establishes conformance to any
  specification.
- The scenarios are the submitter's wording of a list discussion. The other projects have not
  yet confirmed that the wording matches what they would test. The split of AR-2 has an APS
  result only, so the difference it is meant to show is not yet shown by any run here.
- The expected value for AR-4 was written after seeing the SDK's result, not before.
- AR-2a and AR-2b are written in APS as a revocation store that does not track the parent. Other ways of
  failing to establish status, such as an unreachable endpoint or a stale answer, are not
  exercised.
- The control disables the ancestor check in the harness's resolver, not inside the SDK. It
  shows that the suite fails when ancestors are reported active without being checked. It does
  not test an SDK build with the check removed.
- Fixed test keys, example DIDs, one action class, one chain of depth two. The issuer-side
  incomplete cascade, revocation of the child itself and timing against a request in flight are
  not covered.
