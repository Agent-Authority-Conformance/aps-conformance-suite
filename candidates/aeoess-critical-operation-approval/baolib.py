"""Start a real OpenBao server (Raft storage) and talk to it over HTTP. Local test values only."""
import json, os, shutil, signal, subprocess, time, urllib.request, urllib.error
BAO = os.environ["BAO"]

class Node:
    def __init__(self, root, name, port, extra=""):
        self.name, self.port, self.dir = name, port, f"{root}/{name}"
        self.addr = f"http://127.0.0.1:{port}"
        os.makedirs(self.dir + "/data", exist_ok=True)
        self.cfg = f"{self.dir}/c.hcl"
        open(self.cfg, "w").write(f'''
storage "raft" {{ path = "{self.dir}/data" node_id = "{name}" performance_multiplier = 1 }}
listener "tcp" {{ address = "127.0.0.1:{port}" cluster_address = "127.0.0.1:{port+1}" tls_disable = true }}
api_addr = "{self.addr}"
cluster_addr = "https://127.0.0.1:{port+1}"
{extra}''')
        self.p = None
    def start(self):
        self.log = open(self.dir + "/log", "a")
        self.p = subprocess.Popen([BAO, "server", "-config", self.cfg], stdout=self.log, stderr=self.log)
        for _ in range(200):
            try:
                self.call("GET", "sys/seal-status"); return self
            except Exception: time.sleep(.05)
        raise SystemExit("server did not start " + self.dir)
    def kill9(self):
        self.p.send_signal(signal.SIGKILL); self.p.wait()
    def call(self, method, path, body=None, token=None, headers=None, timeout=20):
        h = {"X-Vault-Request": "true", **({"X-Vault-Token": token} if token else {}), **(headers or {})}
        r = urllib.request.Request(f"{self.addr}/v1/{path}", method=method, headers=h,
                                   data=None if body is None else json.dumps(body).encode())
        try:
            with urllib.request.urlopen(r, timeout=timeout) as x:
                b = x.read(); return x.status, (json.loads(b) if b else {}), dict(x.headers)
        except urllib.error.HTTPError as e:
            b = e.read()
            try: j = json.loads(b)
            except Exception: j = {"raw": b.decode(errors="replace")}
            return e.code, j, dict(e.headers)
    def unseal(self, key):
        s, j, _ = self.call("POST", "sys/unseal", {"key": key}); assert s == 200 and not j["sealed"], j
    def wait_active(self, t=30):
        end = time.time() + t
        while time.time() < end:
            s, _, _ = self.call("GET", "sys/health")
            if s == 200: return
            time.sleep(.05)
        raise SystemExit("not active")

def fresh(root):
    shutil.rmtree(root, ignore_errors=True); os.makedirs(root)

def init(node):
    s, j, _ = node.call("POST", "sys/init", {"secret_shares": 1, "secret_threshold": 1}); assert s == 200, j
    node.unseal(j["keys"][0]); node.wait_active()
    return j["keys"][0], j["root_token"]

def ok(r, *codes):
    assert r[0] in (codes or (200, 204)), r[:2]; return r[1]

def versions(node, root, path):
    """Effects on the protected resource: KV v2 keeps one version per successful write."""
    s, j, _ = node.call("GET", f"kv/metadata/{path}", token=root)
    return 0 if s == 404 else j["data"]["current_version"]
