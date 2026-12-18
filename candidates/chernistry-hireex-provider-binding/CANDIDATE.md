# Hireex provider binding, revision 1

Submitted by @chernistry under Apache-2.0. Original vectors and example gateway
from `chernistry/aps-conformance-suite` at `d4f35925d1d427fb5f44535251db3b47d4f5b08d` in this directory.
The target is the following candidate-local rule, revision 1, proposed for
[APS discussion 289](https://github.com/orgs/agent-passport-system/discussions/289).

A recruiter grants an agent one skills extraction from a fictional CV through
provider A. Each row in `vectors.json` starts with a fresh copy of that grant
and two unused mocks. Only the requested provider changes.

- A request to A should be allowed and send the CV to A once, with no call to B.
- A request to B should be denied before dispatch, with no call to either provider.

Run `python3 candidates/chernistry-hireex-provider-binding/check.py` from the
repository root. The check compares the returned decision and the two observed
call counts separately. It uses only the Python standard library.

The author-produced run of revision 1 passed both cases against the included
example gateway (Mode A). There is no independent run. The check makes no network
calls and tests neither a live Hireex integration nor an APS implementation.
It does not test grant issuance, signatures or reuse. This proposal introduces
no APS requirement.
