#!/usr/bin/env python3
"""Weaken each rule in a plausible way and show that at least one case kills the mutant.
Standard library only. Exit 0 when every mutant is killed."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check

DOC = json.load(open(os.path.join(HERE, 'vectors.json'), encoding='utf-8'))
CASES = DOC['cases']


def weaken(case, name):
    """Apply one rule weakening to check.read_rules's verdict."""
    got = check.read_rules(case)
    ctx = case['input'].get('context') or {}

    def pass_if(reason):
        return ('conformant', 'frame_accepted') if got[1] == reason else got

    if name == 'R-CRED-ROOT-SIG: accept any root signature':
        return pass_if('credential_root_sig_bad')
    if name == 'R-CRED-ROOT-SIG: assume missing sig':
        return pass_if('credential_missing_field')
    if name == 'R-CRED-ROOT-SIG: accept bad length or encoding':
        return pass_if('credential_bad_length') if got[1] == 'credential_bad_length' else pass_if('credential_bad_encoding')
    if name == 'R-ROOT-RETAIN: allow root authority delegation':
        return pass_if('root_authority_delegated')
    if name == 'R-SCOPE-BIND: ignore validity window':
        return pass_if('scope_validity_window_exceeded')
    if name == 'R-SCOPE-COVERS: ignore subject scope':
        return pass_if('subject_out_of_scope')
    if name == 'R-SCOPE-COVERS: ignore intent template':
        return pass_if('intent_template_bad')
    if name == 'R-SCOPE-COVERS: ignore seq_alloc':
        return pass_if('seq_out_of_alloc')
    if name == 'R-OFFLINE-REVOCATION: ignore revocation record':
        return pass_if('authority_revoked')
    if name == 'R-OFFLINE-REVOCATION: ignore epoch public material availability':
        return pass_if('signing_epoch_public_material_unavailable')
    if name == 'R-SIGNING-CAPABILITY-ONLY: allow role or operator transfer':
        return pass_if('role_transfer_claimed')
    if name == 'R-SEALED-RECORD: apply live-lease step (2) to sealed records':
        st = (case['input'].get('receipt') or {}).get('state')
        lease = st.get('lease_until') if isinstance(st, dict) else None
        if ctx.get('mode') == 'sealed-record' and lease and ctx.get('live_lease_now', '') > lease:
            return ('nonconformant', 'lease_expired')
        return got
    if name == 'R-SEALED-RECORD: skip evidence axis for sealed records':
        if ctx.get('mode') == 'sealed-record' and got[1] in ('canonical_digest_bad', 'record_sig_bad'):
            return ('conformant', 'frame_accepted')
        return got
    if name == 'R-OFFLINE-REVOCATION: supply omitted context fields by assumption':
        # Previous selective-default behavior: three context keys defaulted
        # while read_at and root_epoch refused. Killed by SS-N19/N20/N21.
        old = dict(case)
        ci = dict(case['input'])
        cc = dict(ci.get('context') or {})
        cc.setdefault('revoked_serials', [])
        cc.setdefault('epoch_public_material_available', True)
        cc.setdefault('mode', 'sealed-record')
        ci['context'] = cc
        old['input'] = ci
        return check.read_rules(old)
    if name == 'R-ROOT-RETAIN: supply omitted boolean context flags by assumption':
        # Previous .get()-default-to-False behavior for the three authority flags.
        # Killed by SS-N28, SS-N31 and SS-N34.
        old = dict(case)
        ci = dict(case['input'])
        cc = dict(ci.get('context') or {})
        for f in check.CTX_BOOL[1:]:
            cc.setdefault(f, False)
        ci['context'] = cc
        old['input'] = ci
        return check.read_rules(old)
    raise ValueError(name)


MUTANTS = [
    'R-CRED-ROOT-SIG: accept any root signature',
    'R-CRED-ROOT-SIG: assume missing sig',
    'R-CRED-ROOT-SIG: accept bad length or encoding',
    'R-ROOT-RETAIN: allow root authority delegation',
    'R-SCOPE-BIND: ignore validity window',
    'R-SCOPE-COVERS: ignore subject scope',
    'R-SCOPE-COVERS: ignore intent template',
    'R-SCOPE-COVERS: ignore seq_alloc',
    'R-OFFLINE-REVOCATION: ignore revocation record',
    'R-OFFLINE-REVOCATION: ignore epoch public material availability',
    'R-SIGNING-CAPABILITY-ONLY: allow role or operator transfer',
    'R-SEALED-RECORD: apply live-lease step (2) to sealed records',
    'R-SEALED-RECORD: skip evidence axis for sealed records',
    'R-OFFLINE-REVOCATION: supply omitted context fields by assumption',
    'R-ROOT-RETAIN: supply omitted boolean context flags by assumption',
]


M = dict((name, (lambda c, _n=name: weaken(c, _n))) for name in MUTANTS)


def main():
    alive = 0
    for name in MUTANTS:
        killers = []
        for c in CASES:
            want = (c['expect']['decision'], c['expect']['reason'])
            if weaken(c, name) != want:
                killers.append(c['id'])
        print('%-72s %s' % (name, 'KILLED by ' + ','.join(killers[:5]) if killers else 'ALIVE'))
        if not killers:
            alive += 1
    print('MUTANTS %d / KILLED %d / ALIVE %d' % (len(MUTANTS), len(MUTANTS) - alive, alive))
    return 1 if alive else 0


if __name__ == '__main__':
    raise SystemExit(main())
