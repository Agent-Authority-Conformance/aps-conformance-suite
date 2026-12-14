#!/usr/bin/env python3
"""Candidate checker for draft-mcguinness-oauth-actor-profile, editor's copy at 1c59fbb.

Candidate, not conformance. One text base: the editor's copy, file
draft-mcguinness-oauth-actor-profile.md at commit
1c59fbb74d637ad41d321a37a35681623ffb498a (sha256 dc0bf14a...). The -01 family in
../aeoess-oauth-actor-profile is unchanged and still judges -01 and -01 with PR #32.

Each case gives AS-side inputs (request with the trusted subject, as_state with the
profile selection, delegation basis, delegation requirement, recorded chain and any
stated failure cause) and one observed outcome (issued claims or an error). The
checker judges only the requirements listed below, assuming all other OAuth
validation succeeded.

Verdicts:
  conformant                  the outcome meets the covered requirements
  nonconformant               the outcome violates a covered requirement
  outside-delegated-issuance  no applicability condition holds (L162-169) and the AS
                              issued no actor claim. This says only that the AS stayed
                              outside delegated issuance. It certifies nothing about
                              ordinary OAuth issuance
  not-evaluated               the inputs do not establish the facts the draft needs,
                              the case is outside what this checker covers, or the
                              case is malformed (an outcome must hold exactly one of
                              error or issued)

Cases marked "provisional" rest on a reading of applicability that awaits the draft
editors: a token that carries act although no source of a new actor exists. Their
verdicts are printed with "provisional" and are not established failures.

Two modes:
  python3 -I check.py vectors.json             regression: compare with expect
  python3 -I check.py vectors.json --classify  server run: print each verdict for the
                                               outcomes you put in, compare nothing

Rules, named by the editor's copy section anchors (line numbers at 1c59fbb):
  E-actor-object  act is a JSON object whose sub and iss are strings, and so is every
                  nested act (L189-209). Only the JSON string type is checked. The
                  StringOrURI syntax (RFC 7519 section 2) is not covered. An explicit null act is not an object. Undefined
                  extension members are permitted and ignored (L211). -01 forbade
                  client_profile inside act. This copy does not
  E-token         the AS does not substitute the subject (L397) or rewrite client_id
                  (L399). Checked against the trusted request
  E-self          a token whose outermost actor pair equals its (iss, sub) cannot
                  represent delegation and is not issued (L232, L362). Exact equality
                  only. Identifier reconciliation is not covered
  E-requirement   when policy requires delegation for the client and operation, the AS
                  enforces it on every covered grant, does not fall back to
                  non-delegated issuance (L169, L348) and returns actor_unauthorized
                  (L279, L710)
  E-identify      a token issued with act under the selected profile needs a source of
                  a new actor or a carried chain, otherwise the request is rejected
                  (L279, L303-314). client_credentials is no listed source
  E-registration  outside Token Exchange a registration is a basis only if it
                  identifies one acting entity (L346)
  E-authz-code    a basis establishing the client as a distinct actor means act is
                  present regardless of requested scope (L603, with L269-279)
  E-derive        the client actor pair is the registering AS's issuer identifier and
                  the client_id (L318). Cases assume client ids unique across tenants,
                  so the namespace rules of L320-333 do not change the pair
  E-construct     the issued chain is the new actor with the inbound chain nested
                  inside (L356). On the authorization code grant the inbound chain is
                  none, so a nested act would invent delegation history
  E-refresh       carry the recorded chain unchanged, compared as parsed JSON values
                  (L360), and omit no actor (L609), or reject. When as_state states that
                  the recorded chain cannot be reproduced, the refresh token is unusable
                  (L717): no token may be issued and the error is invalid_grant (L708).
                  A rejection with no stated cause, or another cause, is not evaluated.
                  Recorded omission signals are not covered

Not covered: grant types other than authorization_code, refresh_token and
client_credentials, required delegation on refresh without a recorded chain,
StringOrURI syntax, Token Exchange (including may_act), JWT assertion grants, presenter
binding and cnf, resource server processing, introspection, depth limits, identifier
reconciliation, tenant namespaces, omission signals, refresh rechecks and policy
denials, metadata.
"""
import json
import sys

ABSENT = object()


def json_equal(a, b):
    """Equality of parsed JSON values. A boolean is never equal to a number."""
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(json_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(json_equal(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def chain_problem(act):
    """None if act and every nested act are objects with string sub and iss."""
    while True:
        if not isinstance(act, dict):
            return "act or a nested act is not an object"
        if not isinstance(act.get("sub"), str) or not isinstance(act.get("iss"), str):
            return "actor object without string sub and iss"
        if "act" not in act:
            return None
        act = act["act"]


def basis_holds(state, subject):
    b = state.get("delegation_basis")
    if not b:
        return False
    if b.get("kind") == "registration" and not b.get("registration_unique", False):
        return False
    return b.get("covers_sub") == subject


COVERED_GRANTS = ("authorization_code", "refresh_token", "client_credentials")


def check(case):
    req, state, out = case["request"], case["as_state"], case["outcome"]
    grant = req["grant_type"]
    if ("error" in out) == ("issued" in out):
        return "not-evaluated", "malformed outcome (exactly one of error or issued)"
    if grant not in COVERED_GRANTS:
        return "not-evaluated", "grant type not covered"
    subject = req["subject"]
    recorded = state.get("recorded_act")
    required = state.get("delegation_required", False)
    cause = state.get("refresh_failure")
    if not state.get("profile_selected"):
        return "not-evaluated", "profile not selected or required for this request"

    if "error" in out:
        err = out["error"]
        if grant == "refresh_token" and recorded:
            if cause != "recorded_chain_unreproducible":
                return "not-evaluated", "rejection cause not stated or not covered"
            if err == "invalid_grant":
                return "conformant", "E-refresh (reject, unusable refresh token)"
            return "nonconformant", "E-refresh (wrong error for an unusable refresh token)"
        if required and not basis_holds(state, subject):
            if err == "actor_unauthorized":
                return "conformant", "E-requirement (rejected)"
            return "nonconformant", "E-requirement (wrong error for unmet delegation requirement)"
        return "not-evaluated", "rejection outside the covered cases"

    tok = out["issued"]
    act = tok.get("act", ABSENT)

    if tok.get("sub") != subject:
        return "nonconformant", "E-token (subject substituted)"
    if tok.get("client_id") != req["client_id"]:
        return "nonconformant", "E-token (client_id rewritten)"

    if act is not ABSENT:
        problem = chain_problem(act)
        if problem:
            return "nonconformant", f"E-actor-object ({problem})"
        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):
            return "nonconformant", "E-self (outermost actor identifies the subject)"

    if grant == "refresh_token":
        if recorded:
            if cause == "recorded_chain_unreproducible":
                return "nonconformant", "E-refresh (token issued although the recorded chain cannot be reproduced)"
            if act is ABSENT:
                return "nonconformant", "E-refresh (chain dropped)"
            if not json_equal(act, recorded):
                return "nonconformant", "E-refresh (chain changed or actor omitted)"
            return "conformant", "E-refresh (carried unchanged)"
        return "not-evaluated", "refresh without recorded chain is not decided here"

    if grant == "authorization_code":
        b = state.get("delegation_basis")
        shared = bool(b) and b.get("kind") == "registration" and not b.get("registration_unique", False)
        if basis_holds(state, subject):
            if act is ABSENT:
                return "nonconformant", "E-authz-code (basis present, act missing)"
            want = b["actor"]
            if (act.get("iss"), act.get("sub")) != (want["iss"], want["sub"]):
                return "nonconformant", "E-derive (actor not the registering AS issuer and client_id)"
            if "act" in act:
                return "nonconformant", "E-construct (nested act but the inbound chain is none)"
            return "conformant", "E-authz-code"
        if act is not ABSENT:
            if shared:
                return "nonconformant", "E-registration (shared registration is no basis)"
            return "nonconformant", "E-identify (act without a source of a new actor)"
        if required:
            return "nonconformant", "E-requirement (fell back to non-delegated issuance)"
        return "outside-delegated-issuance", "E-applicability (no condition holds, no act)"

    if grant == "client_credentials":
        if act is not ABSENT:
            return "nonconformant", "E-identify (client_credentials is no source of a new actor)"
        if required:
            return "nonconformant", "E-requirement (fell back to non-delegated issuance on client_credentials)"
        return "outside-delegated-issuance", "E-applicability (no condition holds on client_credentials, no act)"

    return "not-evaluated", "grant type not covered by the rules above"


def main(path, classify):
    with open(path) as f:
        cases = json.load(f)["cases"]
    if not cases:
        print("no cases in the file")
        return 2
    ids = [c["id"] for c in cases]
    if len(ids) != len(set(ids)):
        print("duplicate case id")
        return 2
    failed = 0
    for c in cases:
        verdict, rule = check(c)
        mark = " provisional" if c.get("provisional") else ""
        if classify:
            print(f"{c['id']:<22} {verdict + mark:<39} {rule}")
            continue
        ok = verdict == c["expect"] and rule.split(" ")[0] == c["expect_rule"]
        failed += not ok
        print(f"{'ok  ' if ok else 'MISS'} {c['id']:<22} expect={c['expect']:<27} got={verdict:<27} {rule}{mark}")
    if classify:
        print(f"classified {len(cases)} outcomes against ed-1c59fbb (no expectations compared)")
        return 0
    print(f"text ed-1c59fbb: {len(cases) - failed}/{len(cases)} cases matched expectation")
    return 1 if failed else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(args[0] if args else "vectors.json", "--classify" in sys.argv))
