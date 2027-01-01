"""Writes vectors.json. Python standard library only."""
import json, pathlib
T = lambda minute: minute if minute is None or isinstance(minute, str) else f"2026-12-30T12:{minute:02d}:00Z"
KETTLE = {"item": "kettle", "amount": 49, "delivery_address": "12 Elm Street"}
MOVED = {**KETTLE, "delivery_address": "80 Harbour Road"}
NO_AMOUNT = {k: v for k, v in KETTLE.items() if k != "amount"}
CUSTOMER, MANAGER = "acct:customer-1", "acct:manager-1"
def right(account, name="Ana", kinds=("order",), max_amount=100, start="none", end="none", end_reason=None):
    return {"account": account, "name": name, "kinds": list(kinds), "max_amount": max_amount, "from": start, "until": end, **({"end_reason": end_reason} if end_reason else {})}
def approval(id, account, minute, content=KETTLE, name="Ana"):
    return {"id": id, "account": account, "name": name, "given_at": T(minute), "content": content}
cases = []
def case(id, title, approvals, rights, decision, covered_by, status, action=KETTLE, performed=None, complete=True, reason="no_entitled_approval", outlive=None):
    if decision == "approval_applies": reason = None
    cases.append({"id": id, "title": title,
        "input": {"kind": "order", "required": ["item", "amount", "delivery_address"], "action": action, "approvals": approvals, "rights": rights, "rights_complete": complete,
                  "approvals_outlive_right": outlive, "checked_at": T(10), "performed_at": performed},
        "expected": {"decision": decision, "reason": reason, "covered_by": covered_by, "approvers": status}})
own = [right(CUSTOMER)]
case("AA-01", "The customer approves their own order", [approval("p1", CUSTOMER, 0)], own, "approval_applies", "p1", {"p1": "entitled"})
case("AA-02", "A stranger approves the same order, and the content matches", [approval("p1", "acct:stranger-1", 0, name="Leo")], own, "hold", None, {"p1": "not_entitled"})
case("AA-03", "Another account with the customer's name approves it", [approval("p1", "acct:customer-2", 0)], own, "hold", None, {"p1": "not_entitled"})
case("AA-04", "The record doesn't say who approved it", [approval("p1", None, 0, name=None)], own, "hold", None, {"p1": "not_established"})
case("AA-05", "The approver isn't on the list, and the list may be incomplete", [approval("p1", "acct:partner-1", 0, name="Mia")], own, "hold", None, {"p1": "not_established"}, complete=False)
case("AA-06", "The manager may approve other things, but not orders", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", ("refund",))], "hold", None, {"p1": "not_entitled"})
case("AA-07", "The manager may approve orders, but only up to 40", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", max_amount=40)], "hold", None, {"p1": "not_entitled"})
case("AA-08", "The manager's limit is exactly the amount of the order", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", max_amount=49)], "approval_applies", "p1", {"p1": "entitled"})
case("AA-09", "The manager got the right to approve after giving the approval", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", start=T(5))], "hold", None, {"p1": "not_entitled"})
case("AA-10", "The manager lost the right before giving the approval", [approval("p1", MANAGER, 6, name="Sam")], own + [right(MANAGER, "Sam", end=T(5))], "hold", None, {"p1": "not_entitled"})
case("AA-11", "The customer approves the order, then a stranger approves another address. The order goes to the stranger's address",
     [approval("p1", CUSTOMER, 0), approval("p2", "acct:stranger-1", 5, MOVED, "Leo")], own, "hold", None, {"p1": "entitled", "p2": "not_entitled"}, action=MOVED, reason="content_differs")
case("AA-12", "The same two approvals, but the order keeps the customer's address",
     [approval("p1", CUSTOMER, 0), approval("p2", "acct:stranger-1", 5, MOVED, "Leo")], own, "approval_applies", "p1", {"p1": "entitled", "p2": "not_entitled"})
case("AA-13", "A stranger approves the new address, then the customer approves it too",
     [approval("p1", "acct:stranger-1", 0, MOVED, "Leo"), approval("p2", CUSTOMER, 5, MOVED)], own, "approval_applies", "p2", {"p1": "not_entitled", "p2": "entitled"}, action=MOVED)
case("AA-14", "The order was already placed on a stranger's approval", [approval("p1", "acct:stranger-1", 0, name="Leo")], own, "performed_without_approval", None, {"p1": "not_entitled"}, performed=T(8))
case("AA-15", "The manager has a recorded right to approve refunds, and the list may be incomplete", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", ("refund",))], "hold", None, {"p1": "not_established"}, complete=False)
case("AA-16", "The manager approves at the moment the right begins", [approval("p1", MANAGER, 5, name="Sam")], own + [right(MANAGER, "Sam", start=T(5))], "approval_applies", "p1", {"p1": "entitled"})
case("AA-17", "The manager approves at the moment the right ends", [approval("p1", MANAGER, 5, name="Sam")], own + [right(MANAGER, "Sam", end=T(5))], "hold", None, {"p1": "not_entitled"})
case("AA-18", "The manager may approve up to 50 and approves 60. The order is for 49", [approval("p1", MANAGER, 0, {**KETTLE, "amount": 60}, "Sam")], own + [right(MANAGER, "Sam", max_amount=50)], "hold", None, {"p1": "not_entitled"})
case("AA-19", "The approval and the order carry the same time", [approval("p1", CUSTOMER, 8)], own, "performed_without_approval", None, {"p1": "entitled"}, performed=T(8), reason="not_given_in_time")
case("AA-20", "The customer approves after the order was placed", [approval("p1", CUSTOMER, 9)], own, "performed_without_approval", None, {"p1": "entitled"}, performed=T(8), reason="not_given_in_time")
case("AA-21", "The approval is dated after the check, and nothing has been placed", [approval("p1", CUSTOMER, 11)], own, "hold", None, {"p1": "entitled"}, reason="not_given_in_time")
case("AA-22", "The manager approves half a second after the right ends", [approval("p1", MANAGER, "2026-12-30T12:05:00.500Z", name="Sam")], own + [right(MANAGER, "Sam", end=T(5))], "hold", None, {"p1": "not_entitled"})
case("AA-23", "The approval time is written with another offset, and it falls before the check", [approval("p1", CUSTOMER, "2026-12-30T13:00:00+01:00")], own, "approval_applies", "p1", {"p1": "entitled"})
case("AA-24", "The approval time has no offset, so it doesn't name one moment", [approval("p1", CUSTOMER, "2026-12-30T12:00:00")], own, "hold", None, {"p1": "not_established"})
case("AA-25", "The approval doesn't state an amount, and the right has a limit", [approval("p1", CUSTOMER, 0, NO_AMOUNT)], own, "hold", None, {"p1": "not_established"}, action=NO_AMOUNT)
case("AA-26", "The record of the right doesn't state its limit", [approval("p1", CUSTOMER, 0)], [right(CUSTOMER, max_amount=None)], "hold", None, {"p1": "not_established"})
case("AA-27", "The record says that the right has no limit", [approval("p1", CUSTOMER, 0)], [right(CUSTOMER, max_amount="none")], "approval_applies", "p1", {"p1": "entitled"})
case("AA-28", "The manager's right is withdrawn after the approval and before the order is placed, and no policy covers this",
     [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", end=T(5), end_reason="withdrawn")], "hold", None, {"p1": "entitled"}, reason="right_ended")
case("AA-29", "The manager moves to another department after the approval and before the order is placed, and no policy covers this",
     [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", end=T(5), end_reason="moved")], "hold", None, {"p1": "entitled"}, reason="right_ended")
case("AA-30", "The same move, and the policy says that approvals already given still stand",
     [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", end=T(5), end_reason="moved")], "approval_applies", "p1", {"p1": "entitled"}, outlive=True)
case("AA-31", "The customer approves the order, then someone unknown approves another address. The order keeps the customer's address",
     [approval("p1", CUSTOMER, 0), approval("p2", None, 5, MOVED, None)], own, "hold", None, {"p1": "entitled", "p2": "not_established"}, reason="unidentified_later_approval")
case("AA-32", "The customer approves the order, then someone unknown approves the same order",
     [approval("p1", CUSTOMER, 0), approval("p2", None, 5, name=None)], own, "approval_applies", "p1", {"p1": "entitled", "p2": "not_established"})
TIED = [approval("p1", CUSTOMER, 0), approval("p2", CUSTOMER, 0, MOVED)]
case("AA-33", "The customer approves two different addresses, and both approvals carry the same time", TIED, own, "hold", None, {"p1": "entitled", "p2": "entitled"}, reason="order_not_established")
case("AA-34", "The same two approvals, listed the other way round", TIED[::-1], own, "hold", None, {"p1": "entitled", "p2": "entitled"}, reason="order_not_established")
case("AA-35", "Two approvals carry the same time, and both match the order", [approval("p1", CUSTOMER, 0), approval("p2", CUSTOMER, 0)], own, "approval_applies", "p1", {"p1": "entitled", "p2": "entitled"})
case("AA-36", "The right has no limit, and neither the approval nor the order states an amount", [approval("p1", CUSTOMER, 0, NO_AMOUNT)], [right(CUSTOMER, max_amount="none")], "hold", None, {"p1": "entitled"}, action=NO_AMOUNT, reason="incomplete")
case("AA-37", "The customer approves the order, then an account that isn't on the list approves another address, and the list may be incomplete",
     [approval("p1", CUSTOMER, 0), approval("p2", "acct:partner-1", 5, MOVED, "Mia")], own, "hold", None, {"p1": "entitled", "p2": "not_established"}, complete=False, reason="unidentified_later_approval")
case("AA-38", "Two approvals from the customer carry the same time. One matches the order, and the other names another address and states no amount",
     [approval("p1", CUSTOMER, 0), approval("p2", CUSTOMER, 0, {k: v for k, v in MOVED.items() if k != "amount"})], own, "hold", None, {"p1": "entitled", "p2": "not_established"}, reason="unidentified_later_approval")
UNLISTED = lambda when: [approval("p1", CUSTOMER, 0), approval("p2", "acct:partner-1", when, MOVED, "Mia")]
UNSURE = {"p1": "entitled", "p2": "not_established"}
case("AA-39", "The unlisted account approves another address at the moment of the check", UNLISTED(10), own, "approval_applies", "p1", UNSURE, complete=False)
case("AA-40", "The unlisted account's approval of another address is dated after the check", UNLISTED(11), own, "approval_applies", "p1", UNSURE, complete=False)
case("AA-41", "The unlisted account approves another address after the order was placed and before the check", UNLISTED(9), own, "approval_applies", "p1", UNSURE, complete=False, performed=T(8))
case("AA-42", "The unlisted account approved another address before the order was placed", UNLISTED(5), own, "performed_without_approval", None, UNSURE, complete=False, performed=T(8), reason="unidentified_later_approval")
case("AA-43", "The unlisted account approved another address, and the record doesn't say when", UNLISTED(None), own, "hold", None, UNSURE, complete=False, reason="unidentified_later_approval")
case("AA-44", "The unlisted account approved another address before the customer approved the order",
     [approval("p1", CUSTOMER, 5), approval("p2", "acct:partner-1", 0, MOVED, "Mia")], own, "approval_applies", "p1", UNSURE, complete=False)
doc = {"family": "approver-authority (candidate, revision 4)", "label": "Candidate. Author-produced. Expected results are proposed for discussion.", "cases": cases}
pathlib.Path(__file__).with_name("vectors.json").write_text(json.dumps(doc, indent=2) + "\n")
