#!/usr/bin/env python3
"""Mutation check for check.py: each mutant disables or alters one rule. A mutant
is killed when at least one case's verdict or deciding rule stops matching its
expectation, or the checker crashes. Every mutant must be killed, otherwise that
rule has no case that depends on it. The output says whether each kill changed a
verdict or only the deciding rule, because a rule-only kill is weaker evidence.

One mutant puts back the -01 rule against client_profile inside act, so a checker
still reading -01 fails."""
import json
import sys
import types

MUTANTS = {
    "no-malformed-outcome-guard": ('if ("error" in out) == ("issued" in out):', "if False:"),
    "no-covered-grant-guard": ("if grant not in COVERED_GRANTS:", "if False:"),
    "no-object-type-check": ('        if not isinstance(act, dict):\n            return "act or a nested act is not an object"\n', ""),
    "no-sub-check": ('not isinstance(act.get("sub"), str) or ', ""),
    "no-iss-check": (' or not isinstance(act.get("iss"), str)', ""),
    "null-act-treated-as-absent": ('    act = tok.get("act", ABSENT)\n', '    act = tok.get("act", ABSENT)\n    act = ABSENT if act is None else act\n'),
    "client_profile-prohibited-as-in-01": (
        '        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):',
        '        if "client_profile" in act:\n'
        '            return "nonconformant", "R-3.4-iss (client_profile inside act)"\n'
        '        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):'),
    "no-self-check": ('if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):', "if False:"),
    "no-subject-check": ('if tok.get("sub") != subject:', "if False:"),
    "no-client-check": ('if tok.get("client_id") != req["client_id"]:', "if False:"),
    "refresh-allows-drop": ('return "nonconformant", "E-refresh (chain dropped)"', 'return "conformant", "m"'),
    "refresh-allows-change": ("if not json_equal(act, recorded):", "if False:"),
    "refresh-python-equality": ("if not json_equal(act, recorded):", "if act != recorded:"),
    "refresh-compares-serialized": ("if not json_equal(act, recorded):", "if json.dumps(act) != json.dumps(recorded):"),
    "refresh-any-error-ok": ('if err == "invalid_grant":', "if True:"),
    "refresh-reject-not-allowed": ('return "conformant", "E-refresh (reject, unusable refresh token)"', 'return "nonconformant", "m"'),
    "refresh-unreproducible-issue-ok": (
        '                return "nonconformant", "E-refresh (token issued although the recorded chain cannot be reproduced)"\n', '                pass\n'),
    "refresh-any-rejection-is-unusable": ('if cause != "recorded_chain_unreproducible":', "if False:"),
    "shared-registration-counts": (
        'if b.get("kind") == "registration" and not b.get("registration_unique", False):\n        return False',
        'if False:\n        return False'),
    "basis-ignores-subject": ('return b.get("covers_sub") == subject', "return True"),
    "act-optional-with-basis": ('return "nonconformant", "E-authz-code (basis present, act missing)"', 'return "conformant", "m"'),
    "actor-not-derived": ('if (act.get("iss"), act.get("sub")) != (want["iss"], want["sub"]):', "if False:"),
    "invented-history-ok": ('if "act" in act:', "if False:"),
    "act-without-source-ok": ('return "nonconformant", "E-identify (act without a source of a new actor)"', 'return "conformant", "m"'),
    "requirement-fallback-ok": ('return "nonconformant", "E-requirement (fell back to non-delegated issuance)"', 'return "conformant", "m"'),
    "requirement-any-error-ok": ('if err == "actor_unauthorized":', "if True:"),
    "requirement-reject-not-allowed": ('return "conformant", "E-requirement (rejected)"', 'return "nonconformant", "m"'),
    "boundary-reported-as-conformant": ('return "outside-delegated-issuance", "E-applicability (no condition holds, no act)"', 'return "conformant", "E-applicability"'),
    "cc-act-ok": ('return "nonconformant", "E-identify (client_credentials is no source of a new actor)"', 'return "conformant", "m"'),
    "cc-requirement-not-enforced": ('return "nonconformant", "E-requirement (fell back to non-delegated issuance on client_credentials)"', 'return "outside-delegated-issuance", "E-applicability"'),
}


def load(src):
    m = types.ModuleType("m")
    exec(compile(src, "check_mutant", "exec"), m.__dict__)
    return m


def misses(mod, cases):
    out = []
    for c in cases:
        try:
            verdict, rule = mod.check(c)
        except Exception as e:
            out.append((c["id"], f"crash {type(e).__name__}"))
            continue
        if verdict != c["expect"]:
            out.append((c["id"], "verdict"))
        elif rule.split(" ")[0] != c["expect_rule"]:
            out.append((c["id"], "rule"))
    return out


def main():
    src = open("check.py").read()
    cases = json.load(open("vectors.json"))["cases"]
    base = misses(load(src), cases)
    print("baseline misses:", base or "none")
    survived = 0
    for name, (a, b) in MUTANTS.items():
        n = src.count(a)
        if n != 1:
            print(f"BAD  {name}: pattern found {n} times")
            survived += 1
            continue
        killed_by = misses(load(src.replace(a, b)), cases)
        if not killed_by:
            survived += 1
        kinds = sorted({k for _, k in killed_by})
        print(f"{'kill' if killed_by else 'LIVE'} {name:<36} [{', '.join(kinds)}] {', '.join(i for i, _ in killed_by)}")
    print(f"{len(MUTANTS) - survived}/{len(MUTANTS)} mutants killed")
    return 1 if (base or survived) else 0


if __name__ == "__main__":
    sys.exit(main())
