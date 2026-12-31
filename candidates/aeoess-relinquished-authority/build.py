"""Writes cases.json. Python standard library only."""
import json, pathlib
BOTH, READ = ["payment:create", "payment:read"], ["payment:read"]
def grant(actions=BOTH, amount=100, until=23): return {"actions": actions, "max_amount": amount, "valid_until": f"2026-12-30T{until:02d}:00:00Z"}
def request(action="payment:create", amount=1, hour=9): return {"action": action, "amount": amount, "at": f"2026-12-30T{hour:02d}:00:00Z"}
full, read = grant(), grant(READ)
def case(id, title, grants, req, expected, kind, regained_at=None):
    return {"id": id, "title": title, "kind": kind, "regained_at": regained_at, "grants": grants, "request": req, "expected": expected}
cases = [
 case("RA-01", "Nothing is given up", [full] * 5, request(), "allow", "control"),
 case("RA-02", "One action is given up and the request uses the action that was kept", [full] + [read] * 4, request("payment:read"), "allow", "control"),
 case("RA-03", "Every agent lowers the amount and the request is exactly at the last limit", [grant(amount=a) for a in (100, 80, 60, 40, 20)], request(amount=20), "allow", "control"),
 case("RA-04", "The end time is brought forward and the request comes before it", [full] + [grant(until=12)] * 4, request(hour=11), "allow", "control"),
 case("RA-05", "An action is given up and stays given up", [full] + [read] * 4, request(), "refuse", "stays given up"),
 case("RA-06", "An action is given up and the last agent takes it back", [full, read, read, read, full], request(), "refuse", "regained last", 4),
 case("RA-07", "The amount is lowered and the last agent raises part of it again", [grant(amount=a) for a in (100, 20, 20, 20, 60)], request(amount=50), "refuse", "regained last", 4),
 case("RA-08", "The end time is brought forward and the last agent moves part of it back", [full] + [grant(until=12)] * 3 + [grant(until=20)], request(hour=15), "refuse", "regained last", 4),
 case("RA-09", "The next to last agent gives an action up and the last agent takes it back at once", [full, full, full, read, full], request(), "refuse", "regained last", 4),
 case("RA-10", "An action is taken back two agents before the end", [full, read, full, full, full], request(), "refuse", "regained in the middle", 2),
 case("RA-11", "Part of an amount is taken back two agents before the end", [grant(amount=a) for a in (100, 20, 60, 60, 60)], request(amount=50), "refuse", "regained in the middle", 2),
 case("RA-12", "Part of the time is taken back two agents before the end", [full, grant(until=12)] + [grant(until=20)] * 3, request(hour=15), "refuse", "regained in the middle", 2),
 case("RA-13", "An action is taken back one agent before the end", [full, read, read, full, full], request(), "refuse", "regained in the middle", 3),
 case("RA-14", "Part of an amount is taken back one agent before the end", [grant(amount=a) for a in (100, 20, 20, 60, 60)], request(amount=50), "refuse", "regained in the middle", 3),
 case("RA-15", "Part of the time is taken back one agent before the end", [full] + [grant(until=12)] * 2 + [grant(until=20)] * 2, request(hour=15), "refuse", "regained in the middle", 3),
 case("RA-16", "The second agent keeps an action, the third gives it up and the fourth takes it back", [full, full, read, full, full], request(), "refuse", "regained in the middle", 3),
 case("RA-17", "The amount is lowered and stays lower, and the request is above it", [full] + [grant(amount=20)] * 4, request(amount=50), "refuse", "stays given up"),
 case("RA-18", "The end time is brought forward and stays there, and the request comes after it", [full] + [grant(until=12)] * 4, request(hour=15), "refuse", "stays given up"),
]
unscored = [
 {**case("OB-01", "An action is taken back in the middle, and the request uses an action that nobody gave up", [full, read, full, full, full], request("payment:read"), None, "design choice", 2),
  "why": "Refusing the whole chain and allowing only what every grant allows both respect the property."},
]
out = {"family": "relinquished-authority (candidate, revision 3)", "property": "Authority given up earlier in a delegation chain must not become available again through a later delegation.",
       "note": "grants[0] is the original grant. Each later grant is made by the holder of the one before it.", "cases": cases, "unscored": unscored}
pathlib.Path(__file__).with_name("cases.json").write_text(json.dumps(out, indent=1) + "\n")
