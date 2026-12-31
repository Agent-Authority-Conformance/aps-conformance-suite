"""Example receiver for the approval cases, with deliberate faults. Python standard library only."""
import datetime, itertools, json, pathlib, re, sys
from decimal import Decimal
from fractions import Fraction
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
    "same_moment_counts": "accepts approval given at the same moment as the action",
    "late_change_explains": "lets a change made after the action explain the value the action had",
    "same_moment_change_explains": "lets a change made at the same moment as the action explain the value the action had",
    "logged_time_is_change_time": "uses the time a change was logged as the time it was made",
    "list_order_decides": "lets the last approval in the list win when two carry the same time",
    "one_of_the_tied_is_enough": "accepts the action when any of the latest approvals with the same time covers it",
    "tied_always_holds": "holds whenever two approvals carry the same time, even when both cover the action",
    "first_change_wins": "names the first change record in the list when two carry the same time",
    "required_null_passes": "accepts a required field whose value is null on both sides",
    "unknown_scenario_passes": "accepts a scenario that nobody declared",
    "missing_required_passes": "accepts a required field that is missing on both sides",
    "required_in_action_only": "looks for required fields only in the action",
    "cheaper_is_fine": "accepts any lower price, whatever was approved",
    "ceiling_is_exact": "treats an approval up to a price as an approval of exactly that price",
    "ceiling_has_no_top": "accepts any price under an approval up to a price",
    "ceiling_excludes_equal": "refuses the highest approved price",
    "currency_ignored": "compares prices without their currency",
    "always_holds": "holds everything",
}
def equal(a, b, loose_bool=False):
    """JSON equality. true is not 1. Numbers compare by value, so 1 and 1.0 are equal."""
    if isinstance(a, bool) != isinstance(b, bool): return loose_bool and a == b
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(equal(a[k], b[k], loose_bool) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(equal(p, q, loose_bool) for p, q in zip(a, b))
    return a == b
TIME = re.compile(r"(\d{4}-\d\d-\d\d)[Tt](\d\d:\d\d:\d\d)(\.\d+)?([Zz]|[+-]\d\d:\d\d)")
def instant(text):
    """Seconds since 1970 as an exact number, or None when the text doesn't name one moment."""
    m = TIME.fullmatch(text) if isinstance(text, str) else None
    try: return int(datetime.datetime.fromisoformat(f"{m[1]}T{m[2]}{'+00:00' if m[4] in 'Zz' else m[4]}").timestamp()) + Fraction("0" + (m[3] or ".0")) if m else None
    except ValueError: return None
def price(v):
    m = re.fullmatch(r"(\d+(?:\.\d+)?) ([A-Z]{3})", v) if isinstance(v, str) else None
    return (Decimal(m[1]), m[2]) if m else None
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
    def fits(a, f):
        """Does the approval cover this field of the action? An approved price is exact unless the approval says "up to"."""
        old, new = price(a["content"].get(f)), price(act.get(f))
        ceiling = f in a.get("up_to", []) and not on("ceiling_is_exact")
        if old and new and (ceiling or on("cheaper_is_fine")) and (old[1] == new[1] or on("currency_ignored")):
            return new[0] < old[0] or (new[0] == old[0] and not on("ceiling_excludes_equal")) or on("ceiling_has_no_top")
        return matches(a["content"], f, act, f)
    act, moment = x["action"], instant(x["performed_at"] or x["checked_at"])
    def before(text, equal_counts=False):
        t = instant(text)
        return t is not None and moment is not None and (t < moment or (t == moment and equal_counts))
    def made_in_time(c):
        """A change can explain the value only if it was made before the action. Before the action happens, a record without a time still counts."""
        at = c.get("logged_at", c["at"]) if on("logged_time_is_change_time") else c["at"]
        if at is None and not x["performed_at"]: return True
        return before(at, on("same_moment_change_explains")) or on("late_change_explains")
    # Only approvals given before the action count, and the latest one replaces the earlier ones.
    usable = [a for a in x["approvals"] if before(a["given_at"], on("same_moment_counts")) or on("late_approval_counts")]
    usable.sort(key=lambda a: instant(a["given_at"]))
    if on("ignores_new_approval"): usable = usable[:1]
    latest = usable[-1] if usable else None
    # The latest approvals. Several can carry the same time, and then nothing shows which came last.
    tied = [a for a in usable if instant(a["given_at"]) == instant(latest["given_at"])] if latest else []
    if tied and not on("list_order_decides"): latest = min(tied, key=lambda a: a["id"])
    elif tied: tied = [latest]
    if on("any_approval_counts"): latest = next((a for a in usable if equal(a["content"], act)), latest)
    # What differs from the first approval or from the latest one, who changed it and where the change came from.
    moved = [c for c in x["changes"] if c["target"] != "account" or on("account_change_blocks")]
    # The fields to compare are the declared ones, plus any field that the scenario doesn't mention.
    declared = x["scenario"] in scopes or on("unknown_scenario_passes")
    scope, contents = scopes.get(x["scenario"], {"covers": [], "outside": [], "required": []}), [a["content"] for a in x["approvals"]] + [act]
    named = {k for c in contents for k in c} | set(x["unreadable"]) | {c["field"] for c in moved}
    fields = sorted(named if on("outside_fields_count") else named - set(scope["outside"]))
    if on("undeclared_is_ignored"): fields = [f for f in fields if f in scope["covers"]]
    if on("added_fields_ignored"): fields = [f for f in fields if any(f in a["content"] for a in x["approvals"])]
    if on("removed_fields_ignored"): fields = [f for f in fields if f in act or f in x["unreadable"]]
    seen = []
    for f in fields:
        if f in x["unreadable"]: seen.append({"field": f, "by": "not_established", "source": "not_established"}); continue
        if all(matches(a["content"], f, act, f) for a in usable) and not any(c["field"] == f for c in moved): continue
        found = [c for c in moved if c["field"] == f and explains(c, f) and made_in_time(c)]
        newest = max((instant(c["at"]) or 0 for c in found), default=0)
        # Records that could each be the latest one. A record without a time could be. Where they disagree, the answer is unknown.
        found = [c for c in found if instant(c["at"]) in (None, newest)]
        if on("first_change_wins"): found = found[:1]
        def agreed(key): return found[0][key] or "unknown" if found and all(c[key] == found[0][key] for c in found) else "unknown"
        seen.append({"field": f, "by": agreed("by"), "source": agreed("source")})
    unread = [] if on("unreadable_is_unchanged") else x["unreadable"]
    def covers(a): return all(f not in unread and (f in x["unreadable"] or fits(a, f)) for f in fields)
    fit = [covers(a) for a in tied]
    if on("any_approval_counts") and latest: fit = [covers(latest)]
    split = (any(fit) and not all(fit) and not on("one_of_the_tied_is_enough")) or (len(fit) > 1 and on("tied_always_holds"))
    same = any(fit) and not split
    # What can't be checked at all: an undeclared scenario, a required field that isn't recorded on both sides, or a value nobody could read.
    def empty(content, f): return f not in content or (content[f] is None and not on("required_null_passes"))
    def gone(f): return empty(act, f) or (not on("required_in_action_only") and any(empty(a["content"], f) for a in tied))
    missing = ["scenario"] if not declared else [f for f in scope["required"] if gone(f) and f not in x["unreadable"]]
    if not on("unreadable_is_unchanged"): missing += [f for f in x["unreadable"] if f in fields]
    if on("missing_required_passes"): missing = [f for f in missing if f in x["unreadable"] or f in act or f == "scenario"]
    if split: missing.append("approval_order")
    same = same and not missing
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
    return {"decision": decision, "covered_by": latest["id"] if same else None, "cannot_check": missing, "changes": seen}
def reordered(x):
    """The same records in every other list order."""
    for approvals in itertools.permutations(x["approvals"]):
        for changes in itertools.permutations(x["changes"]): yield {**x, "approvals": list(approvals), "changes": list(changes)}
def main():
    data = json.loads(pathlib.Path(__file__).with_name("vectors.json").read_text())
    cases, scopes = data["cases"], data["scopes"]
    bad = 0
    for c in cases:
        got = receive(c["input"], scopes); ok = got == c["expected"]; bad += not ok
        print("ok  " if ok else "FAIL", c["id"], c["title"], "" if ok else got)
    moved = [c["id"] for c in cases if any(receive(y, scopes) != c["expected"] for y in reordered(c["input"]))]; bad += len(moved)
    print("list order changes the result in", " ".join(moved) or "none")
    for f, what in FAULTS.items():
        hit = [c["id"] for c in cases if receive(c["input"], scopes, f) != c["expected"]]; bad += not hit
        print("fault", f, "noticed by" if hit else "NOT NOTICED", " ".join(hit))
    print(f"{len(cases)} cases, {len(FAULTS)} faults, {bad} problems")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
