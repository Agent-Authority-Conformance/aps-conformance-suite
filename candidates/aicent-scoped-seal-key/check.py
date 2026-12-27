#!/usr/bin/env python3
"""Recompute each case's verdict from draft-li-rttp-iqa-addressing-04 sections 6.5, 8.2.1 and 8.2.2.
Standard library only. Exit 0 when every case agrees, 1 otherwise.

The credential representation here is candidate-local and is an implementation
instance, not a normative octet layout: section 8.2.2 leaves the exact layout to
the reference specification. Canonical bytes are RFC 8785-style sorted-key compact
UTF-8 JSON, matching the published Azuli verification layer.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --- minimal RFC 8032 Ed25519 verification (stdlib only) ---
Q = 2 ** 255 - 19
L = 2 ** 252 + 27742317777372353535851937790883648493
D = (-121665 * pow(121666, Q - 2, Q)) % Q
I = pow(2, (Q - 1) // 4, Q)


def _xrecover(y, sign):
    if y >= Q:
        return None
    x2 = (y * y - 1) * pow(D * y * y + 1, Q - 2, Q) % Q
    if x2 == 0:
        return None
    x = pow(x2, (Q + 3) // 8, Q)
    if (x * x - x2) % Q != 0:
        x = x * I % Q
    if (x * x - x2) % Q != 0:
        return None
    if (x & 1) != sign:
        x = Q - x
    return x


def _add(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    a = z1 * z2 % Q
    b = a * a % Q
    c = x1 * x2 % Q
    d = y1 * y2 % Q
    e = D * c * d % Q
    f = (b - e) % Q
    g = (b + e) % Q
    x3 = a * f * ((x1 + y1) * (x2 + y2) - c - d) % Q
    y3 = a * g * (d + c) % Q
    z3 = f * g % Q
    return (x3, y3, z3)


def _mul(s, p):
    q = (0, 1, 1)
    while s > 0:
        if s & 1:
            q = _add(q, p)
        p = _add(p, p)
        s >>= 1
    return q


def _equal(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return (x1 * z2 - x2 * z1) % Q == 0 and (y1 * z2 - y2 * z1) % Q == 0


BY = 4 * pow(5, Q - 2, Q) % Q
B = (_xrecover(BY, 0), BY, 1)


def _decode(enc):
    y = int.from_bytes(enc, 'little') & ((1 << 255) - 1)
    sign = (enc[31] >> 7) & 1
    x = _xrecover(y, sign)
    return None if x is None else (x, y, 1)


def ed25519_verify(pub, msg, sig):
    if len(pub) != 32 or len(sig) != 64:
        return False
    a = _decode(pub)
    r = _decode(sig[:32])
    if a is None or r is None:
        return False
    s = int.from_bytes(sig[32:], 'little')
    if s >= L:
        return False
    h = hashlib.sha512(sig[:32] + pub + msg).digest()
    k = int.from_bytes(h, 'little') % L
    return _equal(_mul(s, B), _add(r, _mul(k, a)))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


# --- candidate-local rules, in first-failure order ---
REQUIRED = ('intent_template', 'kind', 'role', 'root_epoch', 'root_fp',
            'scope', 'scoped_pub', 'seq_alloc', 'serial', 'v', 'valid_from',
            'valid_until')
CTX_REQUIRED = ('mode', 'read_at', 'epoch_public_material_available',
                'revoked_serials', 'root_private_key_delegated',
                'refusal_vocabulary_overridden', 'role_transfer_claimed')
CTX_BOOL = ('epoch_public_material_available', 'root_private_key_delegated',
            'refusal_vocabulary_overridden', 'role_transfer_claimed')
MODES = ('sealed-record', 'live-lease')
ROLES = ('forge', 'tss', 'gateway')  # closed set of organ names, sect-5.1


def read_rules(case):
    """Return (decision, reason) from the published bytes and declared context."""
    inp = case['input']
    cred = dict(inp.get('credential') or {})
    rec = dict(inp.get('receipt') or {})
    pub = bytes.fromhex(inp['root_pub'])
    sig_hex = cred.pop('sig', None)

    # (0) sect-8.2.2 / sect-7.2.1: declared context is explicit; null is not
    # omission, and neither may be supplied by assumption. No defaults.
    ctx = inp.get('context')
    if not isinstance(ctx, dict):
        return 'nonconformant', 'context_missing_field'
    for k in CTX_REQUIRED:
        if k not in ctx:
            return 'nonconformant', 'context_missing_field'
        if ctx[k] is None:
            return 'nonconformant', 'context_null_field'
    for k in CTX_BOOL:
        if not isinstance(ctx[k], bool):
            return 'nonconformant', 'context_bad_type'
    if not isinstance(ctx['read_at'], str) or not ctx['read_at']:
        return 'nonconformant', 'context_bad_type'
    if ctx['mode'] not in MODES:
        return 'nonconformant', 'context_bad_mode'
    if (not isinstance(ctx['revoked_serials'], list)
            or any(not isinstance(s, str) for s in ctx['revoked_serials'])):
        return 'nonconformant', 'context_bad_type'
    if 'live_lease_now' in ctx:
        if not isinstance(ctx['live_lease_now'], str) or not ctx['live_lease_now']:
            return 'nonconformant', 'context_bad_type'
    if ctx['mode'] == 'live-lease' and 'live_lease_now' not in ctx:
        return 'nonconformant', 'context_missing_field'

    # (1) sect-8.2.2: fail-closed on missing field, length, encoding or binding
    if sig_hex is None or any(k not in cred for k in REQUIRED):
        return 'nonconformant', 'credential_missing_field'
    try:
        sig = bytes.fromhex(sig_hex)
    except (TypeError, ValueError):
        return 'nonconformant', 'credential_bad_encoding'
    if len(sig) != 64 or len(pub) != 32 or len(bytes.fromhex(cred['scoped_pub'])) != 32:
        return 'nonconformant', 'credential_bad_length'
    if not ed25519_verify(pub, canonical(cred), sig):
        return 'nonconformant', 'credential_root_sig_bad'

    # (2) sect-8.2.1: root retains private key, revocation and closed refusal vocabulary
    if ctx['root_private_key_delegated'] or ctx['refusal_vocabulary_overridden']:
        return 'nonconformant', 'root_authority_delegated'

    # (3) sect-8.2.1: signed scope binds role, subject class/prefix, validity window, root-epoch serial
    if cred['role'] not in ROLES or not cred['scope'].endswith('/*') or not cred['serial']:
        return 'nonconformant', 'scope_binding_incomplete'
    if cred['root_epoch'] != inp.get('root_epoch'):
        return 'nonconformant', 'root_epoch_mismatch'
    read_at = ctx['read_at']
    if not (cred['valid_from'] <= read_at <= cred['valid_until']):
        return 'nonconformant', 'scope_validity_window_exceeded'

    # (4) sect-8.2.1: offline revocation and root-epoch rollover
    if cred['serial'] in ctx['revoked_serials']:
        return 'nonconformant', 'authority_revoked'
    if ctx['epoch_public_material_available'] is False:
        return 'nonconformant', 'signing_epoch_public_material_unavailable'

    # (5) sect-8.2.1: signing capability only, no organ role or operator-name transfer
    if ctx['role_transfer_claimed']:
        return 'nonconformant', 'role_transfer_claimed'

    # (6) sect-8.2.1: scope must cover the subject and intent template
    scope = cred['scope'][:-1]
    if not rec.get('subject', '').startswith(scope):
        return 'nonconformant', 'subject_out_of_scope'
    iu = rec.get('intent_uri', '')
    tmpl = cred.get('intent_template', '')
    if not (iu.startswith('rttp://') and tmpl == 'rttp://*.' + iu[7:].split('.', 1)[1]):
        return 'nonconformant', 'intent_template_bad'
    seq = rec.get('seal_seq')
    alloc = cred.get('seq_alloc')
    if not (isinstance(alloc, list) and len(alloc) == 2 and isinstance(seq, int)
            and alloc[0] <= seq <= alloc[1]):
        return 'nonconformant', 'seq_out_of_alloc'

    # (7) sect-6.5: sealed record omits sect-7.2 step (2) live-lease rejection.
    # live_lease_now is a candidate-local verifier clock, not part of the signed bytes.
    st = rec.get('state')
    lease_until = st.get('lease_until') if isinstance(st, dict) else None
    if ctx['mode'] == 'live-lease' and lease_until and ctx['live_lease_now'] > lease_until:
        return 'nonconformant', 'lease_expired'

    # (8) evidence axis: canonical digest and scoped signature still required
    body = {k: v for k, v in rec.items() if k not in ('sig', 'address', 'canonical_digest')}
    if hashlib.sha256(canonical(body)).hexdigest() != rec.get('canonical_digest'):
        return 'nonconformant', 'canonical_digest_bad'
    rsig = dict(rec)
    rsig.pop('address', None)
    rsig.pop('sig', None)
    if not ed25519_verify(bytes.fromhex(cred['scoped_pub']), canonical(rsig), bytes.fromhex(rec['sig'])):
        return 'nonconformant', 'record_sig_bad'

    return 'conformant', 'frame_accepted'


evaluate = read_rules  # interface shared with family_runner.py


def main():
    path = os.path.join(HERE, 'vectors.json')
    doc = json.load(open(path, encoding='utf-8'))
    bad = 0
    for c in doc['cases']:
        got = evaluate(c)
        want = (c['expect']['decision'], c['expect']['reason'])
        ok = got == want
        print('%-9s %-24s %-44s %s' % (c['id'], c['rule'], got[1], 'OK' if ok else 'FAIL want=%s' % (want,)))
        if not ok:
            bad += 1
    print('CASES %d / AGREE %d / FAIL %d' % (len(doc['cases']), len(doc['cases']) - bad, bad))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
