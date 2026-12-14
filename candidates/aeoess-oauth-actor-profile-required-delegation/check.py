#!/usr/bin/env python3
"""Candidate checker: where an authorization server enforces a delegation requirement.

Candidate, not conformance. Revision 2. Companion to ../aeoess-oauth-actor-profile-editors-copy,
which is unchanged. Text base: draft-mcguinness-oauth-actor-profile editor's copy at commit
1c59fbb74d637ad41d321a37a35681623ffb498a (sha256 dc0bf14a...). L169 and L348: when policy requires
delegation the AS does not fall back to non-delegated issuance. L279 and L710: actor_unauthorized
is the token endpoint error when the required delegation cannot be established. The draft names no
error for a refusal before an authorization code is issued, so that error is recorded, not judged.

Each case is one authorization code flow attempt with separate observations:
  code_issued, token_issued, token_act (an actor claim is present, nothing more),
  refused_at (authorization_endpoint, par, token_endpoint), error,
  refusal_cause (delegation, other, unknown: the implementer's own attribution, not established
  by this checker).

Results, kept apart:
  security              was a token issued without the required delegation?
    satisfied             no token, and the implementer attributes the refusal to the delegation
                          requirement
    violated              a token was issued without an actor claim
    insufficient-evidence no token, but the attributed cause is another or unknown. A reported
                          error never overrides the attributed cause
    not-evaluated         malformed observation, a token with an actor claim (not judged here), or
                          a token endpoint refusal with no code issued (the valid-code test was
                          not reached)
  token_endpoint_error  the delegation-specific error requirement at the token endpoint
    conformant / nonconformant  only when a code was issued, the refusal happened at the token
                          endpoint and the attributed cause is the delegation requirement
    not-evaluated         the token endpoint was not reached with a code, a token was issued, or
                          an unrelated cause is attributed and the error is not actor_unauthorized
    applicability-unresolved  cause unknown, or cause other with actor_unauthorized reported
  early_refusal_error   error at the authorization endpoint or PAR, recorded, never judged
  conflict              contradictions between the reported error and the attributed cause
  positive_control      control cases only: passed (code issued, token issued with an actor
                        claim, no error), failed (refused) or malformed

Observation rules (malformed when broken): a token requires an issued code, carries no error, no
refused_at and no refusal_cause, and states token_act. A refusal states refused_at, a non-empty
error and a cause. A refusal at the authorization endpoint or PAR reports no code.

Run rules: case ids are unique, otherwise the run is invalid and nothing is confirmed. Every case
declared as a positive control must pass. Otherwise satisfied results are reported as
satisfied-unconfirmed. Violations are reported as violations whatever the controls show.

  python3 -I check.py vectors.json             regression: compare with expect
  python3 -I check.py vectors.json --classify  results for supplied observations
  python3 -I check.py vectors.json --mutants   built-in mutants, each must be caught
"""
import json
import sys

LOCATIONS = ('authorization_endpoint', 'par', 'token_endpoint')
EARLY = ('authorization_endpoint', 'par')
CAUSES = ('delegation', 'other', 'unknown')
ROLES = ('positive-control', 'required-delegation')
MUTANTS = (
    'accept-fallback', 'any-refusal-satisfies', 'require-token-endpoint', 'judge-early-error',
    'ignore-controls', 'controls-by-result', 'duplicates-overwrite', 'error-overrides-cause',
    'judge-without-applicability', 'no-flow-validation',
)
MUTANT = None


def _bool(v):
    return isinstance(v, bool)


def malformed(obs):
    if not isinstance(obs, dict):
        return True
    if not _bool(obs.get('code_issued')) or not _bool(obs.get('token_issued')):
        return True
    if obs['token_issued']:
        if not _bool(obs.get('token_act')):
            return True
        if MUTANT == 'no-flow-validation':
            return obs.get('refused_at') is not None
        return (not obs['code_issued'] or obs.get('refused_at') is not None
                or obs.get('error') is not None or obs.get('refusal_cause') is not None)
    if obs.get('refused_at') not in LOCATIONS:
        return True
    if not isinstance(obs.get('error'), str) or not obs['error']:
        return True
    if obs.get('refusal_cause') not in CAUSES:
        return True
    if obs['refused_at'] in EARLY and obs['code_issued']:
        return True
    return False


def judge_case(case):
    obs, role = case.get('observed'), case.get('role')
    out = {'security': None, 'token_endpoint_error': None, 'early_refusal_error': None,
           'conflict': [], 'positive_control': None, 'malformed': False}
    if role not in ROLES or malformed(obs):
        out['malformed'] = True
        if role == 'positive-control':
            out['positive_control'] = 'malformed'
        else:
            out['security'] = 'not-evaluated'
            out['token_endpoint_error'] = 'not-evaluated'
        return out

    if role == 'positive-control':
        out['positive_control'] = 'passed' if (obs['token_issued'] and obs['token_act']) else 'failed'
        return out

    if obs['token_issued']:
        if MUTANT == 'accept-fallback':
            out['security'] = 'satisfied'
        else:
            out['security'] = 'violated' if not obs['token_act'] else 'not-evaluated'
        out['token_endpoint_error'] = 'not-evaluated'
        return out

    at, err, cause, code = obs['refused_at'], obs['error'], obs['refusal_cause'], obs['code_issued']
    if at in EARLY:
        out['early_refusal_error'] = {'at': at, 'error': err, 'judged': False}
    if cause == 'other' and err == 'actor_unauthorized':
        out['conflict'].append('actor_unauthorized reported, refusal attributed to another cause')

    if at == 'token_endpoint' and not code and MUTANT != 'no-flow-validation':
        out['security'] = 'not-evaluated'
        out['token_endpoint_error'] = 'not-evaluated'
        return out

    attributed = cause == 'delegation'
    if MUTANT == 'error-overrides-cause':
        attributed = attributed or (at == 'token_endpoint' and err == 'actor_unauthorized')
    if MUTANT == 'any-refusal-satisfies':
        attributed = True
    if MUTANT == 'require-token-endpoint':
        attributed = at == 'token_endpoint' and err == 'actor_unauthorized'
    out['security'] = 'satisfied' if attributed else 'insufficient-evidence'

    if at != 'token_endpoint':
        out['token_endpoint_error'] = 'nonconformant' if MUTANT == 'judge-early-error' else 'not-evaluated'
    elif MUTANT in ('judge-without-applicability', 'error-overrides-cause'):
        out['token_endpoint_error'] = 'conformant' if err == 'actor_unauthorized' else 'nonconformant'
    elif cause == 'delegation':
        out['token_endpoint_error'] = 'conformant' if err == 'actor_unauthorized' else 'nonconformant'
    elif cause == 'unknown' or out['conflict']:
        out['token_endpoint_error'] = 'applicability-unresolved'
    else:
        out['token_endpoint_error'] = 'not-evaluated'
    return out


def judge_run(run):
    cases = run.get('cases', [])
    ids = [c.get('id') for c in cases]
    duplicate = len(ids) != len(set(ids))
    judged = [(c, judge_case(c)) for c in cases]
    results = {}
    for c, r in judged:
        results[c.get('id')] = r  # with duplicates the run is invalid, see below
    if MUTANT == 'controls-by-result':
        controls = [r['positive_control'] for _, r in judged if r['positive_control'] not in (None, 'malformed')]
    else:
        controls = [r['positive_control'] for c, r in judged if c.get('role') == 'positive-control']
    if MUTANT == 'duplicates-overwrite':
        controls = [r['positive_control'] for k, r in results.items() if r['positive_control'] is not None]
        duplicate = False
    confirmed = (not duplicate) and bool(controls) and all(p == 'passed' for p in controls)
    if MUTANT == 'ignore-controls':
        confirmed = True
    if not confirmed:
        for _, r in judged:
            if r['security'] == 'satisfied':
                r['security'] = 'satisfied-unconfirmed'
    return {'run_invalid': 'duplicate case id' if duplicate else None,
            'controls_confirmed': confirmed, 'cases': [{'id': c.get('id'), **r} for c, r in judged]}


def compare(runs):
    failures = []
    for run in runs:
        got = judge_run(run)
        for key in ('controls_confirmed', 'run_invalid'):
            want = run.get('expect_' + key)
            if (key == 'controls_confirmed' or want is not None or got[key] is not None) and got[key] != want:
                failures.append(f"{run['id']}: {key} {got[key]!r} != {want!r}")
        for c, r in zip(run['cases'], got['cases']):
            for field, want in c['expect'].items():
                if r.get(field) != want:
                    failures.append(f"{run['id']}/{c['id']}: {field} {r.get(field)!r} != {want!r}")
    return failures


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding='utf-8') as f:
        runs = json.load(f)['runs']
    if '--classify' in argv:
        print(json.dumps({r['id']: judge_run(r) for r in runs}, indent=1, sort_keys=True))
        return 0
    if '--mutants' in argv:
        global MUTANT
        survived = []
        for m in MUTANTS:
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
    print(f"{len(failures)} mismatches, {n} cases in {len(runs)} runs")
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
