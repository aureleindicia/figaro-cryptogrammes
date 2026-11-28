"""Frozen 18930112 arithmetic solution; independent scalar checks and transfer."""
import csv,re,json,hashlib,resource
from pathlib import Path
P=Path(__file__).parent
D=P.parent/'campagne-026-affine-historique'/'livre-1892-1893.tsv'
A,B,M=86906,21,100000
def source(c,i):return (c-A-i*B)%M
def enc(s,i):return (s+A+i*B)%M
def valid(s):return 12111<=s<=51851 and '0' not in str(s)
rows=[]
for r in csv.DictReader(D.open(),delimiter='\t'):
    tokens=re.findall(r'(?<!\d)\d+,\d+(?!\d)',r['chiffre'])
    cs=[100*int(t.split(',')[0])+int(t.split(',')[1]) for t in tokens]
    ss=[source(c,i) for i,c in enumerate(cs)]
    assert [enc(s,i) for i,s in enumerate(ss)]==cs
    fails=[dict(position=i,cipher=t,source=s) for i,(t,s) in enumerate(zip(tokens,ss)) if not valid(s)]
    rows.append(dict(image=r['image'],tokens=tokens,source=ss,failures=fails,feasible=not fails))
r=next(x for x in rows if x['image']=='18930112')
assert len(rows)==49 and len(r['tokens'])==30 and r['feasible']
physical=list(csv.DictReader((P/'18930112-physical.tsv').open(),delimiter='\t'))
for x in physical:
    i=int(x['position']);assert r['tokens'][i]==x['cipher'] and r['source'][i]==int(x['source'])
out={'key':[A,B],'notices':len(rows),'transfers':[x['image'] for x in rows if x['feasible'] and x['image']!='18930112'],'first_counterexamples':[{ 'image':x['image'],'failure':x['failures'][0] } for x in rows if x['failures']],'physical':physical,'source_sha256':hashlib.sha256(D.read_bytes()).hexdigest(),'rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'limits':'Scalar reencoding and seven documentary entries only. Does not certify semantics, full register or a shared schedule.'}
print('TRANSFER_JSON='+json.dumps(out,ensure_ascii=False))
