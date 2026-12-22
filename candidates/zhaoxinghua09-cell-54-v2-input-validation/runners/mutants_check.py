#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mutants_check.py —— 变异体检查：把判定器故意改坏六种，用例必须能抓住

与 parity_check.py 的反例注入方向相反：
  反例注入 = 改坏**期望**，证明比对器不会假绿；
  变异体   = 改坏**实现**，证明用例本身有杀伤力（不会被一个宽松实现蒙过去）。

六个变异体各自对应一条职责，改法都是对判定器模块的局部替换，不改仓库里的正式代码：
  M1 重复名不再拒        -> _pairs 直接建 dict
  M2 时间戳形状不再审     -> ts_ok 恒真
  M3 十六进制不再审       -> hex_ok 恒真
  M4 scope 规范不再审     -> scope_reason 恒 None
  M5 成员清单过宽         -> MEMBERS 里塞进 `scope`、`nonce_`
  M6 只认 NFC 不判 NFD    -> scope_reason 去掉归一比较

判据：基线必须全过；每个变异体至少被杀掉 1 例。有变异体活着就判 FAIL ——
那说明对应用例只是“写了”，没有“守住”。
用法：python mutants_check.py [--vectors <path>] [--json]
"""
from __future__ import annotations
import argparse, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_module():
    spec = importlib.util.spec_from_file_location("v2v", os.path.join(HERE, "v2validate_check.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cases_of(path):
    return json.load(open(path, encoding="utf-8"))["cases"]


def run(v, cases):
    rows = [v.decide(c) for c in cases]
    return rows, all(r["ok"] for r in rows)


def scope_no_nfc(sc):
    if not isinstance(sc, list):
        return "SCOPE_NOT_ARRAY"
    prev = None
    seen = set()
    for s in sc:
        if not isinstance(s, str):
            return "SCOPE_NON_STRING"
        if s in seen:
            return "SCOPE_DUPLICATE"
        b = s.encode("utf-8")
        if prev is not None and b < prev:
            return "SCOPE_UNSORTED"
        prev = b
        seen.add(s)
    return None


MUTANTS = [
    ("M1-duplicate-accepted", lambda v: setattr(v, "_pairs", lambda pairs: dict(pairs), ))
    ,
    ("M2-timestamp-unchecked", lambda v: setattr(v, "ts_ok", lambda s: True)),
    ("M3-hex-unchecked", lambda v: setattr(v, "hex_ok", lambda s, n: True)),
    ("M4-scope-unchecked", lambda v: setattr(v, "scope_reason", lambda sc: None)),
    ("M5-members-too-wide", lambda v: setattr(v, "MEMBERS", v.MEMBERS + ["scope", "nonce_"])),
    ("M6-nfc-unchecked", lambda v: setattr(v, "scope_reason", scope_no_nfc)),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vectors")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    path = a.vectors or os.path.join(os.path.dirname(HERE), "out", "v2val_vectors.json")
    if not os.path.isfile(path):
        path = os.path.join(os.path.dirname(HERE), "vectors", "v2validate.json")
    cases = cases_of(path)

    base = load_module()
    _, ok = run(base, cases)
    res = {"baseline_pass": ok, "mutants": []}
    survivors = 0
    for name, patch in MUTANTS:
        v = load_module()
        patch(v)
        rows, allok = run(v, cases)
        killed = not allok
        first = next((r["id"] for r in rows if not r["ok"]), None)
        res["mutants"].append({"mutant": name, "killed": killed, "first_failure": first,
                               "pass": sum(1 for r in rows if r["ok"]), "total": len(rows)})
        if not killed:
            survivors += 1
    res["verdict"] = "PASS" if ok and survivors == 0 else "FAIL"
    res["survivors"] = survivors

    if a.json:
        print(json.dumps(res, ensure_ascii=False))
    else:
        print("baseline all-pass:", ok)
        for m in res["mutants"]:
            print(("killed  " if m["killed"] else "SURVIVED ") + m["mutant"].ljust(26)
                  + "pass=%d/%d" % (m["pass"], m["total"]) + ("  first fail=" + m["first_failure"] if m["first_failure"] else ""))
        print("VERDICT: %s (survivors=%d)" % (res["verdict"], survivors))
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
