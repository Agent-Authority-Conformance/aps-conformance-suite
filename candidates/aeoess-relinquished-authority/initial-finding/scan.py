"""Reads every APS delegation record stored as JSON in a checkout, rebuilds each chain from the parent links,
and reports where a later record exceeds the one before it. It changes nothing.
  python3 scan.py <checkout>"""
import collections, glob, json, os, sys
root = sys.argv[1]
KIND = "aps:authority-delegation:v1"
arrays, records = {}, {}
def walk(o):
    if isinstance(o, dict):
        if o.get("record_type") == KIND and isinstance(o.get("authority"), dict): records[json.dumps(o, sort_keys=True)] = o
        for x in o.values(): walk(x)
    elif isinstance(o, list):
        if len(o) >= 2 and all(isinstance(x, dict) and x.get("record_type") == KIND and isinstance(x.get("authority"), dict) for x in o):
            arrays[json.dumps(o, sort_keys=True)] = o
        for x in o: walk(x)
for f in sorted(glob.glob(os.path.join(root, "**", "*.json"), recursive=True)):
    if "node_modules" in f or "aeoess-relinquished-authority" in f: continue
    try: walk(json.load(open(f)))
    except (ValueError, UnicodeDecodeError): pass
def covered(p, g): return p == g or p == "*" or g.startswith(p + ":") or (p.endswith(":*") and g.startswith(p[:-1]))
def exceeds(p, c):
    a, b, out = p["authority"], c["authority"], []
    A = lambda o, *k: (o.get(k[0]) or {}).get(k[1])
    if any(not any(covered(x, g) for x in A(a, "scope", "grants") or []) for g in A(b, "scope", "grants") or []): out.append("scope")
    for f, k in (("reputation", "ceiling"),):
        if isinstance(A(a, f, k), int) and isinstance(A(b, f, k), int) and A(b, f, k) > A(a, f, k): out.append(f)
    order = ("tentative", "compensable", "irreversible"); x, y = A(a, "reversibility", "ceiling"), A(b, "reversibility", "ceiling")
    if x in order and y in order and order.index(y) > order.index(x): out.append("reversibility")
    if set(A(a, "values", "required") or []) - set(A(b, "values", "required") or []): out.append("values")
    if A(b, "time", "not_after") > A(a, "time", "not_after") or A(b, "time", "not_before") < A(a, "time", "not_before"): out.append("time")
    s, t = a.get("spend") or {}, b.get("spend") or {}
    if s.get("mode") == "bounded" and (t.get("mode") != "bounded" or any(int(t[k]) > int(s[k]) for k in ("per_action", "cumulative"))): out.append("spend")
    d, e = A(a, "depth", "remaining"), A(b, "depth", "remaining")
    if isinstance(d, int) and isinstance(e, int) and e >= d: out.append("depth")
    return out
print("chains stored as arrays:", len(arrays), dict(sorted(collections.Counter(map(len, arrays.values())).items())))
print("distinct records:", len(records))
by_id = collections.defaultdict(list)
for r in records.values():
    if r.get("delegation_id"): by_id[r["delegation_id"]].append(r)  # a root has no parent, so records without an id must not match it
def lines(r, seen=()):
    """Every chain that ends at this record, rebuilt through the parent links."""
    if r.get("delegation_id") in seen: return []
    parents = by_id.get(r["parent_delegation_id"], []) if r.get("parent_delegation_id") else []
    return [c + [r] for p in parents for c in lines(p, seen + (r.get("delegation_id"),))] or [[r]]
parents = {r.get("parent_delegation_id") for r in records.values()}
every = {json.dumps(c, sort_keys=True): c for r in records.values() for c in lines(r)}
ends = [c for c in every.values() if c[-1].get("delegation_id") not in parents]
print("chains rebuilt from parent links, ending at a record with no child:", len(ends), dict(sorted(collections.Counter(map(len, ends)).items())))
def show(chains):
    n, back = collections.Counter(), collections.Counter()
    for c in chains:
        for i in range(1, len(c)):
            for f in exceeds(c[i - 1], c[i]):
                n[(f"record {i + 1} of {len(c)}", f)] += 1
                # Given up earlier and taken back: over the record before it, but not over the first one.
                if i > 1 and f != "depth" and f not in exceeds(c[0], c[i]): back[(f"record {i + 1} of {len(c)}", f)] += 1
    for k, v in sorted(n.items()): print("  exceeds the record before it:", *k, "x", v)
    print("  given up earlier and taken back, except depth:", dict(back) or "none")
print("stored arrays"); show(arrays.values())
print("rebuilt chains"); show(every.values())
