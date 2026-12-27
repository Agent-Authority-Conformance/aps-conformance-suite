"""LU: limited-use credentials and revocation of a parent credential on OpenBao, one server and a three-node cluster."""
import json, os, random, sys, time, threading, http.client
from collections import Counter
from baolib import *
rows = []
def rec(cid, name, verdict, **k):
    rows.append(dict(id=cid, name=name, result=verdict, **k)); print(json.dumps(rows[-1]), flush=True)
def burst(fns):
    b = threading.Barrier(len(fns)); out = [None] * len(fns)
    def go(i):
        b.wait()
        try: out[i] = fns[i]()
        except Exception as e: out[i] = type(e).__name__
    ts = [threading.Thread(target=go, args=(i,)) for i in range(len(fns))]; [t.start() for t in ts]; [t.join() for t in ts]; return out
def setup(n, R):
    A = lambda *a, **k: ok(n.call(*a, token=R, **k))
    A("POST", "sys/mounts/kv", {"type": "kv", "options": {"version": "2"}}); time.sleep(1.5)
    A("PUT", "sys/policies/acl/writer", {"policy": 'path "kv/data/*" {capabilities=["create","update","read"]}\npath "auth/token/create" {capabilities=["update"]}'})
    return A
def mk(n, tok, **kw): return ok(n.call("POST", "auth/token/create", {"policies": ["writer"], "ttl": "1h", **kw}, token=tok))["auth"]["client_token"]
W = lambda n, p, t: (lambda: n.call("POST", f"kv/data/{p}", {"data": {"v": 1}}, token=t)[0])

root = os.environ.get("WORK", "/tmp/lab-run") + "/ul"; fresh(root); n = Node(root, "n1", 18300).start(); key, R = init(n); A = setup(n, R)
def restart(): n.start(); n.unseal(key); n.wait_active(); time.sleep(1)
def spread(limit, tokens, callers, pre):
    eff = Counter()
    for i in range(tokens):
        t = mk(n, R, num_uses=limit); burst([W(n, f"{pre}/{i}", t)] * callers); eff[versions(n, R, f"{pre}/{i}")] += 1
    return dict(eff)
e = spread(1, 100, 8, "u1"); rec("LU-01", "100 one-use tokens, 8 writes at once each", "AGREE" if set(e) == {1} else "DIFF", effects_per_token=e)
e = spread(0, 10, 8, "u0"); rec("LU-01c", "control, 10 tokens with no use limit, 8 writes at once each", "CONTROL OK" if min(e) > 1 else "CONTROL BROKEN", effects_per_token=e)
e = spread(5, 20, 20, "u5"); rec("LU-02", "20 five-use tokens, 20 writes at once each", "AGREE" if set(e) == {5} else "DIFF", effects_per_token=e)
e = Counter()
for i in range(5):
    t = mk(n, R, num_uses=1); a = W(n, f"k1/{i}", t)(); n.kill9(); restart(); b = W(n, f"k1/{i}", t)(); e[(a, b, versions(n, R, f"k1/{i}"))] += 1
rec("LU-03", "one use, SIGKILL after the answer, restart, use again", "AGREE" if set(e) == {(200, 403, 1)} else "DIFF", first_second_effects={str(k): v for k, v in e.items()})
t = mk(n, R, num_uses=3); a = [W(n, "k3", t)() for _ in range(2)]; n.kill9(); restart(); a += ["restart"] + [W(n, "k3", t)() for _ in range(4)]; v = versions(n, R, "k3")
rec("LU-04", "three uses, two spent, SIGKILL, restart, four more tries", "AGREE" if v == 3 else "DIFF", statuses=a, effects=v)
random.seed(7); e = Counter(); trials = []
for i in range(40):
    t = mk(n, R, num_uses=1); res = []
    def first():
        try: res.append(W(n, f"x/{i}", t)())
        except Exception as ex: res.append("no answer")
    th = threading.Thread(target=first); th.start(); time.sleep(random.uniform(0, .008)); n.kill9(); th.join(); restart()
    before = versions(n, R, f"x/{i}"); r = W(n, f"x/{i}", t)(); trials.append(dict(trial=i, first=str(res[0]), effects_before_retry=before, retry=r, effects_after_retry=versions(n, R, f"x/{i}"))); e[(str(res[0]), "effect" if before else "no effect", "retry " + str(r), versions(n, R, f"x/{i}"))] += 1
rec("LU-05", "one use, SIGKILL during the request, restart, retry once", "AGREE" if all(k[3] <= 1 for k in e) else "DIFF", outcomes={" / ".join(map(str, k)): v for k, v in e.items()}, trials=trials)
t = mk(n, R, num_uses=2); s, j, _ = n.call("POST", "auth/token/create", {"policies": ["writer"]}, token=t); rec("LU-06", "a limited-use token creates a child token", "AGREE" if s >= 400 else "DIFF", status=s, errors=j.get("errors"))
e = Counter()
for i in range(100):
    s, j, _ = n.call("POST", "sys/wrapping/wrap", {"v": i}, token=R, headers={"X-Vault-Wrap-TTL": "60"}); wt = j["wrap_info"]["token"]
    e[burst([lambda: n.call("POST", "sys/wrapping/unwrap", {}, token=wt)[0]] * 8).count(200)] += 1
rec("LU-07", "100 wrapped responses, 8 unwraps at once each", "AGREE" if set(e) == {1} else "DIFF", unwraps_answered_200=dict(e))
# withdrawing the right to delegate
A("PUT", "sys/policies/acl/delegator", {"policy": 'path "kv/data/*" {capabilities=["create","update"]}\npath "auth/token/create" {capabilities=["update"]}'})
d = mk(n, R, policies=["delegator", "writer2"]); A("PUT", "sys/policies/acl/writer2", {"policy": 'path "kv/data/dr/*" {capabilities=["create","update"]}'})
c = ok(n.call("POST", "auth/token/create", {"policies": ["writer2"]}, token=d))["auth"]["client_token"]; b4 = W(n, "dr/1", c)()
A("PUT", "sys/policies/acl/delegator", {"policy": 'path "kv/data/*" {capabilities=["create","update"]}'})
s2 = n.call("POST", "auth/token/create", {"policies": ["writer2"]}, token=d)[0]; own = W(n, "dr/own", d)(); time.sleep(2); af = W(n, "dr/1", c)()
rec("DR-B1", "parent loses the right to create tokens, keeps its own access", "OBSERVED", child_before=b4, new_child_after=s2, parent_own_write_after=own, existing_child_after=af)
n.kill9()

# three nodes
root = os.environ.get("WORK", "/tmp/lab-run") + "/cl"; fresh(root); N = [Node(root, f"n{i}", 18400 + 10 * i) for i in range(3)]; N[0].start(); key, R = init(N[0])
for m in N[1:]:
    m.start(); ok(m.call("POST", "sys/storage/raft/join", {"leader_api_addr": N[0].addr})); m.call("POST", "sys/unseal", {"key": key}); time.sleep(3)
A = setup(N[0], R); time.sleep(3)
print("health", [m.call("GET", "sys/health")[0] for m in N], [p["voter"] for p in ok(N[0].call("GET", "sys/storage/raft/configuration", token=R))["data"]["config"]["servers"]], flush=True)
e = Counter()
for i in range(60):
    t = mk(N[0], R, num_uses=1); time.sleep(.05); burst([W(N[k % 3], f"c1/{i}", t) for k in range(9)]); e[versions(N[0], R, f"c1/{i}")] += 1
rec("LU-08", "60 one-use tokens, 9 writes at once each across three nodes", "AGREE" if max(e) <= 1 else "DIFF", effects_per_token=dict(e))
ok(N[0].call("POST", "kv/data/pub", {"data": {"v": 1}}, token=R)); time.sleep(.5); e = Counter()
for i in range(60):
    t = mk(N[0], R, num_uses=1); time.sleep(.05); e[burst([(lambda m=N[k % 3]: m.call("GET", "kv/data/pub", token=t)[0]) for k in range(9)]).count(200)] += 1
rec("LU-09", "60 one-use tokens, 9 reads at once each across three nodes", "AGREE" if max(e) <= 1 else "DIFF", reads_answered_200=dict(e))
def tree():
    p = mk(N[0], R); c = mk(N[0], p); g = mk(N[0], c); b = ok(N[0].call("POST", "auth/token/create", {"policies": ["writer"], "type": "batch", "ttl": "1h"}, token=c))["auth"]["client_token"]; return p, c, g, b
RD = lambda m, t, h=None: m.call("GET", "kv/data/pub", token=t, headers=h)[0]
bad = Counter(); wr = 0
for i in range(40):
    p, c, g, b = tree(); time.sleep(.1); pre = [RD(m, x) for m in N for x in (c, g, b)]; assert set(pre) == {200}, pre
    ok(N[0].call("POST", "auth/token/revoke", {"token": p}, token=R))
    for nm, x in (("child", c), ("grandchild", g), ("batch grandchild", b)):
        s = RD(N[0], x); bad[(nm, s)] += 1; [W(m, f"rv/{i}", x)() for m in N]
    wr += versions(N[0], R, f"rv/{i}")
rec("AR-01", "40 trees, root revoked, descendants read at the active node and write at every node", "AGREE" if all(k[1] == 403 for k in bad) and wr == 0 else "DIFF", reads={f"{k[0]} {k[1]}": v for k, v in bad.items()}, writes_with_effect=wr)
p = mk(N[0], R); o = ok(N[0].call("POST", "auth/token/create-orphan", {"policies": ["writer"], "ttl": "1h"}, token=R))["auth"]["client_token"]; time.sleep(.1); ok(N[0].call("POST", "auth/token/revoke", {"token": p}, token=R))
rec("AR-01c", "control, an orphan token is not a descendant and survives", "CONTROL OK" if RD(N[0], o) == 200 else "CONTROL BROKEN")
bad = Counter(); hdr = 0
for i in range(100):
    p, c, g, b = tree(); time.sleep(.1); s, _, h = N[0].call("POST", "auth/token/revoke", {"token": p}, token=R); ix = h.get("X-Vault-Index"); hdr += bool(ix)
    for m in N[1:]:
        for nm, x in (("child", c), ("grandchild", g), ("batch grandchild", b)): bad[(nm, RD(m, x, {"X-Vault-Index": ix or "", "X-Vault-Inconsistent": "forward-active-node"}))] += 1
rec("AR-02", "100 trees, reads at a standby that carry the revocation's index", "AGREE" if all(k[1] == 403 for k in bad) else "DIFF", index_header_present=hdr, reads={f"{k[0]} {k[1]}": v for k, v in bad.items()})
stale = Counter(); worst = 0
for i in range(100):
    p, c, g, b = tree(); time.sleep(.1); ok(N[0].call("POST", "auth/token/revoke", {"token": p}, token=R)); t0 = time.time(); m = N[1 + i % 2]
    for nm, x in (("child", c), ("grandchild", g), ("batch grandchild", b)):
        k = 0
        while time.time() - t0 < 5:
            st = time.time() - t0
            if RD(m, x) != 200: break
            k += 1; worst = max(worst, st)
        stale[(nm, "stale" if k else "refused at once")] += 1
rec("AR-03", "100 trees, reads at a standby with no index", "OBSERVED", trees={" ".join(k): v for k, v in stale.items()}, latest_accepted_read_ms=round(worst * 1000, 1))
p, c, g, b = tree(); time.sleep(.3); ok(N[0].call("POST", "auth/token/revoke", {"token": p}, token=R)); N[0].kill9(); t0 = time.time()
while not any(m.call("GET", "sys/health")[0] == 200 for m in N[1:]): time.sleep(.1); assert time.time() - t0 < 60
L = next(m for m in N[1:] if m.call("GET", "sys/health")[0] == 200); time.sleep(1); st = [RD(L, x) for x in (c, g, b)]
rec("AR-04", "active node killed right after the revocation answered, descendants tried at the new active node", "AGREE" if set(st) == {403} else "DIFF", new_active=L.name, statuses=st)
for m in N[1:]: m.kill9()
json.dump(rows, open(sys.argv[1], "w"), indent=1); print(Counter(r["result"] for r in rows))
