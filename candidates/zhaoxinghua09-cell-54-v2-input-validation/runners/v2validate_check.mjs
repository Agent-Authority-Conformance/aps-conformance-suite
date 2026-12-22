#!/usr/bin/env node
// v2validate_check.mjs —— aps-action-ref-v2 对象的输入校验（Node 侧）
// 与 v2validate_check.py 不共享代码：重复名检测靠自写的文本扫描，整数安全靠
// 词法扫描，时间戳与十六进制靠字符分类，scope 规范靠 Unicode NFC 与 UTF-8 字节序。
// 六子句、判定次序与 Python 侧一致；ORDER 写在下方，改次序两侧必须同改。

import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const MEMBERS = ["agent_id", "action_type", "target", "payload_ref", "issued_at",
                 "nonce", "scope_required", "profile"];
const ORDER = ["DUPLICATE_MEMBER", "UNKNOWN_MEMBER", "NON_JSON_VALUE", "BAD_TIMESTAMP",
               "BAD_HEX", "SCOPE_NOT_CANONICAL"];

// 顶层成员名扫描：只用于发现重复名，不负责值解析
function topLevelDuplicateKeys(text) {
  let i = 0, depth = 0;
  const names = [];
  let cur = null, inStr = false, esc = false, capturing = false;
  while (i < text.length) {
    const ch = text[i];
    if (inStr) {
      if (esc) { esc = false; if (capturing) cur += ch; i++; continue; }
      if (ch === "\\") { esc = true; i++; continue; }
      if (ch === '"') {
        inStr = false;
        if (capturing) { capturing = false; names.push(depth === 1 ? cur : null); }
        i++; continue;
      }
      if (capturing) cur += ch;
      i++; continue;
    }
    if (ch === '"') {
      inStr = true;
      // 判断此串是否是成员名：深度 1 且下一个非空字符是冒号
      let j = i + 1;
      let probe = "";
      let e2 = false;
      while (j < text.length) {
        const c2 = text[j];
        if (e2) { probe += c2; e2 = false; j++; continue; }
        if (c2 === "\\") { e2 = true; j++; continue; }
        if (c2 === '"') break;
        probe += c2; j++;
      }
      let k = j + 1;
      while (k < text.length && /\s/.test(text[k])) k++;
      if (depth === 1 && text[k] === ":") { capturing = true; cur = probe; }
      i++; continue;
    }
    if (ch === "{") { depth++; i++; continue; }
    if (ch === "}") { depth--; i++; continue; }
    i++;
  }
  const seen = new Set();
  for (const n of names) {
    if (n === null) continue;
    if (seen.has(n)) return n;
    seen.add(n);
  }
  return null;
}

function unsafeInt(text) {
  // 词法扫描：找长度 >15 的整数字面量，超过 2^53-1 即拒
  const re = /-?[0-9]+/g;
  let m;
  while ((m = re.exec(text)) !== null) {
    const before = text[m.index - 1];
    const after = text[m.index + m[0].length];
    if (before && /[0-9.eE+\-]/.test(before)) continue;
    if (after && /[0-9.eE.+\-]/.test(after)) continue;
    const v = Number(m[0]);
    if (!Number.isSafeInteger(v)) return m[0];
  }
  return null;
}

function tsOk(s) {
  if (typeof s !== "string" || s.length !== 24) return false;
  if (s[4] !== "-" || s[7] !== "-" || s[10] !== "T" || s[13] !== ":" || s[16] !== ":" || s[19] !== ".") return false;
  if (s[23] !== "Z") return false;
  const digits = s.slice(0, 4) + s.slice(5, 7) + s.slice(8, 10) + s.slice(11, 13) + s.slice(14, 16) + s.slice(17, 19) + s.slice(20, 23);
  if (digits.length !== 17 || !/^[0-9]+$/.test(digits)) return false;
  return true;
}

function hexOk(s, n) {
  return typeof s === "string" && s.length === n && /^[0-9a-f]+$/.test(s);
}

function scopeReason(sc) {
  if (!Array.isArray(sc)) return "SCOPE_NOT_ARRAY";
  let prev = null;
  const seen = new Set();
  for (const s of sc) {
    if (typeof s !== "string") return "SCOPE_NON_STRING";
    if (s.normalize("NFC") !== s) return "SCOPE_NOT_NFC";
    if (seen.has(s)) return "SCOPE_DUPLICATE";
    const b = Buffer.from(s, "utf8");
    if (prev && Buffer.compare(b, prev) < 0) return "SCOPE_UNSORTED";
    prev = b;
    seen.add(s);
  }
  return null;
}

function decide(c) {
  const want = c.expect;
  const okOf = (got) => (got === "REJECT" ? want === "REJECT" : want === "ACCEPT");
  const out = (got, reasons) => ({ id: c.id, got, reasons, ok: okOf(got) });

  const dup = topLevelDuplicateKeys(c.input);
  if (dup) return out("REJECT", ["DUPLICATE_MEMBER"]);

  const big = unsafeInt(c.input);
  if (big) return out("REJECT", ["NON_JSON_VALUE"]);

  let obj;
  try { obj = JSON.parse(c.input); }
  catch { return out("REJECT", ["NOT_JSON"]); }
  if (obj === null || typeof obj !== "object" || Array.isArray(obj)) return out("REJECT", ["NOT_OBJECT"]);

  const keys = Object.keys(obj);
  const unknown = keys.filter((k) => !MEMBERS.includes(k));
  if (unknown.length) return out("REJECT", ["UNKNOWN_MEMBER " + unknown[0]]);

  const missing = MEMBERS.filter((m) => !keys.includes(m));
  if (missing.length) return out("REJECT", ["MISSING_MEMBER " + missing[0]]);

  if (!tsOk(obj.issued_at)) return out("REJECT", ["BAD_TIMESTAMP"]);
  if (!hexOk(obj.payload_ref, 64)) return out("REJECT", ["BAD_HEX payload_ref"]);
  if (!hexOk(obj.nonce, 32)) return out("REJECT", ["BAD_HEX nonce"]);

  const sr = scopeReason(obj.scope_required);
  if (sr) return out("REJECT", [sr]);

  return out("ACCEPT", ["WELL_FORMED_V2_OBJECT"]);
}

const here = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const jsonFlag = args.includes("--json");
let vp = null;
const vi = args.indexOf("--vectors");
if (vi >= 0) vp = args[vi + 1];
else {
  const pos = args.find((a) => !a.startsWith("--"));
  if (pos) vp = pos;
}
const cands = [vp, path.join(path.dirname(here), "out", "v2val_vectors.json"),
               path.join(path.dirname(here), "vectors", "v2validate.json")].filter(Boolean);
const file = cands.find((p) => fs.existsSync(p));
if (!file) { console.error("vectors not found"); process.exit(2); }

const cases = JSON.parse(fs.readFileSync(file, "utf8")).cases;
const rows = cases.map(decide);
const ok = rows.every((r) => r.ok);
if (jsonFlag) {
  console.log(JSON.stringify({ rows, verdict: ok ? "PASS" : "FAIL",
                               passed: rows.filter((r) => r.ok).length, total: rows.length }));
  process.exit(ok ? 0 : 1);
}
for (const r of rows) console.log((r.ok ? "ok   " : "FAIL ") + r.id.padEnd(34) + r.got.padEnd(8) + r.reasons.join(","));
console.log("TOTAL " + rows.length + "  pass=" + rows.filter((r) => r.ok).length + " fail=" + rows.filter((r) => !r.ok).length);
process.exit(ok ? 0 : 1);
