// Usage: node run-ts.mjs <node_modules dir> <fixture dir>
import fs from 'node:fs'
import path from 'node:path'
import { pathToFileURL } from 'node:url'
const [nm, fx] = process.argv.slice(2)
const pkgDir = path.join(nm, 'agent-passport-system')
const pkg = JSON.parse(fs.readFileSync(path.join(pkgDir, 'package.json'), 'utf8'))
const sdk = await import(pathToFileURL(path.join(pkgDir, pkg.main || 'dist/index.js')).href)
const chain = JSON.parse(fs.readFileSync(path.join(fx, 'chain.json'), 'utf8'))
const vectors = JSON.parse(fs.readFileSync(path.join(fx, 'vectors.json'), 'utf8'))
const keys = chain.verification_keys
const resolveKey = (_s, k) => keys[k]
const boundary = chain.identities.enforcement_boundary
const pred = chain.receipts.decision_permit
const out = { package: 'agent-passport-system', version: pkg.version, predecessor_supplied: 'decision_permit', cases: [] }
for (const v of vectors.cases) {
  const r = sdk.verifyReceiptWithDecisionV1(chain.cases[v.case], chain.decision_evidence[v.decision_evidence], resolveKey, { boundaryIdentity: boundary, predecessor: pred })
  const p = Object.fromEntries(Object.entries(r).filter(([k]) => k.includes('predecessor')))
  out.cases.push({ id: v.id, status: r.status, valid: r.valid, errors: r.errors, ...p })
}
console.log(JSON.stringify(out, null, 1))
