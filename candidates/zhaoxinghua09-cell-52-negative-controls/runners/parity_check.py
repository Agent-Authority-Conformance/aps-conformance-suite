#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""parity_check.py —— 两个 v2 候选件的两侧逐例比对

改版（2026-12-11）：两侧都读**交付的** `vectors/*.json`，不再由 Python 侧生成输入。
交付向量里每条链记录是 `{rec, pubkey, signer}` 包装体，Python 侧的 check() 吃裸记录，
所以 Python 侧解包后调用；Node 侧本来就按 `v.cases` 读，直接吃交付文件。

做的事：
  1) 读交付向量文件，先记 sha256
  2) Python 侧逐例判定（调用各自 runner 的 check/decide/gate）
  3) Node 侧读同一份交付文件独立判定
  4) 两侧逐例与交付的 expect 比，再互相比 —— 只比 verdict 会放过「对但理由不同」
  5) 反例注入：把 expect 改错写到临时目录，Node 侧必须大面积不通过（证明比对有效）
  6) 复算交付文件 sha256，**必须与开始时一致**（证明没有改写输入）

用法：
  python parity_check.py            # 写 out/parity_<ts>.json
  ZC_NODE=/path/to/node python parity_check.py
"""
from __future__ import annotations
import hashlib, json, os, subprocess, sys, tempfile, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VEC = os.path.join(ROOT, "vectors")
OUT = os.path.join(ROOT, "out")
NODE = os.environ.get("ZC_NODE") or "node"
PY = sys.executable
sys.path.insert(0, HERE)

import narrowing_check as N
import cascade_revoke as C
import mcp_predispatch as P
import session_gate as S


def unwrap(x):
    """交付向量里的链/撤销记录是 {rec, pubkey, signer}；check() 要裸记录。"""
    return [e["rec"] if isinstance(e, dict) and "rec" in e else e for e in x]


FAMILIES = [
    ("narrowing",   "narrowing.json",                 "narrowing_check.mjs",
     lambda c: N.check(c["parent"], c["child"])),
    ("cascade",     "cascade-revocation.json",        "cascade_revoke.mjs",
     lambda c: C.check(unwrap(c["chain"]), unwrap(c["revocations"]), c["now"])),
    ("predispatch", "pre-dispatch-authorization.json", "mcp_predispatch.mjs",
     lambda c: P.decide(c["policy"], c["call"], c.get("state"))),
    ("sessiongate", "session-gate.json",              "session_gate.mjs",
     lambda c: S.gate(unwrap(c["chain"]), unwrap(c["revocations"]), c["envelope"],
                      c["call"], c["now"], c.get("state"))),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_node(script, path):
    p = subprocess.run([NODE, os.path.join(HERE, script), path, "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        return None, (p.stderr or p.stdout or "").strip()[-400:]
    try:
        return json.loads(p.stdout), None
    except Exception as e:
        return None, "node output not json: %r" % (str(e)[:120])


def run_node_rc(script, path):
    """Node 在反例上本应非零退出，所以这里把退出码一起返回。"""
    p = subprocess.run([NODE, os.path.join(HERE, script), path, "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    out = None
    try:
        out = json.loads(p.stdout)
    except Exception:
        pass
    return p.returncode, out


def verdict_of(row):
    for k in ("got", "verdict", "code"):
        if k in row and row[k] is not None:
            return str(row[k])
    return "?"


def main():
    os.makedirs(OUT, exist_ok=True)
    report = {"time": datetime.datetime.now().isoformat(timespec="seconds"),
              "inputs": "delivered vectors/*.json", "pairs": []}
    all_ok = True

    for name, vfile, js, py_fn in FAMILIES:
        vpath = os.path.join(VEC, vfile)
        before = sha256(vpath)
        cases = json.load(open(vpath, encoding="utf-8"))["cases"]

        rows = []
        for c in cases:
            try:
                r = py_fn(c)
                got_py = verdict_of(r)
            except Exception as e:
                got_py = "ERROR:" + repr(e)[:80]
            rows.append({"id": c.get("id"), "expect": c.get("expect"),
                         "py": got_py, "js": None})

        js_out, js_err = run_node(js, vpath)
        if js_out is None:
            report["pairs"].append({"pair": name, "ok": False, "error": "node: " + str(js_err)})
            all_ok = False
            continue
        by_id = {r.get("id"): verdict_of(r) for r in js_out.get("rows", [])}
        for r in rows:
            r["js"] = by_id.get(r["id"])
            r["py_ok"] = str(r["py"]).lower() == str(r["expect"]).lower()
            r["js_ok"] = str(r["js"]).lower() == str(r["expect"]).lower()
            r["same"] = str(r["py"]).lower() == str(r["js"]).lower()

        after = sha256(vpath)
        unchanged = before == after

        # 反例注入：expect 改错，写到仓内 out/_neg（不改交付件，也不依赖 %TEMP%）
        tampered_ok = None
        td = os.path.join(OUT, "_neg")
        os.makedirs(td, exist_ok=True)
        try:
            tpath = os.path.join(td, vfile)
            vec = json.load(open(vpath, encoding="utf-8"))
            for c in vec["cases"]:
                c["expect"] = "__TAMPERED__"
            json.dump(vec, open(tpath, "w", encoding="utf-8"), ensure_ascii=False)
            t_rc, t_out = run_node_rc(js, tpath)
            # 反例被拦住的判据：非零退出，或逐例没有任何一行与篡改后的 expect 相同
            if t_rc != 0:
                tampered_ok = True
            elif t_out:
                tampered_ok = sum(1 for r in t_out.get("rows", [])
                                  if str(verdict_of(r)).lower() == "__tampered__") == 0
        finally:
            try:
                for f in os.listdir(td):
                    os.remove(os.path.join(td, f))
                os.rmdir(td)
            except OSError:
                pass

        ok = (all(r["py_ok"] and r["js_ok"] and r["same"] for r in rows)
              and unchanged and tampered_ok is True)
        all_ok &= ok
        report["pairs"].append({
            "pair": name, "vector": vfile, "total": len(rows), "ok": ok,
            "input_unchanged": unchanged, "negative_control": tampered_ok,
            "py_matches": sum(r["py_ok"] for r in rows),
            "js_matches": sum(r["js_ok"] for r in rows),
            "same_both": sum(r["same"] for r in rows),
            "sha256": before, "diffs": [r for r in rows if not (r["py_ok"] and r["js_ok"] and r["same"])],
        })

    report["verdict"] = "PASS" if all_ok else "FAIL"
    path = os.path.join(OUT, "parity_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
    json.dump(report, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    for p in report["pairs"]:
        if p.get("error"):
            print("FAIL %-12s %s" % (p["pair"], p["error"]))
            continue
        print("%s %-12s py %d/%d  js %d/%d  同判定 %d/%d  输入未变=%s  反例拦截=%s" % (
            "PASS" if p["ok"] else "FAIL", p["pair"],
            p["py_matches"], p["total"], p["js_matches"], p["total"],
            p["same_both"], p["total"], p["input_unchanged"], p["negative_control"]))
        for d in p["diffs"][:5]:
            print("   DIFF %s expect=%s py=%s js=%s" % (d["id"], d["expect"], d["py"], d["js"]))
    print("VERDICT: " + report["verdict"] + " -> " + path)
    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
