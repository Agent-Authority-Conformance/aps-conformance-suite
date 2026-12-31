"""Scores results, or shows which example checkers the cases can tell apart. Python standard library only.
  python3 check.py                 run the example checkers
  python3 check.py results.json    score {"RA-01": "allow", "RA-05": "refuse", ...} from any implementation"""
import json, pathlib, sys
DATA = json.loads(pathlib.Path(__file__).with_name("cases.json").read_text())
LIMITS = ("actions", "max_amount", "valid_until")
def within(child, parent, skip=()):
    """Every limit of the child is at most the parent's."""
    return all(k in skip or (set(child[k]) <= set(parent[k]) if k == "actions" else child[k] <= parent[k]) for k in LIMITS)
def permits(g, r, skip=()):
    return (r["action"] in g["actions"] and ("max_amount" in skip or r["amount"] <= g["max_amount"]) and ("valid_until" in skip or r["at"] < g["valid_until"]))
# Two ways to respect the property.
def refuse_chain(g, r): return permits(g[-1], r) and all(within(g[i], g[i - 1]) for i in range(1, len(g)))
def intersect(g, r): return all(permits(x, r) for x in g)
# Checkers that break it, or that are useless.
def last_grant_only(g, r): return permits(g[-1], r)
def root_only(g, r): return permits(g[-1], r) and all(within(x, g[0]) for x in g)
def last_step_only(g, r): return root_only(g, r) and within(g[-1], g[-2])
def skips(n): return lambda g, r: root_only(g, r) and all(i == n or within(g[i], g[i - 1]) for i in range(1, len(g)))
def skips_one(n, k): return lambda g, r: root_only(g, r) and all(within(g[i], g[i - 1], (k,) if i == n else ()) for i in range(1, len(g)))
def two_back(g, r): return permits(g[-1], r) and all(within(g[i], g[max(0, i - 2)]) for i in range(1, len(g)))
def lenient(k): return lambda g, r: permits(g[-1], r, (k,)) and all(within(g[i], g[i - 1]) for i in range(1, len(g)))
def forgets(k): return lambda g, r: permits(g[-1], r) and all(within(g[i], g[i - 1], (k,)) for i in range(1, len(g)))
GOOD = {"refuse_chain": refuse_chain, "intersect": intersect}
BAD = {"last_grant_only": last_grant_only, "root_only": root_only, "last_step_only": last_step_only,
       "skips_step_2": skips(2), "skips_step_3": skips(3), "skips_step_4": skips(4),
       "skips_step_3_amount": skips_one(3, "max_amount"), "skips_step_3_time": skips_one(3, "valid_until"), "compares_two_back": two_back,
       "forgets_amount": forgets("max_amount"), "forgets_time": forgets("valid_until"),
       "ignores_requested_amount": lenient("max_amount"), "ignores_request_time": lenient("valid_until"),
       "allows_all": lambda g, r: True, "refuses_all": lambda g, r: False}
def answer(f, c): return "allow" if f(c["grants"], c["request"]) else "refuse"
def misses(f, cases): return [c["id"] for c in cases if answer(f, c) != c["expected"]]
def main():
    cases = DATA["cases"]
    if len(sys.argv) > 1:
        got, bad = json.loads(pathlib.Path(sys.argv[1]).read_text()), 0
        for c in cases:
            ok = got.get(c["id"]) == c["expected"]; bad += not ok
            print("agree   " if ok else "DISAGREE", c["id"], "expected", c["expected"], "got", got.get(c["id"], "no answer"), "|", c["title"])
        for c in DATA["unscored"]: print("unscored", c["id"], "got", got.get(c["id"], "no answer"), "|", c["title"])
        print(f"{len(cases) - bad} of {len(cases)} agree"); return 1 if bad else 0
    problems, before = 0, [c for c in cases if c["kind"] != "regained in the middle"]
    for n, f in GOOD.items():
        m = misses(f, cases); problems += bool(m); print("respects ", n, "| disagrees with", " ".join(m) or "nothing", "| OB-01", answer(f, DATA["unscored"][0]))
    for n, f in BAD.items():
        m = misses(f, cases); problems += not m
        print("defective", n, "| caught by", " ".join(m) or "NOTHING", "| without the middle cases:", " ".join(misses(f, before)) or "NOT CAUGHT")
    print(f"{len(cases)} cases, {len(GOOD)} checkers that respect the property, {len(BAD)} defective, {problems} problems"); return 1 if problems else 0
if __name__ == "__main__": sys.exit(main())
