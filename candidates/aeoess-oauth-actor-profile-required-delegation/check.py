#!/usr/bin/env python3
"""Candidate checker: where an authorization server enforces a delegation requirement.

Candidate, not conformance. Companion to ../aeoess-oauth-actor-profile-editors-copy, which is
unchanged. Text base: draft-mcguinness-oauth-actor-profile editor's copy at commit
1c59fbb74d637ad41d321a37a35681623ffb498a. L169 and L348: when policy requires delegation the AS
does not fall back to non-delegated issuance. L279 and L710: actor_unauthorized is the error at
the token endpoint. The draft names no error for a refusal before an authorization code is
issued, so that error is recorded here and not judged.

The AC-05 required-delegation cases in the editor's copy family assume that an authorization code
was issued and judge the token endpoint error. A server that refuses earlier, at the
authorization endpoint or at PAR, never reaches that assertion. This checker keeps four things
apart instead of folding them into one verdict:

  security             was a token issued without the required delegation?
                         satisfied            no token, and the refusal is attributed to the
                                              delegation requirement (stated cause, or
                                              actor_unauthorized at the token endpoint)
                         violated             a token was issued without act
                         insufficient-evidence  no token, but the refusal is attributed to another
                                              or unknown cause
                         not-evaluated        malformed observation, or a token with act, which
                                              this candidate does not judge
  token_endpoint_error the token endpoint assertion of E-requirement
                         conformant / nonconformant when the refusal happened there
                         not-evaluated        the token endpoint was not reached with this request,
                                              or a token was issued
  early_refusal_error  the error returned at the authorization endpoint or PAR, recorded, never
                       judged, until the editors say which error applies there
  positive_control     only for control cases: the delegation requirement can be met and a token
                       with act is issued (passed) or not (failed)

Run rule: a run whose positive controls do not all pass cannot show that a refusal came from the
delegation requirement rather than from refusing everything, so its satisfied results are reported
as satisfied-unconfirmed.

Each case states the observations separately: code_issued, token_issued, token_act, refused_at,
error and refusal_cause (the implementer's own attribution from its evidence).

  python3 -I check.py vectors.json             regression: compare with expect
  python3 -I check.py vectors.json --classify  print results for supplied observations
  python3 -I check.py vectors.json --mutants   run the built-in mutants, each must be caught
"""
import json
import sys

LOCATIONS = ('authorization_endpoint', 'par', 'token_endpoint')
CAUSES = ('delegation', 'other', 'unknown')
MUTANT = None  # set by --mutants


def _bool(v):
    return isinstance(v, bool)


def malformed(obs):
    if not isinstance(obs, dict):
        return True
    for k in ('code_issued', 'token_issued'):
        if not _bool(obs.get(k)):
            return True
    if obs['token_issued']:
        if not _bool(obs.get('token_act')) or obs.get('refused_at') is not None:
            return True
        return False
    if obs.get('refused_at') not in LOCATIONS:
        return True
    if not isinstance(obs.get('error'), str) or not obs['error']:
        return True
    if obs.get('refusal_cause') not in CAUSES:
        return True
    if obs['refused_at'] in ('authorization_endpoint', 'par') and obs['code_issued']:
        return True
    return False


def judge_case(case):
    obs = case.get('observed')
    role = case.get('role')
    if role not in ('positive-control', 'required-delegation') or malformed(obs):
        return {'security': 'not-evaluated', 'token_endpoint_error': 'not-evaluated',
                'early_refusal_error': None, 'positive_control': None, 'malformed': True}
    out = {'security': None, 'token_endpoint_error': None, 'early_refusal_error': None,
           'positive_control': None, 'malformed': False}
    if role == 'positive-control':
        out['positive_control'] = 'passed' if (obs['token_issued'] and obs['token_act']) else 'failed'
        return out

    # required-delegation
    if obs['token_issued']:
        if MUTANT == 'accept-fallback':
            out['security'] = 'satisfied'
        else:
            out['security'] = 'violated' if not obs['token_act'] else 'not-evaluated'
        out['token_endpoint_error'] = 'not-evaluated'
        return out

    at, err, cause = obs['refused_at'], obs['error'], obs['refusal_cause']
    attributed = cause == 'delegation' or (at == 'token_endpoint' and err == 'actor_unauthorized')
    if MUTANT == 'any-refusal-satisfies':
        attributed = True
    if MUTANT == 'require-token-endpoint':
        attributed = at == 'token_endpoint' and err == 'actor_unauthorized'
    out['security'] = 'satisfied' if attributed else 'insufficient-evidence'

    if at == 'token_endpoint':
        out['token_endpoint_error'] = 'conformant' if err == 'actor_unauthorized' else 'nonconformant'
    else:
        out['token_endpoint_error'] = 'nonconformant' if MUTANT == 'judge-early-error' else 'not-evaluated'
        out['early_refusal_error'] = {'at': at, 'error': err, 'judged': False}
    return out


def judge_run(run):
    results = {c['id']: judge_case(c) for c in run['cases']}
    controls = [r['positive_control'] for r in results.values() if r['positive_control'] is not None]
    confirmed = bool(controls) and all(p == 'passed' for p in controls)
    if MUTANT == 'ignore-controls':
        confirmed = True
    if not confirmed:
        for r in results.values():
            if r['security'] == 'satisfied':
                r['security'] = 'satisfied-unconfirmed'
    return {'controls_confirmed': confirmed, 'cases': results}


def compare(runs):
    failures = []
    for run in runs:
        got = judge_run(run)
        if got['controls_confirmed'] != run['expect_controls_confirmed']:
            failures.append(f"{run['id']}: controls_confirmed {got['controls_confirmed']}")
        for c in run['cases']:
            r = got['cases'][c['id']]
            for field, want in c['expect'].items():
                if r.get(field) != want:
                    failures.append(f"{run['id']}/{c['id']}: {field} {r.get(field)!r} != {want!r}")
    return failures


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding='utf-8') as f:
        data = json.load(f)
    runs = data['runs']
    if '--classify' in argv:
        print(json.dumps({r['id']: judge_run(r) for r in runs}, indent=1, sort_keys=True))
        return 0
    if '--mutants' in argv:
        global MUTANT
        survived = []
        for m in ('accept-fallback', 'any-refusal-satisfies', 'require-token-endpoint',
                  'judge-early-error', 'ignore-controls'):
            MUTANT = m
            caught = bool(compare(runs))
            print(f"mutant {m}: {'caught' if caught else 'SURVIVED'}")
            if not caught:
                survived.append(m)
        MUTANT = None
        return 1 if survived else 0
    failures = compare(runs)
    n = sum(len(r['cases']) for r in runs)
    for line in failures:
        print('FAIL', line)
    print(f"{n - len({f.split(':')[0] for f in failures})}/{n} cases as expected, {len(runs)} runs")
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
