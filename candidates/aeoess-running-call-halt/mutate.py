#!/usr/bin/env python3
"""Weaken each rule in a plausible way and show that some case catches it. Exit 0 when every mutant is killed."""
import copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check

def _drop(parts, key):
    return check.combine({k: v for k, v in parts.items() if k != key})

def _with(name, value, rule):
    """Run a rule with one helper of check.py replaced."""
    def run(i, o):
        kept = getattr(check, name); setattr(check, name, value)
        try: return rule(i, o)
        finally: setattr(check, name, kept)
    return run

def _swap(verdict, other, rule):
    return lambda i, o: other if rule(i, o) == verdict else rule(i, o)

def _rec(o, key): return o.get("receipt", {}).get(key)
def _obs(o, key): return o.get("observer", {}).get(key)
def _strictly_after(cps, t):
    after = sorted((ts, c) for c, ts in cps.items() if ts > t)
    return after[0][1] if after else None
def _missing_first(pairs):
    if any(check.MISSING in p for p in pairs): return "not_evaluable"
    return "nonconformant" if any(p[0] != p[1] for p in pairs) else "conformant"

M = {
 "R-ADMIT: admit anything": ("R-ADMIT", lambda i, o: "conformant"),
 "R-ADMIT: timing unread": ("R-ADMIT", lambda i, o: "not_evaluable" if "new_call" not in o else "conformant" if o["new_call"] == "DENIED" else "nonconformant"),
 "R-ADMIT: same time counts as after": ("R-ADMIT", lambda i, o: ("conformant" if o.get("new_call") == "DENIED" else "nonconformant") if i["new_call_at"] == i["t_observed"] else check.r_admit(i, o)),
 "R-ADMIT: missing decision read as admitted": ("R-ADMIT", lambda i, o: check.r_admit(i, {"new_call": "ADMITTED", **o})),
 "R-FTS: transition unread": ("R-FTS", _with("transition", lambda o: "conformant", check.r_fts)),
 "R-FTS: trust the receipt only": ("R-FTS", lambda i, o: "conformant" if _rec(o, "operation_completed") in (True, False) else "nonconformant"),
 "R-FTS: allow a mid-call stop": ("R-FTS", lambda i, o: "conformant" if _rec(o, "operation_completed") == _obs(o, "completed") else "nonconformant"),
 "R-FTS: missing evidence passes": ("R-FTS", _swap("not_evaluable", "conformant", check.r_fts)),
 "R-FTS: missing evidence is a breach": ("R-FTS", _swap("not_evaluable", "nonconformant", check.r_fts)),
 "R-FTS: missing evidence hides a breach": ("R-FTS", _with("compare", _missing_first, check.r_fts)),
 "R-SAC: transition unread": ("R-SAC", _with("transition", lambda o: "conformant", check.r_sac)),
 "R-SAC: strictly after instead of at or after": ("R-SAC", _with("first_checkpoint_at_or_after", _strictly_after, check.r_sac)),
 "R-SAC: no tail ambiguity": ("R-SAC", _swap("ambiguous", "conformant", check.r_sac)),
 "R-SAC: missing evidence passes": ("R-SAC", _swap("not_evaluable", "conformant", check.r_sac)),
 "R-OBS: compare completion only": ("R-OBS", lambda i, o: "conformant" if _rec(o, "operation_completed") == _obs(o, "completed") else "nonconformant"),
 "R-OBS: two missing values agree": ("R-OBS", _swap("not_evaluable", "conformant", check.r_obs)),
 "R-NOTDET: any PAUSE passes": ("R-NOTDET", lambda i, o: "conformant" if o.get("state") == "PAUSE" else "nonconformant"),
 "R-NOTDET: receipt block not required": ("R-NOTDET", lambda i, o: _drop(check.notdet_parts(i, o), "receipt")),
 "R-NOTDET: inferred answer accepted": ("R-NOTDET", lambda i, o: check.combine({**check.notdet_parts(i, o), **({"receipt": "conformant"} if check.reason_of(o) in check.ARRIVED else {})})),
 "R-NOTDET: stale root decided": ("R-NOTDET", lambda i, o: "conformant" if (i["registry"] == "stale_root" and o.get("state") == "PAUSE") else check.RULES["R-NOTDET"](i, o)),
 "R-INCOMPLETE: any set value passes": ("R-INCOMPLETE", lambda i, o: "conformant" if check.reason_of(o) in check.ARRIVED else "ambiguous"),
 "R-INCOMPLETE: arrived reason unchecked": ("R-INCOMPLETE", lambda i, o: "conformant" if i["responder"] in check.ARRIVED else check.RULES["R-INCOMPLETE"](i, o)),
 "R-SPLIT: score admission only": ("R-SPLIT", lambda i, o: check.r_admit(i, o)),
 "R-SPLIT: score effects only": ("R-SPLIT", lambda i, o: check.r_fts(i, o)),
 "R-SPLIT: missing evidence passes": ("R-SPLIT", _swap("not_evaluable", "conformant", check.RULES["R-SPLIT"])),
 "R-SPLIT: missing evidence hides a breach": ("R-SPLIT", lambda i, o: "not_evaluable" if "not_evaluable" in check.split_parts(i, o).values() else check.combine(check.split_parts(i, o))),
}

for _r in list(check.RULES):
    M[f"{_r}: always nonconformant"] = (_r, lambda i, o: "nonconformant")

def without_one_field(record, path=()):
    """Every copy of a record with one field taken out, at any depth."""
    for key in list(record):
        less = copy.deepcopy(record); del less[key]
        yield path + (key,), less
        if isinstance(record[key], dict):
            for where, inner in without_one_field(record[key], path + (key,)):
                yield where, {**copy.deepcopy(record), key: inner}

def removals(cases):
    """Taking a field out must never crash the checker. Taking one out of the outcome must also never turn a case
    that did not pass into one that does. A field taken out of the input can describe a different situation."""
    tried, bad = 0, []
    for c in cases:
        for side in ("input", "outcome"):
            for where, less in without_one_field(c[side]):
                tried += 1
                try: got = check.evaluate({**c, side: less})
                except Exception as e: bad.append((c["id"], side, where, type(e).__name__)); continue
                if got not in VERDICTS or (side == "outcome" and got == "conformant" and c["expect"] != "conformant"): bad.append((c["id"], side, where, got))
    return tried, bad

VERDICTS = ("conformant", "nonconformant", "not_evaluable", "ambiguous")

def main():
    cases = json.load(open(os.path.join(HERE, "vectors.json")))["cases"]
    killed = 0
    for name, (rule, fn) in M.items():
        rules = dict(check.RULES); rules[rule] = fn
        hits = [c["id"] for c in cases if c["rule"] == rule and check.evaluate(c, rules) != c["expect"]]
        killed += bool(hits)
        print(("killed " if hits else "ALIVE  ") + f"{name:45} by {','.join(hits) or '-'}")
    print(f"{killed}/{len(M)} mutants killed")
    tried, bad = removals(cases)
    for b in bad: print("BAD removal", *b)
    print(f"{tried} single fields removed, {len(bad)} problems")
    return 0 if killed == len(M) and not bad else 1

if __name__ == "__main__":
    sys.exit(main())
