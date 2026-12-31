# Usage: python run-py.py <fixture dir>
import json, sys, importlib.metadata as md
from agent_passport.receipt_core.composite import verify_receipt_with_decision_v1
fx = sys.argv[1]
chain = json.load(open(f"{fx}/chain.json")); vectors = json.load(open(f"{fx}/vectors.json"))
keys = chain["verification_keys"]
out = {"package": "agent-passport-system (PyPI)", "version": md.version("agent-passport-system"), "predecessor_supplied": "decision_permit", "cases": []}
for v in vectors["cases"]:
    r = verify_receipt_with_decision_v1(chain["cases"][v["case"]], chain["decision_evidence"][v["decision_evidence"]], lambda s, k, *rest: keys.get(k), boundary_identity=chain["identities"]["enforcement_boundary"], predecessor=chain["receipts"]["decision_permit"])
    out["cases"].append({"id": v["id"], "status": r.get("status"), "valid": r.get("valid"), "errors": r.get("errors"), **{k: r[k] for k in r if "predecessor" in k}})
print(json.dumps(out, indent=1))
