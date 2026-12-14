#!/usr/bin/env python3
"""Mutation check for check.py: each mutant disables or alters one rule. A mutant
is killed when at least one case's verdict or deciding rule stops matching its
expectation, or the checker crashes. Every mutant must be killed, otherwise that
rule has no case that depends on it.

The first mutant puts back the -01 rule against client_profile inside act, so it
also checks that this family really judges the editor's copy and not -01."""
import json
import sys
import types

MUTANTS = {
    "no-iss-check": ('if "sub" not in obj or "iss" not in obj:', 'if "sub" not in obj:'),
    "client_profile-prohibited-as-in-01": (
        '        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):',
        '        if any("client_profile" in o for o in act_objects(act)):\n'
        '            return "nonconformant", "R-3.4-iss (client_profile inside act)"\n'
        '        if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):'),
    "no-self-check": ('if (act.get("iss"), act.get("sub")) == (tok.get("iss"), tok.get("sub")):', "if False:"),
    "refresh-allows-drop": ('return "nonconformant", "E-refresh (chain dropped)"', 'return "conformant", "m"'),
    "refresh-allows-change": ("if act != recorded:", "if False:"),
    "refresh-compares-serialized": ("if act != recorded:", "if json.dumps(act) != json.dumps(recorded):"),
    "refresh-any-error-ok": ('if err == "invalid_grant":', "if True:"),
    "refresh-reject-not-allowed": ('return "conformant", "E-refresh (reject, unusable refresh token)"', 'return "nonconformant", "m"'),
    "shared-registration-counts": (
        'if b.get("kind") == "registration" and not b.get("registration_unique", False):\n        return False',
        'if False:\n        return False'),
    "basis-ignores-sub": ('return b.get("covers_sub") == sub', "return True"),
    "act-optional-with-basis": ('return "nonconformant", "E-authz-code (basis present, act missing)"', 'return "conformant", "m"'),
    "actor-not-derived": ('if (act.get("iss"), act.get("sub")) != (want["iss"], want["sub"]):', "if False:"),
    "act-without-basis-ok": ('return "nonconformant", "E-identify (act without a basis covering this sub)"', 'return "conformant", "m"'),
    "requirement-fallback-ok": ('return "nonconformant", "E-requirement (fell back to non-delegated issuance)"', 'return "conformant", "m"'),
    "requirement-any-error-ok": ('if err == "actor_unauthorized":', "if True:"),
    "requirement-reject-not-allowed": ('return "conformant", "E-requirement (rejected)"', 'return "nonconformant", "m"'),
    "cc-act-ok": ('return "nonconformant", "E-identify (client_credentials is no source of a new actor)"', 'return "conformant", "m"'),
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
            out.append(f"{c['id']}(crash {type(e).__name__})")
            continue
        if verdict != c["expect"] or rule.split(" ")[0] != c["expect_rule"]:
            out.append(c["id"])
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
        print(f"{'kill' if killed_by else 'LIVE'} {name:<36} {', '.join(killed_by)}")
    print(f"{len(MUTANTS) - survived}/{len(MUTANTS)} mutants killed")
    return 1 if (base or survived) else 0


if __name__ == "__main__":
    sys.exit(main())
