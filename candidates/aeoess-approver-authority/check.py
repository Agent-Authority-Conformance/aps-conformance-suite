"""Example receiver for the approver cases, with deliberate faults. Python standard library only."""
import datetime, itertools, json, math, pathlib, re, sys
from fractions import Fraction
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
    "amount_from_action": "compares the limit with the amount of the action, not the approved amount",
    "missing_amount_passes": "accepts an approval without an amount under a right that has a limit",
    "null_limit_is_unlimited": "treats a limit that the record doesn't state as no limit",
    "unlimited_is_unknown": "treats a right without a limit as one whose limit isn't stated",
    "ignores_start": "ignores when the right begins",
    "ignores_end": "ignores when the right ends",
    "start_excluded": "refuses an approval given at the moment the right begins",
    "end_included": "accepts an approval given at the moment the right ends",
    "times_as_text": "compares times as text",
    "no_offset_is_utc": "reads a time without an offset as UTC",
    "same_moment_counts": "counts an approval given at the same moment as the action",
    "late_approval_counts": "counts an approval given after the action or the check",
    "right_needed_only_when_approving": "never checks whether the approver lost the right before the action",
    "moving_is_harmless": "keeps the approval when the right ended because the person moved",
    "policy_ignored": "ignores a policy that lets approvals outlive the right",
    "stranger_replaces": "lets an approval that doesn't count replace one that does",
    "unidentified_ignored": "ignores a later, different approval when it can't tell who gave it",
    "only_unnamed_blocks": "holds for a later, different approval only when its account or time is missing",
    "same_time_unknown_ignored": "ignores a different approval with the same time when it can't tell whether it counts",
    "unknown_has_no_end": "holds for a different approval it can't establish, even one given at or after the action or the check",
    "unknown_at_the_end_counts": "holds for a different approval it can't establish that was given at the moment of the action or the check",
    "unknown_until_the_check": "holds for a different approval it can't establish that was given after the action but before the check",
    "unknown_has_no_start": "holds for a different approval it can't establish, even one given before the latest approval that counts",
    "unknown_time_ignored": "ignores a different approval it can't establish when its time is missing",
    "unidentified_always_blocks": "holds for a later approval from someone unknown even when it matches",
    "list_order_decides": "lets the last record in the list win when two approvals carry the same time",
    "one_of_the_tied_is_enough": "accepts the action when any of the latest approvals with the same time matches",
    "tied_always_holds": "holds whenever two approvals carry the same time, even when both match",
    "incomplete_passes": "accepts an approval and an order that both lack a required field",
    "first_approval_only": "looks only at the first approval",
    "ignores_performed": "reports hold after the action has happened",
    "always_holds": "holds everything",
}
TIME = re.compile(r"(\d{4}-\d\d-\d\d)[Tt](\d\d:\d\d:\d\d)(\.\d+)?([Zz]|[+-]\d\d:\d\d)?")
def instant(text, fault=None):
    """Seconds since 1970 as an exact number, or None when the text doesn't name one moment."""
    if fault == "times_as_text": return text
    m = TIME.fullmatch(text) if isinstance(text, str) else None
    if not m or (m[4] is None and fault != "no_offset_is_utc"): return None
    zone = m[4] if m[4] and m[4] not in "Zz" else "+00:00"
    try: whole = datetime.datetime.fromisoformat(f"{m[1]}T{m[2]}{zone}")
    except ValueError: return None
    return int(whole.timestamp()) + Fraction("0" + (m[3] or ".0"))
def number(v): return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and v >= 0
def covers(r, x, a, when, fault=None):
    """Does one recorded right cover this approval at this moment? True, False, or None when the record doesn't say."""
    on = lambda name: fault == name
    answers = [x["kind"] in r["kinds"] or on("ignores_kind")]
    limit, amount = r.get("max_amount"), (x["action"] if on("amount_from_action") else a["content"]).get("amount")
    if limit == "none": answers.append(None if on("unlimited_is_unknown") else True)
    elif on("ignores_limit"): answers.append(True)
    elif not number(limit): answers.append(True if on("null_limit_is_unlimited") else None)
    elif not number(amount): answers.append(True if on("missing_amount_passes") else None)
    else: answers.append(amount < limit or (amount == limit and not on("limit_excludes_equal")))
    for field, off in (("from", "ignores_start"), ("until", "ignores_end")):
        edge = r.get(field)
        if edge == "none" or on(off): continue
        edge = instant(edge, fault)
        if edge is None or when is None: answers.append(None)
        elif field == "from": answers.append(when > edge or (when == edge and not on("start_excluded")))
        else: answers.append(when < edge or (when == edge and on("end_included")))
    return False if False in answers else None if None in answers else True
def entitled(a, x, when, fault=None):
    """May this person approve this action at this moment, as far as the records say?"""
    on = lambda name: fault == name
    if on("ignores_approver"): return "entitled"
    if a["account"] is None or when is None: return "entitled" if on("unknown_counts") else "not_established"
    key = "name" if on("name_is_enough") else "account"
    mine = [r for r in x["rights"] if r[key] == a[key]]
    complete = (x["rights_complete"] or on("missing_means_not_entitled")) and not on("missing_means_unknown")
    found = [covers(r, x, a, when, fault) for r in mine]
    if True in found: return "entitled"
    # No recorded right covers it. That is an answer only if the list holds every right and every right can be read.
    if None not in found and (complete or (mine and on("one_right_means_all"))): return "not_entitled"
    return "entitled" if on("unknown_counts") else "not_established"
def receive(x, fault=None):
    on = lambda name: fault == name
    moment, at = instant(x["performed_at"] or x["checked_at"], fault), {a["id"]: instant(a["given_at"], fault) for a in x["approvals"]}
    status = {a["id"]: entitled(a, x, at[a["id"]], fault) for a in x["approvals"]}
    def in_time(a):
        t = at[a["id"]]
        return t is not None and moment is not None and (t < moment or (t == moment and on("same_moment_counts")) or on("late_approval_counts"))
    good = [a for a in x["approvals"] if status[a["id"]] == "entitled" or on("stranger_replaces")]
    usable = sorted((a for a in good if in_time(a)), key=lambda a: at[a["id"]])
    if on("first_approval_only"): usable = [a for a in usable if a is x["approvals"][0]]
    # The latest approvals. Several can carry the same time, and then nothing shows which came last.
    last = [a for a in usable if at[a["id"]] == at[usable[-1]["id"]]]
    if on("list_order_decides"): last = usable[-1:]
    latest = min(last, key=lambda a: a["id"]) if last else None
    match = [a["content"] == x["action"] for a in last]
    def incomplete(content): return any(content.get(f) is None for f in x["required"]) and not on("incomplete_passes")
    def unsettled(a):
        """An approval of something else, not earlier than the latest one that counts and before the action or check, when the record doesn't establish whether it counts."""
        t = at[a["id"]]
        end = instant(x["checked_at"], fault) if on("unknown_until_the_check") else moment
        if on("only_unnamed_blocks") and a["account"] is not None and t is not None: return False
        if on("same_time_unknown_ignored") and t == at[latest["id"]]: return False
        return status[a["id"]] == "not_established" and (any(a["content"] != b["content"] for b in last) or on("unidentified_always_blocks")) and (not on("unknown_time_ignored") if t is None else (at[latest["id"]] <= t or on("unknown_has_no_start")) and (t < end or (t == end and on("unknown_at_the_end_counts")) or on("unknown_has_no_end")))
    def lost(a):
        """The approver no longer has the right when the action happens."""
        if x["approvals_outlive_right"] is True and not on("policy_ignored"): return False
        ended = [r for r in x["rights"] if r["account"] == a["account"] and r.get("end_reason") == "moved"]
        if on("right_needed_only_when_approving") or (on("moving_is_harmless") and ended): return False
        return entitled(a, x, moment, fault) != "entitled"
    if latest is None: reason = "not_given_in_time" if good else "no_entitled_approval"
    elif any(status[a["id"]] != "entitled" for a in last): reason = "no_entitled_approval"
    elif not on("unidentified_ignored") and any(unsettled(a) for a in x["approvals"]): reason = "unidentified_later_approval"
    elif incomplete(x["action"]) or any(incomplete(a["content"]) for a in last): reason = "incomplete"
    elif not any(match): reason = "content_differs"
    elif (not all(match) and not on("one_of_the_tied_is_enough")) or (len(last) > 1 and on("tied_always_holds")): reason = "order_not_established"
    elif any(lost(a) for a in last): reason = "right_ended"
    else: reason = "held" if on("always_holds") else None
    decision = "approval_applies" if reason is None else "performed_without_approval" if x["performed_at"] and not on("ignores_performed") else "hold"
    return {"decision": decision, "reason": reason, "covered_by": latest["id"] if reason is None else None, "approvers": status}
def reordered(x):
    """The same records in every other list order."""
    for approvals in itertools.permutations(x["approvals"]):
        for rights in itertools.permutations(x["rights"]): yield {**x, "approvals": list(approvals), "rights": list(rights)}
def main():
    cases = json.loads(pathlib.Path(__file__).with_name("vectors.json").read_text())["cases"]
    bad = 0
    for c in cases:
        got = receive(c["input"]); ok = got == c["expected"]; bad += not ok
        print("ok  " if ok else "FAIL", c["id"], c["title"], "" if ok else got)
    moved = [c["id"] for c in cases if any(receive(y) != c["expected"] for y in reordered(c["input"]))]; bad += len(moved)
    print("list order changes the result in", " ".join(moved) or "none")
    for f in FAULTS:
        hit = [c["id"] for c in cases if receive(c["input"], f) != c["expected"]]; bad += not hit
        wrong = [c["id"] for c in cases if receive(c["input"], f)["decision"] != c["expected"]["decision"]]
        print("fault", f, "noticed by" if hit else "NOT NOTICED", " ".join(hit), "| wrong decision in", " ".join(wrong) or "none")
    print(f"{len(cases)} cases, {len(FAULTS)} faults, {bad} problems")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
