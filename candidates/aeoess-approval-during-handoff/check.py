"""Example receiver for the approval cases, with deliberate faults. Python standard library only."""
import json, pathlib, sys
FAULTS = {
    "valid_address_is_enough": "accepts any address the change record calls saved or trusted",
    "customer_change_is_approval": "treats a change by the customer as approval",
    "account_change_blocks": "holds the order when only the account changed",
    "late_approval_counts": "accepts approval given after the action",
    "unknown_actor_applies": "holds only when it knows who made the change",
    "hides_unknown_actor": "leaves the unknown actor out of the record",
    "hides_unknown_source": "leaves an unknown source out of the record",
    "item_and_price_are_enough": "checks only the item, the quantity and the price of an order",
    "ignores_new_approval": "looks only at the first approval",
    "any_approval_counts": "lets a replaced approval apply again",
    "unreadable_is_unchanged": "treats a value it cannot read as unchanged",
    "added_fields_ignored": "compares only the fields that the approval names",
    "removed_fields_ignored": "compares only the fields that the action still has",
    "added_null_ignored": "treats a new field with a null value as absent",
    "removed_null_ignored": "treats a removed field with a null value as unchanged",
    "true_is_one": "treats true and 1 as equal",
    "record_null_is_absent": "lets a record of a null value explain a missing field",
    "undeclared_is_ignored": "ignores a field that the scenario doesn't mention",
    "outside_fields_count": "holds when a field outside the approval changes",
    "always_holds": "holds everything",
}
def equal(a, b, loose_bool=False):
    """JSON equality. true is not 1. Numbers compare by value, so 1 and 1.0 are equal."""
    if isinstance(a, bool) != isinstance(b, bool): return loose_bool and a == b
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(equal(a[k], b[k], loose_bool) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(equal(p, q, loose_bool) for p, q in zip(a, b))
    return a == b
def receive(x, scopes, fault=None):
    on = lambda name: fault == name
    def matches(old, f, new, g):
        """The same field in two objects: both absent, or both present with equal values."""
        if (f in old) != (g in new):
            added = g in new
            return (on("added_null_ignored") and added and new[g] is None) or (on("removed_null_ignored") and not added and old[f] is None)
        return f not in old or equal(old[f], new[g], on("true_is_one"))
    def explains(c, f):
        """A change record explains the current value only if it ends at that value, or at absence."""
        return matches(c, "to", act, f) or (on("record_null_is_absent") and c.get("to") is None and act.get(f) is None)
    act, moment = x["action"], x["performed_at"] or x["checked_at"]
    # Only approvals given before the action count, and the latest one replaces the earlier ones.
    usable = [a for a in x["approvals"] if a["given_at"] < moment or on("late_approval_counts")]
    usable.sort(key=lambda a: a["given_at"])
    if on("ignores_new_approval"): usable = usable[:1]
    latest = usable[-1] if usable else None
    if on("any_approval_counts"): latest = next((a for a in usable if equal(a["content"], act)), latest)
    # What differs from the first approval or from the latest one, who changed it and where the change came from.
    moved = [c for c in x["changes"] if c["target"] != "account" or on("account_change_blocks")]
    # The fields to compare are the declared ones, plus any field that the scenario doesn't mention.
    scope, contents = scopes[x["scenario"]], [a["content"] for a in x["approvals"]] + [act]
    named = {k for c in contents for k in c} | set(x["unreadable"]) | {c["field"] for c in moved}
    fields = sorted(named if on("outside_fields_count") else named - set(scope["outside"]))
    if on("undeclared_is_ignored"): fields = [f for f in fields if f in scope["covers"]]
    if on("added_fields_ignored"): fields = [f for f in fields if any(f in a["content"] for a in x["approvals"])]
    if on("removed_fields_ignored"): fields = [f for f in fields if f in act or f in x["unreadable"]]
    seen = []
    for f in fields:
        if f in x["unreadable"]: seen.append({"field": f, "by": "not_established", "source": "not_established"}); continue
        if all(matches(a["content"], f, act, f) for a in usable) and not any(c["field"] == f for c in moved): continue
        last = max((c for c in moved if c["field"] == f and explains(c, f)), key=lambda c: c["at"] or "", default=None)
        seen.append({"field": f, "by": (last or {}).get("by") or "unknown", "source": (last or {}).get("source") or "unknown"})
    unread = [] if on("unreadable_is_unchanged") else x["unreadable"]
    same = latest is not None and all(f not in unread and (f in x["unreadable"] or matches(latest["content"], f, act, f)) for f in fields)
    by = {s["by"] for s in seen}
    if on("valid_address_is_enough") and any(c["source"] in ("CRM", "customer address book") for c in moved): same = True
    if on("customer_change_is_approval") and by == {"customer"}: same = True
    if on("unknown_actor_applies") and "unknown" in by: same = True
    if on("account_change_blocks") and any(c["target"] == "account" for c in moved): same = False
    if on("always_holds"): same = False
    if on("item_and_price_are_enough") and latest and x["scenario"] == "order" and all(matches(latest["content"], f, act, f) for f in ("item", "quantity", "item_price")): same = True
    if on("hides_unknown_source"): seen = [{k: v for k, v in s.items() if k != "source" or v != "unknown"} for s in seen]
    if on("hides_unknown_actor"): seen = [s for s in seen if s["by"] != "unknown"]
    decision = "approval_applies" if same else "performed_without_approval" if x["performed_at"] else "hold"
    return {"decision": decision, "covered_by": latest["id"] if same else None, "changes": seen}
def main():
    data = json.loads(pathlib.Path(__file__).with_name("vectors.json").read_text())
    cases, scopes = data["cases"], data["scopes"]
    bad = 0
    for c in cases:
        got = receive(c["input"], scopes); ok = got == c["expected"]; bad += not ok
        print("ok  " if ok else "FAIL", c["id"], c["title"], "" if ok else got)
    for f, what in FAULTS.items():
        hit = [c["id"] for c in cases if receive(c["input"], scopes, f) != c["expected"]]; bad += not hit
        print("fault", f, "noticed by" if hit else "NOT NOTICED", " ".join(hit))
    print(f"{len(cases)} cases, {len(FAULTS)} faults, {bad} problems")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
