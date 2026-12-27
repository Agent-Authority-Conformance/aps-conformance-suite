"""DR: a party loses the right to delegate and keeps its own access. NATS account signing keys, three real servers."""
import asyncio, base64, hashlib, json, os, shutil, signal, subprocess, sys, time
from collections import Counter
import nacl.signing, nkeys, nats
SRV = os.environ["NATS"]; ROOT = os.environ.get("WORK", "/tmp/lab-run") + "/dr"; shutil.rmtree(ROOT, ignore_errors=True); os.makedirs(ROOT)
class K:                                   # a test key generated for this run only
    def __init__(s, p):
        raw = os.urandom(32); s.seed = nkeys.encode_seed(raw, p); s.kp = nkeys.from_seed(bytearray(s.seed)); s.pub = s.kp.public_key.decode()
O, SYS, SYSU = K(nkeys.PREFIX_BYTE_OPERATOR), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_USER)
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
def tok(iss, sub, name, body, iat=None):
    c = {"iat": iat or int(time.time()), "iss": iss.pub, "name": name, "sub": sub, "nats": {**body, "version": 2}}
    c["jti"] = base64.b32encode(hashlib.new("sha512_256", json.dumps(c).encode()).digest()).decode().rstrip("=")
    h = b64(b'{"typ":"JWT","alg":"ed25519-nkey"}') + "." + b64(json.dumps(c, separators=(",", ":")).encode())
    return h + "." + b64(iss.kp.sign(h.encode()))
LIM = dict(subs=-1, data=-1, payload=-1)
def acct(a, name, keys=(), tags=()): return tok(O, a.pub, name, {"type": "account", "signing_keys": list(keys), "tags": list(tags), "default_permissions": {"pub": {}, "sub": {}},
    "limits": {**LIM, "imports": -1, "exports": -1, "wildcards": True, "conn": -1, "leaf": -1}})
def user(iss, u, a, scoped=False, iat=None): return tok(iss, u.pub, "u", {"type": "user", "pub": {}, "sub": {}, **({} if scoped else LIM), **({"issuer_account": a.pub} if iss is not a else {})}, iat)
def scope(k, allow): return {"kind": "user_scope", "key": k.pub, "role": "r", "template": {"pub": {"allow": allow}, "sub": {}, **LIM}}
ojwt, sysjwt = tok(O, O.pub, "op", {"type": "operator", "system_account": SYS.pub}), acct(SYS, "SYS")
class S:
    def __init__(s, i):
        s.i, s.port, s.d = i, 18500 + i, f"{ROOT}/s{i}"; os.makedirs(s.d)
        open(s.d + "/c", "w").write(f'''port: {s.port}\nserver_name: s{i}\noperator: {ojwt}\nsystem_account: {SYS.pub}
resolver {{ type: full, dir: "{s.d}/jwt", interval: "2s" }}\nresolver_preload {{ {SYS.pub}: {sysjwt} }}
cluster {{ name: c, listen: "127.0.0.1:{18600+i}", routes: [{", ".join(f'"nats://127.0.0.1:{18600+j}"' for j in range(3))}] }}\n''')
    def start(s): s.p = subprocess.Popen([SRV, "-c", s.d + "/c", "-l", s.d + "/log"]); return s
    def kill(s): s.p.send_signal(signal.SIGKILL); s.p.wait()
N = [S(i) for i in range(3)]
async def conn(s, jwt, k, tries=1, **kw):
    err = []
    async def e(x): err.append(str(x))
    for t in range(tries):
        try:
            nc = await nats.connect(f"nats://127.0.0.1:{s.port}", user_jwt_cb=lambda: bytearray(jwt.encode()), signature_cb=lambda n: base64.b64encode(k.kp.sign(n.encode())),
                allow_reconnect=False, connect_timeout=3, error_cb=e, **kw); nc.errs = err; return nc
        except Exception as x: last = str(x) or type(x).__name__; await asyncio.sleep(.25 if tries > 1 else 0)
    return last
isc = lambda x: not isinstance(x, str)
async def push(jwt, s=None, want=3):
    nc = await conn(s or N[0], SYSJ, SYSU, tries=40); box = nc.new_inbox(); got = []; sub = await nc.subscribe(box); await nc.publish("$SYS.REQ.CLAIMS.UPDATE", jwt.encode(), reply=box); await nc.flush(); t = []
    try:
        while len(got) < want: got.append(json.loads((await sub.next_msg(timeout=3)).data)); t.append(time.time())
    except Exception: pass
    await nc.close(); assert got and all("error" not in g for g in got), got; return t
SYSJ = user(SYS, SYSU, SYS); rows = []
def rec(cid, name, v, **k): rows.append(dict(id=cid, name=name, result=v, **k)); print(json.dumps(rows[-1]), flush=True)
async def once(s, jwt, k, sub, seen, subj="orders.write"):
    """Open a new connection, publish one message, report whether it was delivered."""
    c = await conn(s, jwt, k); 
    if not isc(c): return "refused at connect"
    m = os.urandom(6).hex(); 
    try: await c.publish(subj, m.encode()); await c.flush()
    except Exception: pass
    await asyncio.sleep(.25); await c.close(); return "delivered" if m in seen else "not delivered " + "; ".join(c.errs)[:80]
async def main():
    [s.start() for s in N]; BOUND = 1.0
    async def round_(change, live=True):
        """One fresh account. D has its own credential from key SK0 and may issue users with SK1. U is issued by SK1."""
        a, sk0, sk1, d, u, w = K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), *[K(nkeys.PREFIX_BYTE_USER) for _ in range(3)]
        await push(acct(a, "A", [sk0.pub, sk1.pub])); dj, uj, wj = user(sk0, d, a), user(sk1, u, a), user(a, w, a); seen = {}
        wc = await conn(N[0], wj, w); assert isc(wc), wc
        async def cb(m): seen[m.data.decode()] = time.time()
        await wc.subscribe("orders.>", cb=cb); await wc.flush(); await asyncio.sleep(.1)
        lv = [await conn(s, uj, u) for s in N]; assert all(map(isc, lv)), lv; stop = False; sent = {}
        async def loop(i, c):
            q = 0
            while not stop and not c.is_closed:
                m = f"live-{i}-{q}"; q += 1; sent[m] = time.time()
                try: await c.publish("orders.write", m.encode()); await c.flush(1)
                except Exception: break
                await asyncio.sleep(.002)
        ts = [asyncio.create_task(loop(i, c)) for i, c in enumerate(lv)]; await asyncio.sleep(.3); before = len(seen)
        ack = await push(acct(a, "A", *change(sk0, sk1))); t0 = ack[-1]; await asyncio.sleep(BOUND + .7); stop = True; await asyncio.gather(*ts)
        late = [seen[m] - t0 for m in seen if m.startswith("live") and sent[m] > t0]
        return dict(a=a, sk0=sk0, sk1=sk1, d=d, u=u, dj=dj, uj=uj, seen=seen, wc=wc, before=before, acks=len(ack), last=max(late, default=0), after_bound=sum(x > BOUND for x in late), closed=[c.is_closed for c in lv], lv=lv)
    async def done(r): [await c.close() for c in r["lv"]]; await r["wc"].close()
    remove = lambda k0, k1: ([k0.pub],); same = lambda k0, k1: ([k0.pub, k1.pub], ["changed"])
    R = 20; rs = [await round_(remove) for _ in range(R)]; ok1 = all(r["before"] > 0 for r in rs)
    rec("DR-01", "before the withdrawal, the derived user publishes", "AGREE" if ok1 else "DIFF", rounds=R, delivered_min=min(r["before"] for r in rs))
    rec("DR-02", "live connections of the derived user on three servers when the issuing key is removed", "AGREE" if not any(r["after_bound"] for r in rs) and all(all(r["closed"]) for r in rs) else "DIFF",
        rounds=R, server_acks=sorted({r["acks"] for r in rs}), delivered_more_than_1s_after_last_ack=sum(r["after_bound"] for r in rs), latest_delivery_after_last_ack_ms=round(1000 * max(r["last"] for r in rs), 1), connections_closed=sum(sum(r["closed"]) for r in rs), limit_s=BOUND, limit_source="submitter's test criterion, not a NATS guarantee")
    c = Counter(); own = Counter(); new = Counter(); old = Counter()
    for r in rs:
        nu = K(nkeys.PREFIX_BYTE_USER)
        for s in N:
            c[await once(s, r["uj"], r["u"], r["wc"], r["seen"])] += 1; own[await once(s, r["dj"], r["d"], r["wc"], r["seen"])] += 1
        new[await once(N[1], user(r["sk1"], nu, r["a"]), nu, r["wc"], r["seen"])] += 1; old[await once(N[1], user(r["sk1"], nu, r["a"], iat=int(time.time()) - 3600), nu, r["wc"], r["seen"])] += 1
    A = lambda cnt, w: "AGREE" if set(cnt) == {w} else "DIFF"
    rec("DR-03", "the derived credential on a new connection, each server", A(c, "refused at connect"), outcomes=dict(c))
    rec("DR-04", "the former issuer's own credential, each server", A(own, "delivered"), outcomes=dict(own))
    rec("DR-05", "a user issued after the withdrawal", A(new, "refused at connect"), outcomes=dict(new))
    rec("DR-06", "a user issued after the withdrawal with an earlier issue time", A(old, "refused at connect"), outcomes=dict(old))
    r = rs[0]; await push(acct(r["a"], "A", [r["sk0"].pub, r["sk1"].pub])); await asyncio.sleep(.5); back = await once(N[0], r["uj"], r["u"], r["wc"], r["seen"])
    rec("DR-07", "the same key is listed again, old derived credential", "OBSERVED", outcome=back)
    for r in rs: await done(r)
    r = await round_(same); rec("DR-02c", "control, an account update that keeps the key", "CONTROL OK" if r["after_bound"] and not any(r["closed"]) else "CONTROL BROKEN", delivered_after_bound=r["after_bound"], connections_closed=sum(r["closed"])); await done(r)
    # narrowing the template of a scoped key
    a, sk, u, w = K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_USER), K(nkeys.PREFIX_BYTE_USER); await push(acct(a, "B", [scope(sk, ["orders.>"])])); uj = user(sk, u, a, scoped=True); seen = {}
    wc = await conn(N[0], user(a, w, a), w)
    async def cb(m): seen[m.data.decode()] = 1
    await wc.subscribe("orders.>", cb=cb); await wc.flush(); b = [await once(s, uj, u, wc, seen) for s in N]; live = [await conn(s, uj, u) for s in N]
    await push(acct(a, "B", [scope(sk, ["orders.read.>"])])); await asyncio.sleep(BOUND)
    for i, x in enumerate(live):
        try: await x.publish("orders.write", f"L{i}".encode()); await x.flush(1)
        except Exception: pass
    await asyncio.sleep(.3); lv = sum(f"L{i}" in seen for i in range(3)); wr = [await once(s, uj, u, wc, seen) for s in N]; rd = [await once(s, uj, u, wc, seen, "orders.read.x") for s in N]
    rec("DR-08", "the issuing key's permission template is narrowed, derived credential unchanged", "AGREE" if b == ["delivered"] * 3 and lv == 0 and "delivered" not in wr and rd == ["delivered"] * 3 else "DIFF", write_before=b, live_writes_after=lv, live_closed=[x.is_closed for x in live], new_connection_write=wr, new_connection_read=rd, limit_s=BOUND, limit_source="submitter's test criterion, not a NATS guarantee")
    await wc.close()
    # restart after the acknowledgement
    r = await round_(remove); await done(r)
    a, sk0, sk1, u = K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_USER); uj, dj = user(sk1, u, a), user(sk0, u, a)
    await push(acct(a, "C", [sk0.pub, sk1.pub])); x = await conn(N[2], uj, u); assert isc(x); await x.close(); await asyncio.sleep(1.1)
    await push(acct(a, "C", [sk0.pub])); [s.kill() for s in N]; [s.start() for s in N]; await asyncio.sleep(1); o = []
    for s in N: x = await conn(s, dj, u, tries=20); g = isc(x); g and await x.close(); y = await conn(s, uj, u); isc(y) and await y.close(); o.append([g, "accepted" if isc(y) else "refused"])
    rec("DR-09", "all servers SIGKILLed when the last acknowledgement arrived, then restarted", "AGREE" if o == [[True, "refused"]] * 3 else "DIFF", own_ok_and_derived=o)
    # a server that was down during the withdrawal
    a, sk0, sk1, u = K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_ACCOUNT), K(nkeys.PREFIX_BYTE_USER); uj = user(sk1, u, a); await push(acct(a, "D", [sk0.pub, sk1.pub])); await asyncio.sleep(1.1)
    N[2].kill(); await push(acct(a, "D", [sk0.pub]), want=2); N[0].kill(); N[1].kill(); N[2].start(); await asyncio.sleep(1); x = await conn(N[2], uj, u, tries=5); alone = "accepted" if isc(x) else x
    t = time.time(); N[0].start(); N[1].start(); cl = None
    while time.time() - t < 30:
        await asyncio.sleep(.1)
        if isc(x) and x.is_closed and cl is None: cl = round(time.time() - t, 1)
        y = await conn(N[2], uj, u)
        if not isc(y): break
        await y.close()
    rec("DR-10", "a server that missed the withdrawal starts alone, then rejoins", "OBSERVED", alone=alone, refused_after_rejoin_s=round(time.time() - t, 1), live_connection_closed_s=cl, sync_interval_s=2)
    [s.kill() for s in N]; json.dump(rows, open(sys.argv[1], "w"), indent=1); print(Counter(r["result"] for r in rows))
asyncio.run(main())
