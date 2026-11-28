// Copyright 2026 Tymofii Pidlisnyi. Apache-2.0 license.
//
// Harness control. A positive control shows the harness can return a pass. It does not show
// that the harness would notice a missing ancestor check. This runs the APS harness with the
// ancestor status check disabled and requires the suite to FAIL on exactly AR-1 and AR-2.
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { dirname } from 'node:path'

const cwd = dirname(fileURLToPath(import.meta.url))
const run = (args) => spawnSync(process.execPath, ['--import', 'tsx', 'aps/run.mts', ...args], { cwd, encoding: 'utf8' })
const parse = (p) => { try { return JSON.parse(p.stdout) } catch { return null } }
const IDS = ['AR-1', 'AR-2', 'AR-3']
const obs = (o, id) => o.rows.find((r) => r.id === id)?.observed

const normal = run([]), nOut = parse(normal)
const disabled = run(['--disable-ancestor-check']), dOut = parse(disabled)
const checks = [
  ['normal run exits 0 with no failed scenario', normal.status === 0 && !!nOut && nOut.failed.length === 0],
  ['with the ancestor check disabled the suite exits non-zero', disabled.status !== 0 && !!dOut],
  ['and the failed scenarios are exactly AR-1 and AR-2', !!dOut && JSON.stringify(dOut.failed) === JSON.stringify(['AR-1', 'AR-2'])],
  ['and AR-3 still passes', !!dOut && dOut.rows.find((r) => r.id === 'AR-3')?.result === 'PASS'],
  ['both runs hold exactly the three scenarios', [nOut, dOut].every((o) => !!o && JSON.stringify(o.rows.map((r) => r.id)) === JSON.stringify(IDS))],
  ['the expected outcomes are identical in both runs', !!nOut && !!dOut && JSON.stringify(nOut.rows.map((r) => r.expected)) === JSON.stringify(dOut.rows.map((r) => r.expected))],
  ['disabled AR-1 and AR-2 are observed as valid and allow', !!dOut && ['AR-1', 'AR-2'].every((id) => { const o = obs(dOut, id); return !!o && o.authority_status === 'valid' && o.authorization_decision === 'allow' })],
  ['AR-3 is observed the same in both runs', !!nOut && !!dOut && JSON.stringify(obs(nOut, 'AR-3')) === JSON.stringify(obs(dOut, 'AR-3'))],
]
let bad = 0
for (const [name, ok] of checks) { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}`); if (!ok) bad++ }
if (dOut) for (const r of dOut.rows) console.log(`     disabled: ${r.id} observed ${r.observed.authority_status}/${r.observed.authorization_decision} -> ${r.result}`)
process.exit(bad ? 1 : 0)
