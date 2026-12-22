#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2validate_check.py —— aps-action-ref-v2 对象的输入校验（Python 侧）

对应草案 §4.1 一条要求（对方 `docs/ID-COVERAGE.md` 在 `b0bf645c` 记 **PARTIAL**，
其备注逐句写明“在 aps-action-ref-v2 对象上，六句都没有测试”）：

  REQ-4.1-3  A verifier MUST reject an object with an unknown or duplicate member,
             a non-I-JSON value, a non-canonical scope array, an invalid timestamp,
             or an invalid hexadecimal field.

六个子句在本件里各有一组用例，全部落在八成员的 v2 对象上（不是 draft-01 的
{agentId, actionType, scopeRequired, timestamp} 四字段形态）。

判定的先后顺序是本件的声明，不是草案的规定：重复名（解析层）→ 未知成员 →
非 I-JSON 整数 → 时间戳形状 → 十六进制字段 → scope 数组规范。顺序写死在文末的
`ORDER` 里，两侧实现都按它走；如果草案或参考实现另有次序，那是需要谈的分歧点，
不是这里偷偷改掉的细节。

本件不做签名、不算 action_ref、不判 profile —— 那些在别的族里。
用法：python v2validate_check.py [--vectors <path>] [--json]
"""
from __future__ import annotations
import argparse, json, os, sys, unicodedata
from collections import OrderedDict

ALIAS = "v2validate.json"
ORDER = ["DUPLICATE_MEMBER", "UNKNOWN_MEMBER", "NON_JSON_VALUE", "BAD_TIMESTAMP",
         "BAD_HEX", "SCOPE_NOT_CANONICAL"]

MEMBERS = ["agent_id", "action_type", "target", "payload_ref", "issued_at",
           "nonce", "scope_required", "profile"]
SHAPE = 'YYYY-MM-DDTHH:MM:SS.mmmZ'


class Duplicate(Exception):
    pass


def _pairs(pairs):
    seen = OrderedDict()
    for k, v in pairs:
        if k in seen:
            raise Duplicate(k)
        seen[k] = v
    return seen


def _int(s):
    v = int(s)
    if abs(v) > 2 ** 53 - 1:
        raise ValueError("NON_JSON_VALUE:%s" % s)
    return v


def ts_ok(s):
    if not isinstance(s, str):
        return False
    if len(s) != len("2026-01-01T00:00:00.000Z"):
        return False
    if not (s[4] == "-" and s[7] == "-" and s[10] == "T" and s[13] == ":" and s[16] == ":" and s[19] == "."):
        return False
    if not s.endswith("Z"):
        return False
    digits = s[0:4] + s[5:7] + s[8:10] + s[11:13] + s[14:16] + s[17:19] + s[20:23]
    if not (digits.isdigit() and len(digits) == 17):
        return False
    frac = s[20:23]
    if not frac.isdigit():
        return False
    return True


def hex_ok(s, n):
    if not isinstance(s, str) or len(s) != n:
        return False
    return all(c in "0123456789abcdef" for c in s)


def scope_reason(sc):
    if not isinstance(sc, list):
        return "SCOPE_NOT_ARRAY"
    prev = None
    seen = set()
    for s in sc:
        if not isinstance(s, str):
            return "SCOPE_NON_STRING"
        if unicodedata.normalize("NFC", s) != s:
            return "SCOPE_NOT_NFC"
        if s in seen:
            return "SCOPE_DUPLICATE"
        b = s.encode("utf-8")
        if prev is not None and b < prev:
            return "SCOPE_UNSORTED"
        prev = b
        seen.add(s)
    return None


def decide(case):
    want = case["expect"]
    reasons = []
    try:
        obj = json.loads(case["input"], object_pairs_hook=_pairs, parse_int=_int)
    except Duplicate:
        return {"id": case["id"], "got": "REJECT", "reasons": ["DUPLICATE_MEMBER"], "ok": want == "REJECT"}
    except json.JSONDecodeError:
        return {"id": case["id"], "got": "REJECT", "reasons": ["NOT_JSON"], "ok": want == "REJECT"}
    except ValueError as e:
        return {"id": case["id"], "got": "REJECT", "reasons": [str(e).split(":")[0]], "ok": want == "REJECT"}

    if not isinstance(obj, dict):
        return {"id": case["id"], "got": "REJECT", "reasons": ["NOT_OBJECT"], "ok": want == "REJECT"}

    unknown = [k for k in obj.keys() if k not in MEMBERS]
    if unknown:
        return {"id": case["id"], "got": "REJECT", "reasons": ["UNKNOWN_MEMBER " + unknown[0]], "ok": want == "REJECT"}

    missing = [m for m in MEMBERS if m not in obj]
    if missing:
        return {"id": case["id"], "got": "REJECT", "reasons": ["MISSING_MEMBER " + missing[0]], "ok": want == "REJECT"}

    if not ts_ok(obj["issued_at"]):
        return {"id": case["id"], "got": "REJECT", "reasons": ["BAD_TIMESTAMP"], "ok": want == "REJECT"}

    if not hex_ok(obj["payload_ref"], 64):
        return {"id": case["id"], "got": "REJECT", "reasons": ["BAD_HEX payload_ref"], "ok": want == "REJECT"}
    if not hex_ok(obj["nonce"], 32):
        return {"id": case["id"], "got": "REJECT", "reasons": ["BAD_HEX nonce"], "ok": want == "REJECT"}

    sr = scope_reason(obj["scope_required"])
    if sr:
        return {"id": case["id"], "got": "REJECT", "reasons": [sr], "ok": want == "REJECT"}

    return {"id": case["id"], "got": "ACCEPT", "reasons": ["WELL_FORMED_V2_OBJECT"], "ok": want == "ACCEPT"}


def resolve(a):
    here = os.path.dirname(os.path.abspath(__file__))
    cand = [a.vectors] if a.vectors else []
    cand += [os.path.join(os.path.dirname(here), "out", "v2val_vectors.json"),
             os.path.join(os.path.dirname(here), "vectors", ALIAS)]
    return next(p for p in cand if p and os.path.isfile(p))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vectors")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    cases = json.load(open(resolve(a), encoding="utf-8"))["cases"]
    rows = [decide(c) for c in cases]
    ok = all(r["ok"] for r in rows)
    if a.json:
        print(json.dumps({"rows": rows, "verdict": "PASS" if ok else "FAIL",
                          "passed": sum(1 for r in rows if r["ok"]), "total": len(rows)}, ensure_ascii=False))
        return 0 if ok else 1
    for r in rows:
        print(("ok   " if r["ok"] else "FAIL ") + r["id"].ljust(34) + r["got"].ljust(8) + ",".join(r["reasons"]))
    print("TOTAL %d  pass=%d fail=%d" % (len(rows), sum(1 for r in rows if r["ok"]),
                                        sum(1 for r in rows if not r["ok"])))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
