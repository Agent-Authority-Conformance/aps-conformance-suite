# Candidate: aeoess-ancestor-revocation-shared-cases

Three scenarios on what a relying party decides when an ancestor of a presented delegation is
revoked, cannot be checked, or is fine. They are stated without any one protocol's record
format, so that several projects can write the same scenarios in their own records and report
their results side by side. This directory also holds one run, against the Agent Passport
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
submitter's wording of those three cases. Each project that runs them names its own normative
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
authorization is never revoked.

| case | condition | what is asked |
|---|---|---|
| AR-1 | the principal revoked the parent, and the verifier holds that revocation | does a known revoked ancestor end the sub-agent's authority |
| AR-2 | the verifier has no status source that covers the parent | is an ancestor with unknown status kept apart from a revoked one, and what decision follows under that project's rules |
| AR-3 | both authorizations have a known, active status | positive control, what status and decision follow for the otherwise valid chain |

Each project reports three fields per case: its authority status in its own vocabulary, the
authorization decision where it defines one, and the reason.

`control.mjs` is the harness control proposed on the list by Lars Kroehl. It reruns the APS
harness with the ancestor status check disabled and requires the suite to fail on exactly AR-1
and AR-2, with the scenario inputs and the expected outcomes left unchanged. Which cases a
control like this must fail is for each project's adapter to declare from its own rules. A positive control alone would not show that the harness notices a missing ancestor
check.

## Run

```
cd candidates/aeoess-ancestor-revocation-shared-cases
npm ci
node --import tsx aps/run.mts
node control.mjs
```

Tested with Node 24.11.1 on macOS. Both commands exit 0. The first prints the result as JSON
and writes `runs/aps-9.0.4.json`.

## Results by project

| case | APS 9.0.4, authority status | APS harness decision | APS reason |
|---|---|---|---|
| AR-1 | `invalid` | deny | `REVOKED` at chain position 0, the parent |
| AR-2 | `indeterminate` | deny | `REVOCATION_UNKNOWN` at chain position 0, the parent |
| AR-3 | `valid` | allow | chain valid, scope covers the action class |

The authority status comes from the SDK. For AR-1 and AR-2 the harness formats the SDK's
failure code and chain position as the reason. For AR-3 the harness supplies the reason text.
The decision is also a rule of the harness, allow only when the chain is valid and the leaf
scope covers the action class. In draft-pidlisnyi-aps a valid chain is admissibility and not
authorization to dispatch.

`invalid`, `indeterminate` and `valid` are the SDK's own status words, reported as returned.
They are not offered as shared vocabulary, and this candidate does not equate them with the
terms of any specification, including draft-pidlisnyi-aps.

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

| date (UTC) | runner | revision | claims | mode | relationship | result |
|---|---|---|---|---|---|---|
| 2026-11-28 | Tymofii Pidlisnyi, macOS arm64, Node 24.11.1 | `agent-passport-system` 9.0.4, this candidate's first revision | AR-1, AR-2, AR-3 for APS, and the harness control | Mode A | author-produced: the runner wrote the scenarios, the harness and the SDK | 3 of 3 as expected, control 8 of 8, `runs/aps-9.0.4.json` |

## Known limitations

- One implementation is run, and its author wrote the scenarios, the harness and the expected
  values. Nothing here is an independent run and nothing establishes conformance to any
  specification.
- The scenarios are the submitter's wording of a list discussion. The other projects have not
  yet confirmed that the wording matches what they would test.
- AR-2 is written in APS as a revocation store that does not track the parent. Other ways of
  failing to establish status, such as an unreachable endpoint or a stale answer, are not
  exercised.
- The control disables the ancestor check in the harness's resolver, not inside the SDK. It
  shows that the suite fails when ancestors are reported active without being checked. It does
  not test an SDK build with the check removed.
- Fixed test keys, example DIDs, one action class, one chain of depth two. The issuer-side
  incomplete cascade, revocation of the child itself and timing against a request in flight are
  not covered.
