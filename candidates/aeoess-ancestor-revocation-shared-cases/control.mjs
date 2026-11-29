// Copyright 2026 Tymofii Pidlisnyi. Apache-2.0 license.
//
// Harness control. A positive control shows the harness can return a pass. It does not show
// that the harness would notice a missing ancestor check. This runs the APS adapter with the
// ancestor status check bypassed, with inputs and expected outcomes unchanged, and requires
// the suite to FAIL on exactly the scenarios the adapter declares as depending on that check.
// Which scenarios those are is the adapter's declaration, not a rule for other projects.
import { spawnSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join } from 'node:path'

const cwd = dirname(fileURLToPath(import.meta.url))
const run = (args) => spawnSync(process.execPath, ['--import', 'tsx', 'aps/run.mts', ...args], { cwd, encoding: 'utf8' })
const parse = (p) => { try { return JSON.parse(p.stdout) } catch { return null } }
const SC = JSON.parse(readFileSync(join(cwd, 'scenarios.json'), 'utf8'))
const IDS = SC.scenarios.map((s) => s.id)
const DECLARED = SC.revisions.find((r) => r.revision === SC.revision)?.scenarios ?? []
const obs = (o, id) => o.rows.find((r) => r.id === id)?.observed
const core = (o) => o && { authority_status: o.authority_status, authorization_decision: o.authorization_decision, reason: o.reason }
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b)

const normal = run([]), nOut = parse(normal)
const disabled = run(['--disable-ancestor-check']), dOut = parse(disabled)
const DEP = nOut?.depends_on_ancestor_status_check ?? []
const REST = IDS.filter((id) => !DEP.includes(id))
const checks = [
  ['normal run exits 0 with no failed scenario', normal.status === 0 && !!nOut && nOut.failed.length === 0],
  ['the adapter declares at least one scenario as depending on the ancestor status check', DEP.length > 0 && DEP.every((id) => IDS.includes(id))],
  ['scenarios.json lists exactly the scenarios its current revision declares', DECLARED.length > 0 && same(IDS, DECLARED)],
  ['both runs hold exactly the scenarios in scenarios.json', [nOut, dOut].every((o) => !!o && same(o.rows.map((r) => r.id), IDS))],
  ['the declaration and the expected outcomes are identical in both runs', !!nOut && !!dOut && same(nOut.depends_on_ancestor_status_check, dOut.depends_on_ancestor_status_check) && same(nOut.rows.map((r) => r.expected), dOut.rows.map((r) => r.expected))],
  ['the inputs of every scenario are identical in both runs', !!nOut && !!dOut && IDS.every((id) => { const a = obs(nOut, id)?.inputs_digest; return typeof a === 'string' && a === obs(dOut, id)?.inputs_digest })],
  ['with the check bypassed the suite exits non-zero', disabled.status !== 0 && !!dOut],
  ['and the failed scenarios are exactly the declared ones', !!dOut && same(dOut.failed, DEP)],
  ['each declared scenario is then observed as valid and allow', !!dOut && DEP.every((id) => { const o = obs(dOut, id); return !!o && o.authority_status === 'valid' && o.authorization_decision === 'allow' })],
  ['every other scenario is observed the same in both runs and still passes', !!nOut && !!dOut && REST.every((id) => same(core(obs(nOut, id)), core(obs(dOut, id))) && dOut.rows.find((r) => r.id === id)?.result === 'PASS')],
]
let bad = 0
for (const [name, ok] of checks) { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}`); if (!ok) bad++ }
console.log(`     declared as depending on the check: ${DEP.join(', ')}`)
if (dOut) for (const r of dOut.rows) console.log(`     bypassed: ${r.id} observed ${r.observed.authority_status}/${r.observed.authorization_decision} -> ${r.result}`)
process.exit(bad ? 1 : 0)
