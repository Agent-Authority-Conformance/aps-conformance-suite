"""Usage: ADAE_DIR=path/to/ADAE python run_adae.py path/to/cases.json
Run ADAE's chain verifier against aps-conformance-suite#317 cases.
Chain check: ada_ledger.delegation.verify_delegation_chain (library, unchanged).
Request amount check: harness compares the request amount with the last grant's
max_spend_minor (in ADAE this is enforced by the ledger reservation, not run here)."""
import json, sys
from datetime import datetime, UTC
import os
ADAE = os.environ.get("ADAE_DIR", "ADAE")
sys.path[:0] = [os.path.join(ADAE, "src"), ADAE]
from ada_ledger.delegation import sign_delegation, delegation_digest, verify_delegation_chain, DelegationChainError
from conformance.keys import fixed_signer

P = ["org:acme", "agent:a", "agent:b", "agent:c", "agent:d", "agent:e"]
S = {p: fixed_signer(p, p + "-key") for p in P}
ep = lambda s: int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp())
NBF = ep("2026-12-30T00:00:00Z")

def build(grants):
    out = []
    for i, g in enumerate(grants):
        pl = {"version": "adae-delegation/1", "id": f"node-{i}", "root_id": "root-1",
              "parent_digest": delegation_digest(out[-1]) if out else None, "hop": i,
              "issuer": P[i], "issuer_key_id": S[P[i]].kid, "delegatee": P[i + 1],
              "audience": ["payments-api"], "actions": list(g["actions"]), "resources": ["account:123"],
              "not_before": NBF, "expires_at": ep(g["valid_until"]), "max_hops": 10 - i,
              "max_calls": 10, "max_spend_minor": g["max_amount"], "currency": "USD",
              "delegatee_signing_key": S[P[i + 1]].public_jwk()}
        out.append(sign_delegation(pl, S[P[i]]._private))
    return out

def evaluate(c):
    ch, r = build(c["grants"]), c["request"]
    try:
        verify_delegation_chain(ch, trusted_root_keys={"org:acme-key": S["org:acme"].public_jwk()},
            expected_root_issuer="org:acme", expected_audience="payments-api",
            required_action=r["action"], required_resource="account:123",
            now=datetime.fromtimestamp(ep(r["at"]), UTC))
    except DelegationChainError as e:
        return "refuse", "chain: " + str(e)
    if r["amount"] > c["grants"][-1]["max_amount"]:
        return "refuse", "request: amount above last grant's max_spend_minor"
    return "allow", "chain valid; request within limits"

d = json.load(open(sys.argv[1]))
res, why = {}, {}
for c in d["cases"] + d["unscored"]:
    res[c["id"]], why[c["id"]] = evaluate(c)
for k in res: print(k, res[k], "|", why[k])
