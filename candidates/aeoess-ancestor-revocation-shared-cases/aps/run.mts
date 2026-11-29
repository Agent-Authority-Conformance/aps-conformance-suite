// Copyright 2026 Tymofii Pidlisnyi. Apache-2.0 license.
//
// APS run of the shared scenarios in ../scenarios.json (revision 2, five scenarios). Offline. SYNTHETIC: fixed
// public test keys and example DIDs. Everything is imported from the package root of the
// published npm package agent-passport-system.
//
// How the scenarios are written in APS records:
//   parent authorization  = a root AuthorityDelegationV1, principal -> delegator
//   child authorization   = a sub-delegation, delegator -> sub_agent, naming the parent by id
//   revocation            = an AuthorityRevocationV1 signed by the principal
//   verifier's knowledge  = an InMemoryAuthorityRevocationStore. A delegation the store
//                           tracks and holds no revocation for is active. A delegation the
//                           store does not track has unknown status.
//
// The SDK decides `authority_status`. For AR-1 and AR-2 the harness formats the SDK's failure
// code and chain position as `reason`. For AR-3 the harness supplies the reason text.
// `authorization_decision` is a rule of this harness: allow only when the chain is valid and
// the leaf scope covers the action class.
// In draft-pidlisnyi-aps a valid chain is admissibility, not authorization to dispatch.
//
// APS has no field in a delegation that asks for a status check. The chain rules ask for
// the revocation status of every member. So AR-2a and AR-2b are the same APS records and none
// is invented to tell them apart.
// AR-4: the verifier is given the child record only.
// `diagnostics.status_answers` lists, for each chain position the SDK asked about, the answer
// it was given, whether the control bypassed the check, and whether the backing resolver was
// called. Recorded by the harness.
// `inputs_digest` is the sha256 of the records, the revocation, the tracked ids and the chain
// presented in a scenario, taken before the bypass is applied, so control.mjs can require the
// same inputs in both modes.
//
// --disable-ancestor-check: the SDK still asks the harness about every member, and the harness
// answers `active` for every ancestor without calling the backing resolver. It exists for
// control.mjs, which expects the suite to FAIL on the scenarios declared below in that mode.
import { createHash } from 'node:crypto'
import { readFileSync, writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join } from 'node:path'
import {
  AUTHORITY_DELEGATION_RECORD_TYPE, AUTHORITY_DELEGATION_VERSION, SCOPE_PROFILE_V1, REPUTATION_PROFILE_V1,
  VALUES_PROFILE_V1, REVERSIBILITY_PROFILE_V1, publicKeyFromPrivate, issueAuthorityDelegation,
  issueSubAuthorityDelegation, issueAuthorityRevocation, recordAuthorityRevocation, verifyAuthorityDelegationChain,
  InMemoryAuthorityRevocationStore, createAuthorityRevocationResolver, scopeGrantCovers,
} from 'agent-passport-system'
import type { AuthorityDelegationBodyV1, AuthorityDelegationV1, AuthorityChainVerificationOptions } from 'agent-passport-system'

const HERE = dirname(fileURLToPath(import.meta.url))
const DISABLE_ANCESTOR_CHECK = process.argv.includes('--disable-ancestor-check')
const sdkVersion = JSON.parse(readFileSync(join(HERE, '..', 'node_modules', 'agent-passport-system', 'package.json'), 'utf8')).version
const scenarios = JSON.parse(readFileSync(join(HERE, '..', 'scenarios.json'), 'utf8'))

const NAMES = ['principal', 'delegator', 'sub-agent']
const did = (n: string) => `did:example:${n}`, vm = (n: string) => `${did(n)}#key-1`
const priv: Record<string, string> = Object.fromEntries(NAMES.map((n, i) => [n, (0x51 + i).toString(16).repeat(32)]))
const keys = new Map(NAMES.map((n) => [vm(n), publicKeyFromPrivate(priv[n])]))
const resolveVerificationKey = (controller: string, method: string) => (method.startsWith(controller + '#') ? keys.get(method) ?? null : null)
const T = { parent: '2026-11-01T00:00:00.000Z', child: '2026-11-01T00:01:00.000Z', revoked: '2026-11-02T00:00:00.000Z', request: '2026-11-03T00:00:00.000Z', end: '2026-12-31T00:00:00.000Z' }
const GRANT = 'payments:send'
const authority = (depth: number, notBefore: string): AuthorityDelegationBodyV1['authority'] => ({
  scope: { profile: SCOPE_PROFILE_V1, grants: [GRANT] },
  spend: { mode: 'unbounded' }, depth: { remaining: depth }, time: { not_before: notBefore, not_after: T.end },
  reputation: { profile: REPUTATION_PROFILE_V1, ceiling: 80 },
  values: { profile: VALUES_PROFILE_V1, required: ['F-001'] },
  reversibility: { profile: REVERSIBILITY_PROFILE_V1, ceiling: 'compensable' },
})

function build() {
  const parent = issueAuthorityDelegation({
    record_type: AUTHORITY_DELEGATION_RECORD_TYPE, version: AUTHORITY_DELEGATION_VERSION, parent_delegation_id: null,
    issuer: did('principal'), subject: did('delegator'), verification_method: vm('principal'), issued_at: T.parent,
    nonce: '000102030405060708090a0b0c0d0e0f', authority: authority(1, T.parent) }, priv['principal'])
  const child = issueSubAuthorityDelegation(parent, {
    record_type: AUTHORITY_DELEGATION_RECORD_TYPE, version: AUTHORITY_DELEGATION_VERSION, parent_delegation_id: parent.delegation_id,
    issuer: did('delegator'), subject: did('sub-agent'), verification_method: vm('delegator'), issued_at: T.child,
    nonce: '101112131415161718191a1b1c1d1e1f', authority: authority(0, T.child) }, priv['delegator'],
    { now: T.child, resolveVerificationKey, resolveRevocation: () => 'active' })
  return { parent, child }
}

function runScenario(id: string) {
  const { parent, child } = build()
  const store = new InMemoryAuthorityRevocationStore()
  const opts = { resolveVerificationKey }
  store.track(child.delegation_id)
  if (id !== 'AR-2a' && id !== 'AR-2b') store.track(parent.delegation_id)   // AR-2a, AR-2b: no status source covers the parent
  let revocation: unknown = null
  if (id === 'AR-1') {
    const rev = issueAuthorityRevocation(parent, { now: T.revoked, revoker: did('principal'), verification_method: vm('principal'), reason_code: 'principal_revoked', nonce: '202122232425262728292a2b2c2d2e2f' }, priv['principal'])
    const rec = recordAuthorityRevocation(store, parent, rev, opts)
    if (!rec.recorded) throw new Error('fixture error: the revocation was not accepted by the store')
    revocation = rev
  }
  const resolver = createAuthorityRevocationResolver(store, opts)
  const chain = id === 'AR-4' ? [child] : [parent, child]      // AR-4: the parent record cannot be obtained
  const tracked = [child.delegation_id, parent.delegation_id].filter((d) => store.tracks(d))
  const inputsDigest = 'sha256:' + createHash('sha256').update(JSON.stringify({ parent, child, revocation, tracked, chain_presented: chain.map((c) => c.delegation_id), request_time: T.request, action_class: GRANT })).digest('hex')
  const statusAnswers: { position: number; answer: string; bypassed: boolean; backing_resolver_called: boolean }[] = []
  const resolveRevocation: AuthorityChainVerificationOptions['resolveRevocation'] = (d) => {
    const bypassed = DISABLE_ANCESTOR_CHECK && d.delegation_id !== child.delegation_id
    const answer = bypassed ? 'active' : resolver(d)
    statusAnswers.push({ position: chain.findIndex((c) => c.delegation_id === d.delegation_id), answer, bypassed, backing_resolver_called: !bypassed })
    return answer
  }
  const v = verifyAuthorityDelegationChain(chain, { now: T.request, resolveVerificationKey, trustRoot: (r: AuthorityDelegationV1) => r.issuer === did('principal'), resolveRevocation })
  const failures = (v.failures ?? []).map((f) => `${f.code}@${f.index}`)
  const covered = child.authority.scope.grants.some((g: string) => scopeGrantCovers(g, GRANT))
  return {
    id,
    authority_status: v.state,
    authorization_decision: v.state === 'valid' && covered ? 'allow' : 'deny',
    reason: failures.length ? failures.join('+') : v.state === 'valid' ? (covered ? 'chain valid, scope covers the action class' : 'chain valid, action class outside the leaf scope') : 'none given',
    diagnostics: { records_presented: chain.length, status_answers: statusAnswers },
    inputs_digest: inputsDigest,
  }
}

// What the submitter expects APS to report. `@0` is the position of the parent in the chain.
const EXPECTED: Record<string, { authority_status: string; authorization_decision: string; reason: string }> = {
  'AR-1': { authority_status: 'invalid', authorization_decision: 'deny', reason: 'REVOKED@0' },
  'AR-2a': { authority_status: 'indeterminate', authorization_decision: 'deny', reason: 'REVOCATION_UNKNOWN@0' },
  'AR-2b': { authority_status: 'indeterminate', authorization_decision: 'deny', reason: 'REVOCATION_UNKNOWN@0' },
  'AR-3': { authority_status: 'valid', authorization_decision: 'allow', reason: 'chain valid, scope covers the action class' },
  // Set after the first run of this case and read against the SDK's chain rules: with the child
  // presented alone, position 0 is the child, and it is not a root the verifier accepts.
  'AR-4': { authority_status: 'invalid', authorization_decision: 'deny', reason: 'ROOT_UNTRUSTED@0' },
}
// The scenarios whose APS expectation depends on the ancestor status check. control.mjs
// bypasses that check and requires exactly these to fail.
const DEPENDS_ON_ANCESTOR_STATUS_CHECK = ['AR-1', 'AR-2a', 'AR-2b']

const rows = scenarios.scenarios.map((s: any) => {
  const observed = runScenario(s.id), expected = EXPECTED[s.id]
  const pass = !!expected && (['authority_status', 'authorization_decision', 'reason'] as const).every((k) => observed[k] === expected[k])
  return { id: s.id, title: s.title, expected, observed, result: pass ? 'PASS' : 'FAIL' }
})
const failed = rows.filter((r: any) => r.result !== 'PASS').map((r: any) => r.id)
const out = { implementation: 'agent-passport-system', version: sdkVersion, ancestor_check: DISABLE_ANCESTOR_CHECK ? 'DISABLED (control mode)' : 'enabled', decision_rule: 'harness: allow only when the chain is valid and the leaf scope covers the action class', scenarios_revision: scenarios.revision, depends_on_ancestor_status_check: DEPENDS_ON_ANCESTOR_STATUS_CHECK, rows, failed }
console.log(JSON.stringify(out, null, 2))
if (!DISABLE_ANCESTOR_CHECK) writeFileSync(join(HERE, '..', 'runs', `aps-${sdkVersion}-revision-${scenarios.revision}.json`), JSON.stringify(out, null, 2) + '\n')
process.exit(failed.length ? 1 : 0)
