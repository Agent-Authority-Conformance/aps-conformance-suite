"""Controls for step 3a (vaid#177 Q1 and Q2), old and new verifier side by side.

Expected codes follow extension.md section 5 step 3a at vaid e79dee2: 3a runs per ancestor after
that ancestor's own signature and expiry, and only over the leaf's lineage walked by parent_vaid.

usage: python3 -I r2_checks.py <old vaid_cr.py> <new vaid_cr.py> <path to v4 vector 01>
Exit 0 when the new verifier gives every expected code.
"""
import copy, hashlib, importlib.util, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s)
    sys.modules[name] = m; s.loader.exec_module(m); return m

OLD, NEW = load('old_cr', sys.argv[1]), load('new_cr', sys.argv[2])
SK = Ed25519PrivateKey.from_private_bytes(bytes([0x42]) * 32)
d = NEW.parse_strict(open(sys.argv[3], encoding='utf-8').read())
trust = NEW.load_trust(d['trust_config']); now = NEW.parse_ts(d['verification_time'])
rev = NEW.set_revocation([]); act = d['requested_action']
leaf0, chain0 = d['inputs']['leaf'], d['inputs']['chain']

def sign(doc):
    u = dict(doc); u['kernel_signature'] = None
    doc['kernel_signature'] = list(SK.sign(hashlib.sha256(NEW.jcs(u).encode()).digest())); return doc
def unknown(x): x['scope_boundary'].append({'kind': 'amount_limit', 'value': 5})

root = chain0[0]
a = copy.deepcopy(root); unknown(a); sign(a)                       # authentic ancestor, unknown kind
b = copy.deepcopy(a); sig = list(b['kernel_signature']); sig[0] ^= 1; b['kernel_signature'] = sig   # same, signature broken
c = copy.deepcopy(root); c['vaid_id'] = '00000000-0000-0000-0000-0000000000ff'; unknown(c); sign(c)  # not in the leaf's lineage

cases = [
    ('control: vector 01 unchanged', [copy.deepcopy(root)], ('pass', None)),
    ('ancestor authentic, unknown kind (3a)', [a], ('fail', 'unknown_scope_kind')),
    ('ancestor inauthentic AND unknown kind (Q2, vaid 5426d98 3a)', [b], ('fail', 'inauthentic')),
    ('presented document outside the lineage, unknown kind (3a scope)', [copy.deepcopy(root), c], ('pass', None)),
]
bad = 0
for name, chain, want in cases:
    o = OLD.verify_v4(leaf0, copy.deepcopy(chain), act, trust, rev, now)
    n = NEW.verify_v4(leaf0, copy.deepcopy(chain), act, trust, rev, now)
    got = (n.result, n.code); ok = want is None or got == want
    bad += not ok
    print(f"{'OK ' if ok else 'BAD'} {name:62s} old=({o.result},{o.code},step {o.step}) new=({n.result},{n.code},step {n.step})" )
print('PASS' if not bad else 'FAIL'); sys.exit(1 if bad else 0)
