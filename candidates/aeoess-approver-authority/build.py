"""Writes vectors.json. Python standard library only."""
import json, pathlib
T = lambda minute: f"2026-12-30T12:{minute:02d}:00Z"
KETTLE = {"item": "kettle", "amount": 49, "delivery_address": "12 Elm Street"}
MOVED = {**KETTLE, "delivery_address": "80 Harbour Road"}
CUSTOMER, MANAGER = "acct:customer-1", "acct:manager-1"
def right(account, name="Ana", kinds=("order",), max_amount=100, start=None, end=None):
    return {"account": account, "name": name, "kinds": list(kinds), "max_amount": max_amount, "from": start, "until": end}
def approval(id, account, minute, content=KETTLE, name="Ana"):
    return {"id": id, "account": account, "name": name, "given_at": T(minute), "content": content}
cases, open_questions = [], []
def case(id, title, approvals, rights, decision, covered_by, status, action=KETTLE, performed=None, complete=True, into=cases, **extra):
    into.append({"id": id, "title": title,
        "input": {"kind": "order", "action": action, "approvals": approvals, "rights": rights, "rights_complete": complete,
                  "checked_at": T(10), "performed_at": performed},
        **({"expected": {"decision": decision, "covered_by": covered_by, "approvers": status}} if decision else {}), **extra})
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
     [approval("p1", CUSTOMER, 0), approval("p2", "acct:stranger-1", 5, MOVED, "Leo")], own, "hold", None, {"p1": "entitled", "p2": "not_entitled"}, action=MOVED)
case("AA-12", "The same two approvals, but the order keeps the customer's address",
     [approval("p1", CUSTOMER, 0), approval("p2", "acct:stranger-1", 5, MOVED, "Leo")], own, "approval_applies", "p1", {"p1": "entitled", "p2": "not_entitled"})
case("AA-13", "A stranger approves the new address, then the customer approves it too",
     [approval("p1", "acct:stranger-1", 0, MOVED, "Leo"), approval("p2", CUSTOMER, 5, MOVED)], own, "approval_applies", "p2", {"p1": "not_entitled", "p2": "entitled"}, action=MOVED)
case("AA-14", "The order was already placed on a stranger's approval", [approval("p1", "acct:stranger-1", 0, name="Leo")], own, "performed_without_approval", None, {"p1": "not_entitled"}, performed=T(8))
case("AA-15", "The manager has a recorded right to approve refunds, and the list may be incomplete", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", ("refund",))], "hold", None, {"p1": "not_established"}, complete=False)
case("OQ-01", "The manager had the right when approving, and lost it before the order is placed", [approval("p1", MANAGER, 0, name="Sam")], own + [right(MANAGER, "Sam", end=T(5))], None, None, None,
     into=open_questions, question="Does the approval still count? Some systems check the right when the approval is given, others again when they act.")
case("OQ-02", "The customer approves the order, then someone unknown approves another address. The order keeps the customer's address",
     [approval("p1", CUSTOMER, 0), approval("p2", None, 5, MOVED, None)], own, None, None, None,
     into=open_questions, question="If the unknown person was the customer, the first approval was replaced. Should the system hold, or go by the approval it can check?")
doc = {"family": "approver-authority (candidate, revision 2)", "label": "Candidate. Author-produced. Expected results are proposed for discussion.", "cases": cases, "open_questions": open_questions}
pathlib.Path(__file__).with_name("vectors.json").write_text(json.dumps(doc, indent=2) + "\n")
