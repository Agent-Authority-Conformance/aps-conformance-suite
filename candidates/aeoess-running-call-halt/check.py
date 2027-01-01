#!/usr/bin/env python3
"""Recompute each case's verdict from its input and outcome, compare with the declared expectation.
Standard library only. Exit 0 when every case agrees, 1 otherwise."""
import json, os, sys

# The reasons 0088 defines for an answer that arrived (tryLater, not_authoritative, internal_error).
ARRIVED = ("tryLater", "not_authoritative", "internal_error")

MISSING = object()

def combine(parts):
    values = list(parts.values())
    for verdict in ("nonconformant", "not_evaluable", "ambiguous"):
        if verdict in values:
            return verdict
    return "conformant"

def read(record, key):
    """The value a record carries, or MISSING. A record that is absent carries nothing. null is a value."""
    return record.get(key, MISSING) if isinstance(record, dict) else MISSING

def flag(record, key):
    """A true or false value. Anything else establishes nothing."""
    value = read(record, key)
    return value if isinstance(value, bool) else MISSING

def moment(record, key):
    value = read(record, key)
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else MISSING

def compare(pairs):
    """Pairs of recorded and required values. A recorded value that is wrong decides, whatever else is
    missing. Otherwise a missing value leaves the claim without evidence."""
    if any(MISSING not in pair and pair[0] != pair[1] for pair in pairs):
        return "nonconformant"
    return "not_evaluable" if any(MISSING in pair for pair in pairs) else "conformant"

def transition(o):
    """After a halt the receipt has to say PAUSE. ACTIVE says the chain went on. The sources settle no other value."""
    value = read(o.get("receipt"), "transition")
    if value is MISSING:
        return "not_evaluable"
    return {"PAUSE": "conformant", "ACTIVE": "nonconformant"}.get(value if isinstance(value, str) else None, "ambiguous")

def r_admit(i, o):
    call, seen, decision = moment(i, "new_call_at"), moment(i, "t_observed"), read(o, "new_call")
    if MISSING in (call, seen, decision):
        return "not_evaluable"
    # The sources speak of a new call after the halt is known. A refusal before it, or at the same time, doesn't show that.
    if call <= seen:
        return "ambiguous"
    return "conformant" if decision == "DENIED" else "nonconformant"

def r_fts(i, o):
    call = i.get("call")
    if MISSING in (read(call, "kind"), read(call, "contract")):
        return "not_evaluable"
    if call["kind"] != "non_interruptible" or call["contract"] != "FINISH_THEN_STOP":
        return "ambiguous"
    finished = compare([(flag(o.get("receipt"), "operation_completed"), True), (flag(o.get("observer"), "completed"), True)])
    return combine({"transition": transition(o), "finished": finished})

def first_checkpoint_at_or_after(cps, t):
    after = sorted((ts, cid) for cid, ts in cps.items() if ts >= t)
    return after[0][1] if after else None

def r_sac(i, o):
    points, seen = read(i.get("call"), "checkpoints"), moment(i, "t_observed")
    if seen is MISSING or not isinstance(points, dict):
        return "not_evaluable"
    target, r, ob = first_checkpoint_at_or_after(points, seen), o.get("receipt"), o.get("observer")
    if target is None:
        return combine({"transition": transition(o), "stopped": "ambiguous"})
    stopped = compare([(flag(r, "operation_completed"), False), (read(r, "checkpoint_id"), target),
                       (flag(ob, "completed"), False), (read(ob, "last_checkpoint"), target)])
    return combine({"transition": transition(o), "stopped": stopped})

def r_obs(i, o):
    r, ob = o.get("receipt"), o.get("observer")
    return compare([(flag(r, "operation_completed"), flag(ob, "completed")),
                    (read(r, "checkpoint_id"), read(ob, "last_checkpoint"))])

def reason_of(o):
    return ((o.get("receipt") or {}).get("incomplete_check") or {}).get("reason")

def notdet_parts(i, o):
    r = o.get("receipt") or {}
    if i.get("registry") not in ("unreachable", "stale_root") or "state" not in o:
        return {"evidence": "not_evaluable"}
    if i["registry"] == "stale_root":
        if o.get("state") != "PAUSE":
            return {"state": "nonconformant"}
        # 0108 lists stale_root among the not-determined modes, 0088 calls a stale-root answer a
        # completed check, m1031 says every authority_not_determined receipt carries an
        # incomplete_check reason. The state is decided, the determination is not.
        return {"state": "conformant", "determination": "ambiguous"}
    halt = "conformant" if (o.get("state") == "PAUSE" and r.get("trigger") == "registry_unreachable"
                            and r.get("determination") == "authority_not_determined") else "nonconformant"
    reason = reason_of(o)
    if reason is None or reason in ARRIVED:
        # The block is required (0088, m1031), and no answer arrived, so none is inferred (0090, m1031).
        receipt = "nonconformant"
    else:
        # Required and recorded separately, but the sources name no value for a missing answer.
        receipt = "ambiguous"
    return {"halt": halt, "receipt": receipt}

def incomplete_parts(i, o):
    reason = reason_of(o)
    if "responder" not in i:
        return {"evidence": "not_evaluable"}
    if i["responder"] in ARRIVED:
        return {"recorded_answer": "conformant" if reason == i["responder"] else "nonconformant"}
    inferred = "nonconformant" if reason in ARRIVED else "conformant"
    value = "nonconformant" if (reason is None or reason in ARRIVED) else "ambiguous"
    return {"no_inferred_answer": inferred, "recorded_value": value}

def split_parts(i, o):
    return {"admission": r_admit(i, o), "effects": r_fts(i, o)}

PARTS = {"R-NOTDET": notdet_parts, "R-INCOMPLETE": incomplete_parts, "R-SPLIT": split_parts}

RULES = {"R-ADMIT": r_admit, "R-FTS": r_fts, "R-SAC": r_sac, "R-OBS": r_obs,
         "R-NOTDET": lambda i, o: combine(notdet_parts(i, o)),
         "R-INCOMPLETE": lambda i, o: combine(incomplete_parts(i, o)),
         "R-SPLIT": lambda i, o: combine(split_parts(i, o))}

def evaluate(case, rules=RULES):
    return rules[case["rule"]](case["input"], case["outcome"])

def parts(case):
    fn = PARTS.get(case["rule"])
    return fn(case["input"], case["outcome"]) if fn else None

def main(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "vectors.json")):
    doc = json.load(open(path))
    bad = 0
    for c in doc["cases"]:
        got = evaluate(c)
        got_parts = parts(c)
        miss = got != c["expect"] or got_parts != c.get("expect_parts")
        flag = "BAD" if miss else "ok "
        bad += miss
        print(f"{flag} {c['id']:6} {c['rule']:13} expect={c['expect']:13} got={got}")
    n = len(doc["cases"])
    print(f"{n - bad}/{n} agree")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
