#!/usr/bin/env node
// Minimal reproducer for the abort reported in #256. No dependencies.
//
// Run it on Windows from a working directory whose path has a non-ASCII character,
// for example a checkout under `apsrün-café`:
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
// Tested characters: accented Latin (ü, é) and CJK. Other scripts were not tested.
// Related upstream: nodejs/node#59636 (same exit code in Node's own Windows CI for a
// Unicode folder copy test) and nodejs/node#61950 (cpSync non-ASCII fix, in 24.15.0).
// Whether Node 22 received that fix was not checked.
import { cpSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { cp } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const mode = process.argv[2]
if (mode !== 'sync' && mode !== 'async') { console.error('usage: node22-cpsync-non-ascii-source.mjs sync|async'); process.exit(2) }
const src = mkdtempSync(join(process.cwd(), 'cpsync-repro-src-'))
mkdirSync(join(src, 'sub'))
writeFileSync(join(src, 'a.txt'), 'a')
writeFileSync(join(src, 'sub', 'b.txt'), 'b')
const dst = join(mkdtempSync(join(tmpdir(), 'cpsync-repro-dst-')), 'out')
console.log(process.version, mode, 'source', src)
// On the abort the process dies inside cpSync, so the source directory is left behind.
if (mode === 'sync') cpSync(src, dst, { recursive: true })
else await cp(src, dst, { recursive: true })
rmSync(src, { recursive: true, force: true })
console.log('copied')
