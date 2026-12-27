"""Lab harness: ID-JAG Resource AS cases (draft -06 4.4.1, 9.11.1.2.2) through authlib IDJAGGrant.

Drop into tests/flask/test_oauth2/ of an authlib checkout. Reads VECTORS (env LAB_IDJAG_VECTORS).
Author-produced. Hooks are permissive except where a case sets policy=deny.
"""

import base64
import json as _json
import os
import time
import uuid

import pytest
from flask import json
from joserfc import jwt
from joserfc.jwk import RSAKey

from authlib.oauth2.drafts import IDJAGGrant as _IDJAGGrant
from authlib.oauth2.rfc6749 import AccessDeniedError
from authlib.oauth2.rfc6749 import InvalidGrantError
from tests.util import read_file_path

from .models import User
from .oauth2_server import create_basic_header

rsa_private = RSAKey.import_key(read_file_path("rsa_private.pem"))
rsa_public = RSAKey.import_key(read_file_path("rsa_public.pem"))
TRUSTED = {"https://idp.example.com": rsa_public}
POLICY = {"allow": True}
VECTORS = _json.load(open(os.environ["LAB_IDJAG_VECTORS"]))
RESULTS = []


class LabGrant(_IDJAGGrant):
    def get_audiences(self):
        return ["https://provider.test/token"]

    def resolve_issuer_key(self, issuer, headers):
        key = TRUSTED.get(issuer)
        if key is None:
            raise InvalidGrantError(description="Untrusted issuer")
        return key

    def check_jti(self, claims, jti):
        return True

    def check_id_jag_permission(self, client, user, scopes, claims=None):
        if not POLICY["allow"] and os.environ.get("LAB_IDJAG_DENY") == "raise":
            raise AccessDeniedError()
        return POLICY["allow"]

    def authenticate_user(self, subject):
        return User.query.filter_by(username=subject).first()

    def resolve_user(self, claims):
        return User.query.filter_by(username=claims["sub"]).first()


@pytest.fixture(autouse=True)
def server(server):
    server.register_grant(LabGrant)
    return server


@pytest.fixture(autouse=True)
def client(client, db):
    client.set_client_metadata({"scope": "profile email", "redirect_uris": ["https://client.test/a"], "grant_types": [LabGrant.GRANT_TYPE]})
    db.session.add(client)
    db.session.commit()
    return client


def _b64(d):
    return base64.urlsafe_b64encode(_json.dumps(d).encode()).rstrip(b"=").decode()


def _assertion(p):
    now = int(time.time())
    claims = {"iss": p["iss"], "aud": p["aud"], "sub": p["sub"], "client_id": p["client_id"],
              "iat": now, "exp": now + p["exp_offset_s"], "jti": str(uuid.uuid4())}
    if "scope_claim" in p:
        claims["scope"] = p["scope_claim"]
    for k in ("cnf", "resource"):
        if k in p:
            claims[k] = p[k]
    header = {"alg": p["alg"], "typ": p["typ"]}
    if p["alg"] == "none":
        return _b64(header) + "." + _b64(claims) + "."
    return jwt.encode(header, claims, rsa_private)


@pytest.mark.parametrize("case", VECTORS["cases"], ids=[c["id"] for c in VECTORS["cases"]])
def test_case(test_client, case):
    p = dict(VECTORS["base"])
    p.update(case["mutation"])
    POLICY["allow"] = p["policy"] == "allow"
    data = {"grant_type": LabGrant.GRANT_TYPE, "assertion": _assertion(p)}
    if "requested_scope" in p:
        data["scope"] = p["requested_scope"]
    hdr = create_basic_header(p["authenticated_client"], "client-secret")
    if p.get("client_auth") == "none":
        hdr, data["client_id"] = {}, p["authenticated_client"]
    rv = test_client.post("/oauth/token", headers=hdr, data=data)
    resp = json.loads(rv.data)
    exp = case["expected"]
    if "access_token" in resp:
        got = "accept"
        granted = (resp.get("scope") or "").split()
    else:
        got = "reject"
        granted = []
    if exp["outcome"] == "accept":
        ok = got == "accept" and (not exp.get("no_refresh_token") or "refresh_token" not in resp)
    elif exp["outcome"] == "reject_or_narrow":
        ok = not any(s in granted for s in exp["never_granted"])
    else:
        ok = got == "reject" and resp.get("error") in ([exp["error"]] if isinstance(exp["error"], str) else exp["error"])
    line = f"{case['id']} expected={exp['outcome']}/{exp.get('error','-')} got={got}/{resp.get('error','-')} scope={' '.join(granted) or '-'} {'AGREE' if ok else 'DIFF'}"
    with open(os.environ.get("LAB_IDJAG_OUT", "/tmp/lab_idjag.txt"), "a") as f:
        f.write(line + "\n")
