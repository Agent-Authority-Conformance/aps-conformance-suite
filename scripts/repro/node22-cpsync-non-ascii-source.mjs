#!/usr/bin/env node
// Minimal reproducer for the abort reported in #256. No dependencies.
//
// Run it on Windows from any directory. The source tree gets a non-ASCII name of its own
// (`cpsync-repro-ü-é-源-...` under the system temp directory), so the result does not depend
// on where the script is run from:
//
//   node scripts/repro/node22-cpsync-non-ascii-source.mjs sync    # recursive fs.cpSync
//   node scripts/repro/node22-cpsync-non-ascii-source.mjs async   # fs.promises.cp
//
// Recorded on windows-latest (GitHub Actions), 2026-11-28, directory `apsrün-café`,
// runs 46170735134 and 46171016206 of the temporary workflow win-cjk-path:
//
//   sync   Node 22.23.2  process exits -1073740791 (0xC0000409), nothing printed
//   sync   Node 22.23.5  same
//   sync   Node 24.22.3  prints "copied"
//   async  all three     prints "copied"
//   sync from an ASCII source into the non-ASCII directory, all three: prints "copied"
//   every step from the ASCII directory `apsrun` on 22.23.2: prints "copied"
//
// These historical recordings used working-directory-based source paths, including inline
// probes. They do not validate this script's current form.
//
// The current self-contained form, recorded on windows-latest, 2026-11-28, run 46192470793,
// Node 22.23.5, source `cpsync-repro-ü-é-源-...` under an ASCII temp directory:
//
//   async  prints "copied"
//   sync   process exits -1073740791, nothing printed after the source line
//
// Other Node versions were not run with this form.
//
// Exit codes: 0 the copy completed and the two copied files hold the expected contents, 2 bad
// usage, 3 setup failed before the copy, 4 the copy returned and the contents do not match.
// A copy that throws ends the process with Node's own uncaught error exit. Cleanup of the
// temp trees is best effort on normal completion and on JavaScript failures. A native abort
// inside cpSync bypasses it and leaves the trees behind.
//
// Characters exercised in the historical experiments: accented Latin (ü, é) and CJK. Other scripts were not tested.
// Related upstream: nodejs/node#59636 (same exit code in Node's own Windows CI for a
// Unicode folder copy test) and nodejs/node#61950 (cpSync non-ASCII fix, in 24.15.0).
// Whether Node 22 received that fix was not checked.
import { cpSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { cp } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const mode = process.argv[2]
if (mode !== 'sync' && mode !== 'async') { console.error('usage: node22-cpsync-non-ascii-source.mjs sync|async'); process.exit(2) }
const FILES = [['a.txt', 'a'], [join('sub', 'b.txt'), 'b']]

async function main() {
  let src, dstRoot
  try {
    let dst
    try {
      src = mkdtempSync(join(tmpdir(), 'cpsync-repro-ü-é-源-'))
      mkdirSync(join(src, 'sub'))
      for (const [f, text] of FILES) writeFileSync(join(src, f), text)
      dstRoot = mkdtempSync(join(tmpdir(), 'cpsync-repro-dst-'))
      dst = join(dstRoot, 'out')
    } catch (e) {
      console.error('setup failed before the copy:', e?.message ?? e)
      process.exitCode = 3
      return
    }
    console.log(process.version, mode, 'source', src)
    if (mode === 'sync') cpSync(src, dst, { recursive: true })
    else await cp(src, dst, { recursive: true })
    let same = true
    for (const [f, text] of FILES) {
      try { if (readFileSync(join(dst, f), 'utf8') !== text) same = false } catch { same = false }
    }
    if (!same) { console.error('copy returned and the copied contents do not match'); process.exitCode = 4; return }
    console.log('copied')
  } finally {
    for (const d of [src, dstRoot]) {
      if (d === undefined) continue
      try { rmSync(d, { recursive: true, force: true }) } catch {}
    }
  }
}
await main()
