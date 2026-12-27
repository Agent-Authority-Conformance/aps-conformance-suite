# Candidate: aeoess-idjag-resource-server

Sixteen cases for the server that receives an Identity Assertion JWT
Authorization Grant (ID-JAG) from another domain and decides whether to issue an access token.
This is a candidate under `docs/CANDIDATES.md`. It is not a reviewed fixture.

## Submitter

Tymofii Pidlisnyi (Agent Passport System). Lab maintainer, so the cases and expected results are
author-produced.

## Normative target

draft-ietf-oauth-identity-assertion-authz-grant-06, an Internet-Draft of the IETF OAuth working
group, TXT sha256 `1699586519ecb5333fb48ee0443f57d56e95f0b745e25b70e925fb85a6efcfc0`. Sections
4.4, 4.4.1, 4.4.3, 4.4.4, 9.11 and 9.11.1.2.2, and the rules they take from RFC 7521 and RFC 8725. The text is
a draft and can change.

## Source and license

Written for this candidate. Apache 2.0, the license of this repository. `vectors.json` quotes one
sentence of the draft per case.

## What the cases test

| Case | Input | Expected |
|---|---|---|
| IJ-01, IJ-04 | valid ID-JAG, audience as a string or as an array of one | accepted, IJ-01 without a refresh token |
| IJ-02 | wrong `typ` | `invalid_grant` |
| IJ-03 | issuer the server does not trust | `invalid_grant` |
| IJ-05, IJ-06 | audience array naming this server and another | `invalid_grant` |
| IJ-07 | audience is another server | `invalid_grant` |
| IJ-08 | `client_id` is not the authenticated client | `invalid_grant` |
| IJ-09 | key-bound (`cnf`), no DPoP proof | `invalid_grant` |
| IJ-10 | requested scope exceeds the ID-JAG's | refused or narrowed. This is a reading of the text |
| IJ-11 | valid grant, refused by the receiving server's own policy | `access_denied` |
| IJ-12 | expired | `invalid_grant` |
| IJ-13 | `alg` none | `invalid_grant` |
| IJ-14 | no client authentication and no `cnf` | `invalid_client` |
| IJ-15 | certificate-bound (`cnf` with `x5t#S256`), no certificate | `invalid_grant` |
| IJ-16 | key-bound, no client authentication, no DPoP proof | `invalid_grant` or `invalid_client` |

IJ-11 addresses one line under Remaining gaps in `docs/mappings/owasp-aimm-pillar-2.md`, a valid
grant from another domain refused by the receiving domain's own policy.

## How to run

    git clone https://github.com/authlib/authlib && cd authlib && git checkout v1.10.0
    pip install pytest==9.2.0 pytest-env==1.11.2 Flask==3.1.3 Flask-SQLAlchemy==3.1.1 pycryptodomex==3.24.2 joserfc==1.8.0 cryptography==51.0.1 requests==2.34.2 cachelib==0.17.2
    cp /path/to/this/directory/test_lab_idjag.py tests/flask/test_oauth2/
    LAB_IDJAG_DENY=return LAB_IDJAG_VECTORS=/path/to/this/directory/vectors.json LAB_IDJAG_OUT=out.txt PYTHONPATH=. python -m pytest tests/flask/test_oauth2/test_lab_idjag.py -q

Python 3.13.18. Set `LAB_IDJAG_DENY=raise` for the second set. Remove `out.txt` before each run, because the harness appends to it.

## Evidence

Author-produced, Mode A, 2026-12-27, runner aeoess. Authlib through its Flask token endpoint, with
application hooks written by the submitter. The results describe these inputs only.

| Authlib | commit | agree | differ |
|---|---|---|---|
| 1.9.5 | 42607cbc | 11 | IJ-05, IJ-06, IJ-09, IJ-11, IJ-15 |
| 1.9.6 | 5ab4b0da | 13 | IJ-05, IJ-06, IJ-11 |
| 1.10.0 | fad2222c | 15 | IJ-11 |

In these runs the policy hook returns False. A hook that
raises `AccessDeniedError` makes IJ-11 agree on all three versions. `runs-2026-12-27.txt` holds both sets. IJ-09 was fixed in 1.9.6 under GHSA-cg3f-7pqx-v33v, which the submitter
reported. The multiple audience check was released in 1.10.0.

No independent run.

## Known limitations

- Untrusted issuers, scope and policy are decided partly by application hooks. IJ-03, IJ-10 and
  IJ-11 test the library and the hooks together.
- Not covered: the server that issues the ID-JAG, encrypted ID-JAGs, tenants, `jti` replay,
  valid certificate-bound assertions and valid DPoP proofs.
- The harness records results and does not fail on a difference. Read the printed totals.
