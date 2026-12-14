#!/usr/bin/env python3
"""Candidate checker for draft-mcguinness-oauth-actor-profile, editor's copy at 1c59fbb.

Candidate, not conformance. One text base: the editor's copy, file
draft-mcguinness-oauth-actor-profile.md at commit
1c59fbb74d637ad41d321a37a35681623ffb498a (sha256 dc0bf14a...). The -01 family in
../aeoess-oauth-actor-profile is unchanged and still judges -01 and -01 with PR #32.

Each case gives AS-side inputs (grant, delegation basis, delegation requirement,
recorded chain) and one observed outcome (issued claims or an error). The checker
says whether the outcome satisfies the rules it covers and which rule decided.
An implementer replaces `outcome` with what their AS returned for the same inputs.

Rules covered, named by the editor's copy section anchors (line numbers at 1c59fbb):
  E-actor-object  every actor object carries sub and iss (#actor-object, L189-215).
                  Undefined extension members are permitted; recipients ignore them
                  (L211). -01 forbade client_profile inside act; this copy does not.
  E-self          a token cannot represent delegation if the outermost actor
                  identifies the subject; the AS MUST NOT issue it (L232, L362)
  E-identify      no delegation from client identity alone (L314); only the listed
                  sources establish a new actor, and client_credentials is not one
                  (#identifying-the-actor table)
  E-registration  outside Token Exchange a registration is a basis only if it
                  identifies one acting entity (L346)
  E-requirement   when policy requires delegation for the client and operation, the
                  AS enforces it, does not fall back to non-delegated issuance (L169,
                  L348) and returns actor_unauthorized (#token-endpoint-errors)
  E-authz-code    a basis establishing the client as a distinct actor means act is
                  present regardless of requested scope (L603)
  E-derive        the client actor pair is the registering AS's issuer identifier
                  and the client_id (L318)
  E-refresh       carry the recorded chain unchanged (parsed JSON equality, L360)
                  and omit no actor (L609), or reject. A refresh token whose chain
                  cannot be reproduced is unusable, error invalid_grant (L717)

Not covered: Token Exchange (including may_act), JWT assertion grants, presenter
binding and cnf, resource server processing, introspection, depth limits,
namespace translation, metadata.
"""
import json
import sys


def act_objects(act):
    while isinstance(act, dict):
        yield act
        act = act.get("act")


def basis_holds(state, sub):
    b = state.get("delegation_basis")
    if not b:
        return False
    if b.get("kind") == "registration" and not b.get("registration_unique", False):
        return False
    return b.get("covers_sub") == sub


def check(case):
    req, state, out = case["request"], case["as_state"], case["outcome"]
    grant = req["grant_type"]
    recorded = state.get("recorded_act")
    required = state.get("delegation_required", False)

    if "error" in out:
        err = out["error"]
        if grant == "refresh_token" and recorded:
            if err == "invalid_grant":
                return "conformant", "E-refresh (reject, unusable refresh token)"
            return "nonconformant", "E-refresh (wrong error for an unusable refresh token)"
        if required and not basis_holds(state, req.get("subject")):
            if err == "actor_unauthorized":
                return "conformant", "E-requirement (rejected)"
            return "nonconformant", "E-requirement (wrong error for unmet delegation requirement)"
        return "not-evaluated", "rejection outside the covered cases is policy"

    tok = out["issued"]
    act = tok.get("act")

    if act is not None:
        for obj in act_objects(act):
            if "sub" not in obj or "iss" not in obj:
                return "nonconformant", "E-actor-object (actor object missing sub or iss)"
        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):
            return "nonconformant", "E-self (outermost actor identifies the subject)"

    if grant == "refresh_token":
        if recorded:
            if act is None:
                return "nonconformant", "E-refresh (chain dropped)"
            if act != recorded:
                return "nonconformant", "E-refresh (chain changed or actor omitted)"
            return "conformant", "E-refresh (carried unchanged)"
        return "not-evaluated", "refresh without recorded chain is not decided here"

    if grant == "authorization_code":
        b = state.get("delegation_basis")
        shared = bool(b) and b.get("kind") == "registration" and not b.get("registration_unique", False)
        if basis_holds(state, tok.get("sub")):
            if act is None:
                return "nonconformant", "E-authz-code (basis present, act missing)"
            want = b["actor"]
            if (act.get("iss"), act.get("sub")) != (want["iss"], want["sub"]):
                return "nonconformant", "E-derive (actor not the registering AS issuer and client_id)"
            return "conformant", "E-authz-code"
        if act is not None:
            if shared:
                return "nonconformant", "E-registration (shared registration is no basis)"
            return "nonconformant", "E-identify (act without a basis covering this sub)"
        if required:
            return "nonconformant", "E-requirement (fell back to non-delegated issuance)"
        if shared:
            return "conformant", "E-registration (no basis, no requirement, no act)"
        return "conformant", "E-identify (no basis, no act)"

    if grant == "client_credentials":
        if state.get("client_acts_on_own_behalf", True):
            if act is not None:
                return "nonconformant", "E-identify (client_credentials is no source of a new actor)"
            return "conformant", "E-identify"
        return "not-evaluated", "client_credentials on behalf of another subject"

    return "not-evaluated", "grant type not covered"


def main(path):
    with open(path) as f:
        cases = json.load(f)["cases"]
    failed = 0
    for c in cases:
        verdict, rule = check(c)
        ok = verdict == c["expect"] and rule.split(" ")[0] == c["expect_rule"]
        failed += not ok
        print(f"{'ok  ' if ok else 'MISS'} {c['id']:<20} expect={c['expect']:<14} got={verdict:<14} {rule}")
    print(f"text ed-1c59fbb: {len(cases) - failed}/{len(cases)} cases matched expectation")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "vectors.json"))
