"""Example receiver for the approver cases, with deliberate faults. Python standard library only."""
import json, pathlib, sys
FAULTS = {
    "ignores_approver": "accepts any approval whose content matches",
    "name_is_enough": "compares the approver's name, not the account",
    "unknown_counts": "accepts an approval when it can't tell who gave it",
    "missing_means_not_entitled": "treats an incomplete list of rights as complete",
    "missing_means_unknown": "treats a complete list of rights as incomplete",
    "one_right_means_all": "treats the rights recorded for an account as all it has, even when the list may be incomplete",
    "ignores_kind": "ignores which kinds of action the person may approve",
    "ignores_limit": "ignores the amount limit",
    "limit_excludes_equal": "refuses an amount equal to the limit",
    "ignores_start": "ignores when the right begins",
    "ignores_end": "ignores when the right ends",
    "checks_right_when_acting": "checks the right only when the action is checked",
    "stranger_replaces": "lets an approval that doesn't count replace one that does",
    "first_approval_only": "looks only at the first approval",
    "ignores_performed": "reports hold after the action has happened",
    "always_holds": "holds everything",
}
def entitled(a, x, fault=None):
    """May this person approve this action, as the records stood when the approval was given?"""
    on = lambda name: fault == name
    if on("ignores_approver"): return "entitled"
    if a["account"] is None: return "entitled" if on("unknown_counts") else "not_established"
    key = "name" if on("name_is_enough") else "account"
    mine = [r for r in x["rights"] if r[key] == a[key]]
    complete = (x["rights_complete"] or on("missing_means_not_entitled")) and not on("missing_means_unknown")
    when, amount = x["checked_at"] if on("checks_right_when_acting") else a["given_at"], a["content"]["amount"]
    for r in mine:
        if x["kind"] not in r["kinds"] and not on("ignores_kind"): continue
        if amount > r["max_amount"] and not on("ignores_limit"): continue
        if amount == r["max_amount"] and on("limit_excludes_equal"): continue
        if r["from"] and when < r["from"] and not on("ignores_start"): continue
        if r["until"] and when >= r["until"] and not on("ignores_end"): continue
        return "entitled"
    # No recorded right covers it. That is an answer only if the list holds every right.
    if complete or (mine and on("one_right_means_all")): return "not_entitled"
    return "entitled" if on("unknown_counts") else "not_established"
def receive(x, fault=None):
    on = lambda name: fault == name
    status = {a["id"]: entitled(a, x, fault) for a in x["approvals"]}
    moment = x["performed_at"] or x["checked_at"]
    usable = sorted((a for a in x["approvals"] if a["given_at"] < moment), key=lambda a: a["given_at"])
    if on("first_approval_only"): usable = usable[:1]
    # Only an approval from someone entitled to give it can replace an earlier one.
    if not on("stranger_replaces"): usable = [a for a in usable if status[a["id"]] == "entitled"]
    latest = usable[-1] if usable else None
    ok = latest is not None and status[latest["id"]] == "entitled" and latest["content"] == x["action"] and not on("always_holds")
    decision = "approval_applies" if ok else "performed_without_approval" if x["performed_at"] and not on("ignores_performed") else "hold"
    return {"decision": decision, "covered_by": latest["id"] if ok else None, "approvers": status}
def main():
    data = json.loads(pathlib.Path(__file__).with_name("vectors.json").read_text())
    cases, bad = data["cases"], 0
    for c in cases:
        got = receive(c["input"]); ok = got == c["expected"]; bad += not ok
        print("ok  " if ok else "FAIL", c["id"], c["title"], "" if ok else got)
    for q in data["open_questions"]: print("open", q["id"], q["title"], "| this receiver:", receive(q["input"])["decision"])
    for f in FAULTS:
        hit = [c["id"] for c in cases if receive(c["input"], f) != c["expected"]]; bad += not hit
        wrong = [c["id"] for c in cases if receive(c["input"], f)["decision"] != c["expected"]["decision"]]
        print("fault", f, "noticed by" if hit else "NOT NOTICED", " ".join(hit), "| wrong decision in", " ".join(wrong) or "none")
    print(f"{len(cases)} cases, {len(FAULTS)} faults, {bad} problems")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
