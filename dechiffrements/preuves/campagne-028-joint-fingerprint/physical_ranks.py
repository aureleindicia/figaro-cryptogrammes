"""New conditional source-row and literal-neighborhood tests, not a plaintext oracle."""
import csv,re,json,random,hashlib,collections,datetime
from pathlib import Path
P=Path(__file__).parent
D=P.parent/'campagne-026-affine-historique'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(names,pair):
    out=[]
    for f in names:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ms=list(re.finditer(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s))
            cs=[tuple(map(int,m.group().split(','))) if pair else divmod(int(m.group()),100) for m in ms]
            assert all((f'{c[0]},{c[1]}'==m.group()) if pair else (str(c[0]*100+c[1])==str(int(m.group()))) for c,m in zip(cs,ms))
            gaps=[s[a.end():b.start()] for a,b in zip(ms,ms[1:])]
            out.append((r['image'],cs,gaps,s))
    return out
def gapclass(g):
    if not g.strip():return 'space'
    if not re.search(r'\w',g):return 'punctuation'
    return 'text'
def edges(rows,mode):
    for id,cs,gaps,_ in rows:
        for a,b,g in zip(cs,cs[1:],gaps):
            if mode=='adjacent' and gapclass(g)!='space':continue
            yield id,(a,gapclass(g) if mode=='typed' else ''),b,g
def evaluate(train,held,mode):
    counts=collections.defaultdict(collections.Counter)
    for _,a,b,_ in edges(train,mode):counts[a][b]+=1
    def score(rows):
        preds=[]
        for id,a,b,g in edges(rows,mode):
            if a not in counts:continue
            # abstain on ties rather than using order of input
            top=counts[a].most_common()
            if len(top)>1 and top[0][1]==top[1][1]:continue
            preds.append(dict(id=id,previous=a,actual=b,predicted=top[0][0],gap=g,match=b==top[0][0]))
        return preds
    preds=score(held);rng=random.Random(28031);null=[]
    for _ in range(2000):
        shuffled=[]
        for id,cs,g,s in held:
            x=cs.copy();rng.shuffle(x);shuffled.append((id,x,g,s))
        z=score(shuffled);null.append(sum(p['match'] for p in z))
    hits=sum(p['match'] for p in preds)
    return dict(predictions=len(preds),hits=hits,null_mean=sum(null)/len(null),null_max=max(null),p=(1+sum(x>=hits for x in null))/(len(null)+1),rows=preds)
def footprint(rows):
    cs=[c for _,x,_,_ in rows for c in x]
    mn={}
    for p,q in cs:mn[p]=max(mn.get(p,0),q)
    return dict(ads=len(rows),occurrences=len(cs),distinct=len(set(cs)),max_page=max(mn),max_rank=max(mn.values()),min_slots=sum(mn.values()))
a=load(['5225-444-transcriptions.tsv'],False);b=load(['77-90-transcriptions.tsv'],False);n=load(['livre-1892-1893.tsv'],True)
assert len(a+b)==32 and len(n)==49
assert all(not any(x in r[0] for x in ('VTA','18781010','18790114','18781226-Valentin')) for r in a+b+n)
def rank(i):
    assert '0' not in str(i)
    return sum((int(c)-1)*9**j for j,c in enumerate(str(i)[::-1]))
raw=[]
for l in (P/'brachet-diplomatic-windows.tsv').read_text().splitlines():
    if l.startswith('#'):continue
    page,i,w,t=l.split('\t');raw.append((int(page),int(i),w,t))
# Training anchors and requested controls are conditional, not independent plaintext.
windows=[('numeric',(648,14),47969,[(648,21),(648,35)]),('numeric',(624,24),47274,[(624,25),(624,26)]),('no1',(388,4),51514,[(388,8)]),('no1',(391,23),51592,[(391,25)])]
def predict(anchor,code,controls,mode):
    rr=[r for r in raw if mode=='all_numbered' or r[3]!='prefix']
    ix=next(i for i,r in enumerate(rr) if r[1]==code)
    out=[]
    for p,q in controls:
        d=q-anchor[1];j=ix+d
        assert j<len(rr)
        r=rr[j]
        assert r[0]-rr[ix][0]<=1
        if mode=='all_numbered':assert rank(r[1])-rank(code)==d
        assert anchor[1]+(j-ix)==q
        out.append(dict(coord=(p,q),source_code=r[1],entry=r[2],rechiffrement=(p,anchor[1]+j-ix)))
    return out
predictions=[]
for fam,anchor,code,controls in windows:
    train,held=(a,b) if fam=='numeric' else (n[:37],n[37:])
    for mode in ('all_numbered','omit_prefix'):
        for p in predict(anchor,code,controls,mode):
            p.update(family=fam,anchor=anchor,mode=mode,source_anchor=code,anchor_seen_in_train=any(anchor in cs for _,cs,_,_ in train),held=[dict(id=id,text=s) for id,cs,_,s in held if tuple(p['coord']) in cs],train=[id for id,cs,_,_ in train if tuple(p['coord']) in cs])
            predictions.append(p)
out=dict(source_hashes={f.name:sha(f) for f in [P/'brachet-diplomatic-windows.tsv',*D.glob('*transcriptions.tsv'),D/'livre-1892-1893.tsv'] if f.name in ('brachet-diplomatic-windows.tsv','5225-444-transcriptions.tsv','77-90-transcriptions.tsv','livre-1892-1893.tsv')},footprints={'numeric':footprint(a+b),'no1':footprint(n)},conditional_source_predictions=predictions,adjacency={k:{m:evaluate(tr,te,m) for m in ('adjacent','typed')} for k,tr,te in [('numeric',a,b),('no1',n[:37],n[37:])]},calendar={str(d):datetime.date(1886,7,d).strftime('%A') for d in (28,29,30,31)},limits='Retrospective source anchor hypotheses. Held ciphertext contexts are not held plaintext labels. No claim of a key or decryption.')
print('PHYSICAL_JSON='+json.dumps(out,ensure_ascii=False))
