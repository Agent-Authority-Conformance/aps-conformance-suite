import json,hashlib,sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
def jcs(o):
    def chk(x):
        if isinstance(x,float): raise SystemExit('float present')
        if isinstance(x,dict): [chk(v) for v in x.values()]
        if isinstance(x,list): [chk(v) for v in x]
    chk(o); return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
root=sys.argv[1]
for fam in ['ancestor-revocation-chain','revocation-resolution-forward-compat']:
    fx=json.load(open(f'{root}/fixtures/{fam}/chain.json'))
    for n,d in enumerate(fx['chain']):
        body={k:v for k,v in d.items() if k not in('delegation_id','signature')}
        i='sha256:'+hashlib.sha256(b'APS-AUTHORITY-DELEGATION-ID-V1\x00'+jcs(body)).hexdigest()
        s={k:v for k,v in d.items() if k!='signature'}
        try: Ed25519PublicKey.from_public_bytes(bytes.fromhex(fx['verification_keys'][d['verification_method']])).verify(bytes.fromhex(d['signature']),b'APS-AUTHORITY-DELEGATION-SIGNATURE-V1\x00'+jcs(s)); sg='match'
        except Exception: sg='diverge'
        print(fam,n,'delegation_id',('match' if i==d['delegation_id'] else 'diverge'),'signature',sg)
