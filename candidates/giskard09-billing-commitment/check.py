"""Runner for the giskard09-billing-commitment candidate.

  python3 -I check.py [vectors.json]
  python3 -I check.py --mutants [vectors.json]

Standard library only. Recomputes action_ref for every billed line and every
outcome from vectors.json, compares them with the expected values, and checks
that the positive control (BC-00) and the known blind spot (BC-03) get the same
answer apart from the identifier. Exits 0 when everything matches, 1 otherwise.

With --mutants it also runs two single-rule changes to the check and reports
which cases catch each one. It exits 1 if a mutant is caught by no case.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

FIELDS = ("action_type", "agent_id", "scope", "timestamp")
_PRINTABLE_ASCII = re.compile(r"^[\x20-\x7e]*\Z")
_TIMESTAMP = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z\Z")


def action_ref(fields: dict, drop: tuple = ()) -> str:
    """SHA-256 of the RFC 8785 JCS form of the four-field object.

    Limited to printable ASCII string values with no backslash or quote, where
    JCS is sorted keys, no whitespace and no escaping, so this short form is
    exact. Anything else is refused rather than hashed.
    """
    if set(fields) != set(FIELDS):
        raise ValueError(f"preimage members must be exactly {FIELDS}")
    for k in FIELDS:
        v = fields[k]
        if not isinstance(v, str) or not _PRINTABLE_ASCII.match(v) or '"' in v or "\\" in v:
            raise ValueError(f"{k}: outside what this runner canonicalizes")
    if not _TIMESTAMP.match(fields["timestamp"]):
        raise ValueError("timestamp: not RFC 3339 UTC with 3-digit milliseconds")
    body = ",".join(f'"{k}":"{fields[k]}"' for k in FIELDS if k not in drop)
    return hashlib.sha256(("{" + body + "}").encode("ascii")).hexdigest()


def check_line(fields: dict, log: list, issued_at: str, mutant: str | None = None) -> dict:
    drop = ("timestamp",) if mutant == "timestamp_not_in_preimage" else ()
    ref = action_ref(fields, drop)
    times = sorted(e["committed_at"] for e in log if e["action_ref"] == ref)
    if mutant == "commit_time_not_compared":
        precedes = bool(times)
    else:
        precedes = bool(times) and times[0] < issued_at
    return {
        "action_ref": ref,
        "outcome": "COMMITMENT_PRECEDES_BILL" if precedes else "NO_PRIOR_COMMITMENT",
        "committed_at": times[0] if times else None,
    }


def run(v: dict, mutant: str | None = None) -> tuple[dict, list]:
    log = v["commitment_log"]
    if mutant == "timestamp_not_in_preimage":
        # A deployment where both sides leave the timestamp out: each log
        # entry is replaced by the ref of the same line without it. The line
        # behind each entry is found by its full ref among the cases.
        by_ref = {c["expected_action_ref"]: c["fields"] for c in v["cases"]}
        log = [dict(e, action_ref=action_ref(by_ref[e["action_ref"]], ("timestamp",))) for e in log]
    results, failed = {}, []
    for c in v["cases"]:
        r = check_line(c["fields"], log, v["bill_issued_at"], mutant)
        results[c["id"]] = r
        if mutant is None and r["action_ref"] != c["expected_action_ref"]:
            failed.append(c["id"])
        elif r["outcome"] != c["expected_outcome"]:
            failed.append(c["id"])
    a, b = v["indistinguishable"]["cases"]
    shape = lambda r: {k: x for k, x in r.items() if k not in ("action_ref", "committed_at")}  # noqa: E731
    if shape(results[a]) != shape(results[b]):
        failed.append(f"{a}~{b}")
    return results, failed


MUTANTS = {
    "commit_time_not_compared": "any commitment counts, however late",
    "timestamp_not_in_preimage": "timestamp left out of the recomputed preimage",
}


def main(argv: list) -> int:
    mutants = "--mutants" in argv
    rest = [a for a in argv if a != "--mutants"]
    path = pathlib.Path(rest[0]) if rest else pathlib.Path(__file__).with_name("vectors.json")
    v = json.loads(path.read_text(encoding="utf-8"))

    results, failed = run(v)
    for c in v["cases"]:
        r = results[c["id"]]
        ok = c["id"] not in failed
        print(f"{'OK  ' if ok else 'FAIL'} {c['id']} {r['outcome']:26} {r['action_ref'][:16]}  ({c['role']})")
    a, b = v["indistinguishable"]["cases"]
    pair_ok = f"{a}~{b}" not in failed
    print(f"{'OK  ' if pair_ok else 'FAIL'} {a} and {b} get the same answer apart from the identifier")
    status = 0 if not failed else 1
    print(f"{len(v['cases']) - len([f for f in failed if '~' not in f])}/{len(v['cases'])} cases match, pair {'holds' if pair_ok else 'broken'}")

    if mutants:
        for name, what in MUTANTS.items():
            _, caught = run(v, name)
            print(f"mutant {name} ({what}): caught by {', '.join(caught) if caught else 'NOTHING'}")
            if not caught:
                status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
