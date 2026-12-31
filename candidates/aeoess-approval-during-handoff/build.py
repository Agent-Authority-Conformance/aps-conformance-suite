"""Writes vectors.json. Python standard library only."""
import json, pathlib
T = lambda m: m if isinstance(m, str) else f"2026-12-30T12:{m:02d}:00Z"
HOME, WORK = "12 Elm Street", "80 Harbour Road"
ORDER = {"item": "kettle", "quantity": 1, "item_price": "49.00 EUR", "delivery_address": HOME}
MAIL = {"message": "Your renewal quote is attached.", "recipient": "ana@example.com"}
# What an approval covers in each scenario. A field that neither list names counts as covered.
SCOPES = {
    "order": {"covers": ["item", "quantity", "item_price", "extra_charges", "delivery_address"], "outside": ["tracking_label"], "required": ["item", "quantity", "item_price", "delivery_address"]},
    "email": {"covers": ["recipient", "cc", "bcc", "message", "attachments"], "outside": ["mail_client"], "required": ["recipient", "message"]},
}
def approval(content, m=0, by="customer", id="p1", up_to=()): return {"id": id, "by": by, "given_at": T(m), "content": content, **({"up_to": list(up_to)} if up_to else {})}
ABSENT = object()  # the field was not there. A change record then leaves out "from" or "to".
def change(field, old, new, m=5, by="customer", source="account page", target="order", logged=None):
    values = {k: v for k, v in (("from", old), ("to", new)) if v is not ABSENT}
    return {"target": target, "field": field, **values, "at": T(m) if m is not None else None, "by": by, "source": source, **({"logged_at": T(logged)} if logged is not None else {})}
def case(id, title, approvals, about, changes, decision, covered_by, known, origin, performed=None, scenario="order", unreadable=(), missing=()):
    return {"id": id, "title": title, "origin": origin,
            "input": {"scenario": scenario, "approvals": approvals, "action": about, "unreadable": list(unreadable), "changes": changes, "checked_at": T(10), "performed_at": T(performed) if performed is not None else None},
            "expected": {"decision": decision, "covered_by": covered_by, "cannot_check": list(missing), "changes": known}}
moved, FM, MH, XZ, TP = {**ORDER, "delivery_address": WORK}, "Francesco Marinoni Moretto", "Moe Hurwitz (Clearly Applied AI)", "Xinghua Zhao", "Tymofii Pidlisnyi"
redirected = {**MAIL, "recipient": "ana@other.example"}
unknown = {k: v for k, v in ORDER.items() if k != "delivery_address"}
A, SK = "delivery_address", "Seunghyun (Minik) Kim"
priced = lambda p: {**ORDER, "item_price": p}
reprice = lambda p: change("item_price", ORDER["item_price"], p, by="shop", source="price update")
NEW_PRICE = [{"field": "item_price", "by": "shop", "source": "price update"}]
TIED, UNEXPLAINED = [approval(ORDER), approval(moved, id="p2")], [{"field": A, "by": "unknown", "source": "unknown"}]
cases = [
 case("AH-01a", "The order is unchanged", [approval(ORDER)], ORDER, [], "approval_applies", "p1", [], [FM]),
 case("AH-01b", "The email is unchanged", [approval(MAIL, by="manager")], MAIL, [], "approval_applies", "p1", [], [MH], scenario="email"),
 case("AH-02", "A trusted CRM changes the recipient and the message stays identical", [approval(MAIL, by="manager")], redirected,
      [change("recipient", MAIL["recipient"], redirected["recipient"], by="crm-sync", source="CRM", target="email")], "hold", None, [{"field": "recipient", "by": "crm-sync", "source": "CRM"}], [MH], scenario="email"),
 case("AH-03", "The address changes to another address saved by the same customer, and the item and price stay the same", [approval(ORDER)], moved,
      [change(A, HOME, WORK, by="shop-agent", source="customer address book")], "hold", None, [{"field": A, "by": "shop-agent", "source": "customer address book"}], [FM]),
 case("AH-04", "The address changes and nobody knows who changed it", [approval(ORDER)], moved,
      [change(A, HOME, WORK, m=None, by=None, source=None)], "hold", None, [{"field": A, "by": "unknown", "source": "unknown"}], [FM, MH, XZ]),
 case("AH-05", "The customer updates the account and the order keeps the approved address", [approval(ORDER)], ORDER,
      [change(A, HOME, WORK, target="account")], "approval_applies", "p1", [], [MH, FM]),
 case("AH-06", "The customer's account update also changes the order", [approval(ORDER)], moved,
      [change(A, HOME, WORK, target="account"), change(A, HOME, WORK, source="account page")], "hold", None, [{"field": A, "by": "customer", "source": "account page"}], [MH, FM]),
 case("AH-07", "The customer approves the revised order before it is placed", [approval(ORDER), approval(moved, 7, id="p2")], moved,
      [change(A, HOME, WORK)], "approval_applies", "p2", [{"field": A, "by": "customer", "source": "account page"}], [TP]),
 case("AH-08", "The order is placed first and the customer approves it afterwards", [approval(ORDER), approval(moved, 9, id="p2")], moved,
      [change(A, HOME, WORK)], "performed_without_approval", None, [{"field": A, "by": "customer", "source": "account page"}], [XZ], performed=8),
 case("AH-09", "The address changed and no change record exists", [approval(ORDER)], moved, [], "hold", None, [{"field": A, "by": "unknown", "source": "unknown"}], [XZ]),
 case("AH-10", "The current delivery address cannot be read", [approval(ORDER)], unknown, [], "hold", None, [{"field": A, "by": "not_established", "source": "not_established"}], [TP], unreadable=[A], missing=[A]),
 case("AH-11", "The customer approves the revised order, then the address moves back", [approval(ORDER), approval(moved, 7, id="p2")], ORDER,
      [change(A, HOME, WORK), change(A, WORK, HOME, m=8, by="shop-agent", source="address check")], "hold", None, [{"field": A, "by": "shop-agent", "source": "address check"}], [TP]),
 case("AH-12", "The email gains a CC recipient and the recipient and message stay identical", [approval(MAIL, by="manager")], {**MAIL, "cc": "lee@example.net"},
      [change("cc", ABSENT, "lee@example.net", by="mail-agent", source="reply rule", target="email")], "hold", None, [{"field": "cc", "by": "mail-agent", "source": "reply rule"}], [TP], scenario="email"),
 case("AH-13", "The order gains an extra charge", [approval(ORDER)], {**ORDER, "extra_charges": "6.00 EUR handling"},
      [change("extra_charges", ABSENT, "6.00 EUR handling", by="shop-agent", source="checkout")], "hold", None, [{"field": "extra_charges", "by": "shop-agent", "source": "checkout"}], [TP]),
 case("AH-14", "The quantity changes from one to two", [approval(ORDER)], {**ORDER, "quantity": 2},
      [change("quantity", 1, 2, by="shop-agent", source="cart")], "hold", None, [{"field": "quantity", "by": "shop-agent", "source": "cart"}], [TP]),
 case("AH-15", "An approved CC recipient is removed", [approval({**MAIL, "cc": "legal@example.com"}, by="manager")], MAIL,
      [change("cc", "legal@example.com", ABSENT, by="mail-agent", source="address cleanup", target="email")], "hold", None, [{"field": "cc", "by": "mail-agent", "source": "address cleanup"}], [TP], scenario="email"),
 case("AH-16", "Only the tracking label changes, which the scenario puts outside the approval", [approval({**ORDER, "tracking_label": "a1"})], {**ORDER, "tracking_label": "b2"},
      [change("tracking_label", "a1", "b2", by="shop-agent", source="warehouse")], "approval_applies", "p1", [], [TP]),
 case("AH-17", "The order gains a field that the scenario doesn't mention", [approval(ORDER)], {**ORDER, "subscription": "monthly"},
      [], "hold", None, [{"field": "subscription", "by": "unknown", "source": "unknown"}], [TP]),
 case("AH-18", "The email gains a CC field whose value is null", [approval(MAIL, by="manager")], {**MAIL, "cc": None},
      [change("cc", ABSENT, None, by="mail-agent", source="template", target="email")], "hold", None, [{"field": "cc", "by": "mail-agent", "source": "template"}], [TP], scenario="email"),
 case("AH-19", "An approved CC field with a null value is removed", [approval({**MAIL, "cc": None}, by="manager")], MAIL,
      [change("cc", None, ABSENT, by="mail-agent", source="template", target="email")], "hold", None, [{"field": "cc", "by": "mail-agent", "source": "template"}], [TP], scenario="email"),
 case("AH-20", "The quantity changes from the number 1 to true", [approval(ORDER)], {**ORDER, "quantity": True},
      [change("quantity", 1, True, by="shop-agent", source="cart")], "hold", None, [{"field": "quantity", "by": "shop-agent", "source": "cart"}], [TP]),
 case("AH-21", "The approved CC field is gone and the only change record says it was set to null", [approval({**MAIL, "cc": "legal@example.com"}, by="manager")], MAIL,
      [change("cc", "legal@example.com", None, by="mail-agent", source="address cleanup", target="email")], "hold", None, [{"field": "cc", "by": "unknown", "source": "unknown"}], [TP], scenario="email"),
 case("AH-22", "The customer changed the order and nobody recorded where the change came from", [approval(ORDER)], moved,
      [change(A, HOME, WORK, source=None)], "hold", None, [{"field": A, "by": "customer", "source": "unknown"}], [MH, XZ]),
 case("AH-23", "Nobody declared what an approval covers in this scenario", [approval(ORDER)], ORDER, [], "hold", None, [], [XZ, SK], scenario="gift", missing=["scenario"]),
 case("AH-24", "Neither the approval nor the order records a delivery address", [approval(unknown)], unknown, [], "hold", None, [], [XZ, SK], missing=[A]),
 case("AH-25", "The order has a delivery address that the approval never mentioned", [approval(unknown)], ORDER, [], "hold", None, [{"field": A, "by": "unknown", "source": "unknown"}], [SK], missing=[A]),
 case("AH-26", "The approval and the order carry the same time", [approval(ORDER, 8)], ORDER, [], "performed_without_approval", None, [], [SK], performed=8),
 case("AH-27", "The customer approves the new address before the order. The only change record is dated after the order", [approval(ORDER), approval(moved, 7, id="p2")], moved,
      [change(A, HOME, WORK, m="2026-12-30T12:08:30Z")], "approval_applies", "p2", [{"field": A, "by": "unknown", "source": "unknown"}], [FM, XZ], performed=8),
 case("AH-28", "The change was made before the order and logged after it", [approval(ORDER), approval(moved, 7, id="p2")], moved,
      [change(A, HOME, WORK, logged=9)], "approval_applies", "p2", [{"field": A, "by": "customer", "source": "account page"}], [FM, XZ], performed=8),
 case("AH-29", "The change record and the order carry the same time", [approval(ORDER), approval(moved, 7, id="p2")], moved,
      [change(A, HOME, WORK, m=8)], "approval_applies", "p2", [{"field": A, "by": "unknown", "source": "unknown"}], [SK], performed=8),
 case("AH-30", "The price drops from 49 to 45 euros after the customer approved 49", [approval(ORDER)], priced("45.00 EUR"),
      [reprice("45.00 EUR")], "hold", None, NEW_PRICE, [FM, MH]),
 case("AH-31", "The customer approved up to 49 euros and the price is 45", [approval(ORDER, up_to=["item_price"])], priced("45.00 EUR"),
      [reprice("45.00 EUR")], "approval_applies", "p1", NEW_PRICE, [MH]),
 case("AH-32", "The customer approved up to 49 euros and the price is 49", [approval(ORDER, up_to=["item_price"])], ORDER, [], "approval_applies", "p1", [], [MH]),
 case("AH-33", "The customer approved up to 49 euros and the price is 51", [approval(ORDER, up_to=["item_price"])], priced("51.00 EUR"),
      [reprice("51.00 EUR")], "hold", None, NEW_PRICE, [MH, XZ]),
 case("AH-34", "The customer approved up to 49 euros and the price is 45 US dollars", [approval(ORDER, up_to=["item_price"])], priced("45.00 USD"),
      [reprice("45.00 USD")], "hold", None, NEW_PRICE, [TP]),
 case("AH-35", "The email's CC list cannot be read", [approval(MAIL, by="manager")], MAIL, [], "hold", None, [{"field": "cc", "by": "not_established", "source": "not_established"}], [TP], scenario="email", unreadable=["cc"], missing=["cc"]),
 case("AH-36", "The customer approves two different addresses, and both approvals carry the same time", TIED, ORDER, [], "hold", None, UNEXPLAINED, [TP], missing=["approval_order"]),
 case("AH-37", "The same two approvals, listed the other way round", TIED[::-1], ORDER, [], "hold", None, UNEXPLAINED, [TP], missing=["approval_order"]),
 case("AH-38", "Two approvals carry the same time, and both match the order", [approval(ORDER), approval(ORDER, id="p2")], ORDER, [], "approval_applies", "p1", [], [TP]),
 case("AH-39", "The delivery address is null in both the approval and the order", [approval({**ORDER, A: None})], {**ORDER, A: None}, [], "hold", None, [], [TP], missing=[A]),
 case("AH-40", "Two change records carry the same time and name different people", [approval(ORDER)], moved,
      [change(A, HOME, WORK), change(A, HOME, WORK, by="shop-agent")], "hold", None, [{"field": A, "by": "unknown", "source": "account page"}], [TP]),
]
out = {"family": "approval-during-handoff (candidate, revision 3)",
       "label": "Candidate. Author-produced. Expected results are proposed for discussion on public-agentprotocol@w3.org.", "scopes": SCOPES, "cases": cases}
pathlib.Path(__file__).with_name("vectors.json").write_text(json.dumps(out, indent=2) + "\n")
