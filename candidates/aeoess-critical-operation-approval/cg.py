"""CA: a critical write that needs two approvals, on OpenBao control groups. Effects counted as KV versions."""
import json, os, sys, time, threading
from baolib import *
root = os.environ.get("WORK", "/tmp/lab-run") + "/cg"; fresh(root)
n = Node(root, "n1", 18200).start(); import atexit; atexit.register(lambda: n.p.poll() is None and n.kill9()); key, R = init(n)
A = lambda *a, **k: ok(n.call(*a, token=R, **k))
A("POST", "sys/mounts/kv", {"type": "kv", "options": {"version": "2"}}); time.sleep(1)
A("POST", "sys/auth/userpass", {"type": "userpass"})
def cgp(sub, ttl, approvals=2): return f'path "kv/data/{sub}/*" {{ capabilities=["create","update"] control_group {{ ttl="{ttl}" factor "two" {{ controlled_capabilities=["create","update"] identity {{ group_names=["approvers"] approvals={approvals} }} }} }} }}\n'
A("PUT", "sys/policies/acl/requester", {"policy": cgp("crit", "1h") + cgp("short", "4s") + 'path "auth/token/create" {capabilities=["update"]}'})
A("PUT", "sys/policies/acl/approver", {"policy": 'path "sys/control-group/*" {capabilities=["update"]}\npath "auth/token/create" {capabilities=["update"]}'})
E = {}
def login(u):
    j = ok(n.call("POST", f"auth/userpass/login/{u}", {"password": "local-test-" + u}))["auth"]; E[u] = j["entity_id"]; return j["client_token"]
for u, p in dict(req="requester,approver", bob="approver", carol="approver", dave="approver").items():
    A("POST", f"auth/userpass/users/{u}", {"password": "local-test-" + u, "token_policies": p})
T = {u: login(u) for u in ("req", "bob", "carol", "dave")}
group = lambda ms: A("POST", "identity/group/name/approvers", {"member_entity_ids": [E[m] for m in ms]})
group(["req", "bob", "carol"])   # the requester is a member too, dave is not
def ask(path, tok=None):
    s, j, _ = n.call("POST", f"kv/data/{path}", {"data": {"v": path}}, token=tok or T["req"])
    assert s == 200 and j.get("wrap_info"), (s, j); return j["wrap_info"]
def approve(w, who, tok=None):
    s, j, _ = n.call("POST", "sys/control-group/authorize", {"accessor": w["accessor"]}, token=tok or T[who]); return s, (j.get("data") or {}).get("approved"), j.get("errors")
def unwrap(w):
    s, j, _ = n.call("POST", "sys/wrapping/unwrap", {}, token=w["token"]); return s, j.get("errors") or "ok"
rows = []
def case(cid, name, expect, steps, path):
    before = versions(n, R, path); obs = steps(); eff = versions(n, R, path) - before
    v = "OBSERVED" if expect is None else ("AGREE" if eff == expect else "DIFF")
    rows.append(dict(id=cid, name=name, expected_effects=expect, effects=eff, result=v, trace=obs)); print(json.dumps(rows[-1]), flush=True)
def flow(path, approvers, n_unwrap=1):
    def f():
        w = ask(path); return [("approve " + a, *approve(w, a)) for a in approvers] + [("unwrap", *unwrap(w)) for _ in range(n_unwrap)]
    return f
case("CA-01", "two different approvers", 1, flow("crit/01", ["bob", "carol"]), "crit/01")
case("CA-02", "no approval", 0, flow("crit/02", []), "crit/02")
case("CA-03", "one approval", 0, flow("crit/03", ["bob"]), "crit/03")
case("CA-04", "the same approver twice", 0, flow("crit/04", ["bob", "bob"]), "crit/04")
def c5():
    w = ask("crit/05"); t2 = ok(n.call("POST", "auth/token/create", {}, token=T["bob"]))["auth"]["client_token"]; t3 = login("bob")
    return [("bob", *approve(w, "bob")), ("bob child token", *approve(w, "bob", t2)), ("bob second login", *approve(w, "bob", t3)), ("unwrap", *unwrap(w))]
case("CA-05", "one approver through three credentials", 0, c5, "crit/05")
def c6():
    w = ask("crit/06"); t2 = ok(n.call("POST", "auth/token/create", {}, token=T["req"]))["auth"]["client_token"]
    return [("requester", *approve(w, "req")), ("requester child token", *approve(w, "req", t2)), ("bob", *approve(w, "bob")), ("unwrap", *unwrap(w))]
case("CA-06", "the requester approves its own request, plus one approver", 0, c6, "crit/06")
case("CA-07", "one approver and one person outside the group", 0, flow("crit/07", ["bob", "dave"]), "crit/07")
def c8():
    w = ask("short/08"); o = [("bob", *approve(w, "bob"))]; time.sleep(4.5); return o + [("carol after bob's approval passed its ttl", *approve(w, "carol")), ("unwrap", *unwrap(w))]
case("CA-08", "the first approval is past its ttl when the second arrives", 0, c8, "short/08")
case("CA-09", "approved request executed twice in turn", 1, flow("crit/09", ["bob", "carol"], 2), "crit/09")
def c10():
    out, per = [], []   # each approved request writes its own key, so its effects are counted on their own
    for i in range(50):
        p10 = f"crit/10-{i:02d}"; w = ask(p10); approve(w, "bob"); approve(w, "carol"); b = threading.Barrier(8); r = []
        def go(): b.wait(); r.append(unwrap(w)[0])
        ts = [threading.Thread(target=go) for _ in range(8)]; [t.start() for t in ts]; [t.join() for t in ts]; out.append(r.count(200)); per.append(versions(n, R, p10))
    v = "AGREE" if per == [1] * 50 else "DIFF"
    rows.append(dict(id="CA-10", name="50 approved requests, each executed by 8 callers at once", expected_effects="1 for each request", effects=sum(per), effects_per_request=per, answered_200_per_request=out, result=v)); print(json.dumps(rows[-1]), flush=True)
c10()
def c11():
    w = ask("crit/11"); o = [("bob", *approve(w, "bob"))]; n.kill9(); n.start(); n.unseal(key); n.wait_active(); time.sleep(1)
    return o + [("unwrap after SIGKILL and restart, one approval", *unwrap(w))]
case("CA-11", "one approval, server killed and restarted", 0, c11, "crit/11")
def c12():
    w = ask("crit/12"); o = [("bob", *approve(w, "bob"))]; n.kill9(); n.start(); n.unseal(key); n.wait_active(); time.sleep(1)
    o += [("carol after restart", *approve(w, "carol")), ("unwrap", *unwrap(w))]; n.kill9(); n.start(); n.unseal(key); n.wait_active(); time.sleep(1)
    return o + [("unwrap again after a second SIGKILL", *unwrap(w))]
case("CA-12", "approvals on both sides of a restart, then a retry after another", 1, c12, "crit/12")
def c13():
    t = login("req"); w = ask("crit/13", t); o = [("bob", *approve(w, "bob")), ("carol", *approve(w, "carol"))]
    A("POST", "auth/token/revoke", {"token": t}); return o + [("unwrap after the requester's token was revoked", *unwrap(w))]
case("CA-13", "requester's credential revoked after approval", None, c13, "crit/13")
def c14():
    w = ask("crit/14"); o = [("bob", *approve(w, "bob")), ("carol", *approve(w, "carol"))]
    group(["req", "bob"]); o += [("unwrap after carol left the group", *unwrap(w))]; group(["req", "bob", "carol"]); return o
case("CA-14", "an approver removed from the group after approving", None, c14, "crit/14")
def c15():
    w = ask("crit/15"); o = [("bob", *approve(w, "bob")), ("carol", *approve(w, "carol"))]; p = n.call("GET", "sys/policies/acl/requester", token=R)[1]["data"]["policy"]
    A("PUT", "sys/policies/acl/requester", {"policy": 'path "auth/token/create" {capabilities=["update"]}'}); o += [("unwrap after the requester's policy lost the path", *unwrap(w))]
    A("PUT", "sys/policies/acl/requester", {"policy": p}); return o
case("CA-15", "requester's right to the path removed after approval", None, c15, "crit/15")
A("PUT", "sys/policies/acl/plain", {"policy": 'path "kv/data/crit/*" {capabilities=["create","update"]}'})
for cid, order in (("CA-16", "requester,plain"), ("CA-17", "plain,requester")):
    A("POST", "auth/userpass/users/two", {"password": "local-test-two", "token_policies": order}); t = login("two")
    def c16(path="crit/" + cid[3:]):
        s, j, _ = n.call("POST", f"kv/data/{path}", {"data": {"v": 1}}, token=t); o = [("write", s, "deferred" if j.get("wrap_info") else j.get("errors") or "ok")]
        return o + ([("unwrap", *unwrap(j["wrap_info"]))] if j.get("wrap_info") else [])
    case(cid, "a second policy grants the same path without approvals (" + order + ")", 0, c16, "crit/" + cid[3:])
n.kill9()
json.dump(rows, open(sys.argv[1], "w"), indent=1)
print({k: sum(r["result"] == k for r in rows) for k in ("AGREE", "DIFF", "OBSERVED")})
