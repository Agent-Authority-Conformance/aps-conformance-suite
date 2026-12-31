// Runs the cases against an installed agent-passport-system package. Run it from the directory that has node_modules.
// Test keys only. The mapping: actions -> scope, max_amount -> spend per action, valid_until -> time.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
const dir = process.cwd() + '/node_modules/agent-passport-system/', pkg = JSON.parse(readFileSync(dir + 'package.json'))
const main = pkg.exports?.['.'] ?? pkg.main, entry = typeof main === 'string' ? main : main.import?.default ?? main.import ?? main.default
const A = await import(pathToFileURL(dir + entry).href)
console.error('agent-passport-system', pkg.version)
const data = JSON.parse(readFileSync(new URL('../cases.json', import.meta.url)))
const keys = [1, 2, 3, 4, 5].map(n => `${n}${n}`.repeat(32)), id = i => `did:example:agent-${i}`, ms = t => t.replace('Z', '.000Z')
const pub = new Map(keys.map((k, i) => [`${id(i)}#key-1`, A.publicKeyFromPrivate(k)]))
function chain(grants) {
  const out = []
  grants.forEach((g, i) => {
    const body = { record_type: 'aps:authority-delegation:v1', version: '1.0', issuer: id(i), subject: id(i + 1), verification_method: `${id(i)}#key-1`,
      parent_delegation_id: i ? out[i - 1].delegation_id : null, issued_at: '2026-12-30T01:00:00.000Z', nonce: String(i).repeat(32),
      authority: { scope: { profile: 'aps-hierarchical-v1', grants: g.actions }, spend: { mode: 'bounded', unit: 'USD', per_action: String(g.max_amount), cumulative: String(g.max_amount) },
        time: { not_before: '2026-12-30T01:00:00.000Z', not_after: ms(g.valid_until) }, depth: { remaining: grants.length - 1 - i },
        reputation: { profile: 'aps-score-0-100-v1', ceiling: 100 }, reversibility: { profile: 'aps-tci-v1', ceiling: 'irreversible' }, values: { profile: 'aps-values-identifiers-v1', required: [] } } }
    const delegation_id = A.computeAuthorityDelegationId(body)
    out.push({ ...body, delegation_id, signature: A.signAuthorityDelegation({ ...body, delegation_id }, keys[i]) })
  })
  return out
}
const results = {}
for (const c of [...data.cases, ...data.unscored]) {
  const records = chain(c.grants), last = records.at(-1).authority, r = c.request
  const v = A.verifyAuthorityDelegationChain(records, { now: ms(r.at), resolveVerificationKey: (_i, m) => pub.get(m) ?? null,
    trustRoot: x => x.delegation_id === records[0].delegation_id, resolveRevocation: () => 'active' })
  // The package judges the chain. This script then compares the request with the last grant.
  const fits = last.scope.grants.some(g => A.scopeGrantCovers(g, r.action)) && BigInt(r.amount) <= BigInt(last.spend.per_action)
  results[c.id] = v.valid && fits ? 'allow' : 'refuse'
  console.error(c.id, results[c.id], v.state, v.failures.map(f => `${f.code}@${f.index}`).join(' ') || (fits ? '' : 'request outside the last grant'))
}
console.log(JSON.stringify(results, null, 1))
