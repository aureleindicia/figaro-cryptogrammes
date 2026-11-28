"""Kaggle CPU only: fixed LC15 table, abbreviation-aware segmentation and held-out late-family test.
No claim of plaintext based on score alone.
"""
import collections as C, csv, hashlib, io, json, math, re, time, unicodedata as U, urllib.request, xml.etree.ElementTree as ET, zipfile
from pathlib import Path
import numpy as np
from numba import njit
OUT=Path('/kaggle/working');URL='https://codeload.github.com/COST-ELTeC/ELTeC-fra/zip/refs/tags/v1.0.1'
TABLE=dict(zip('9670mo3g5iu82dyshptqalnr4b','trisesanmgjplumbcdoxqhzffg',strict=True))
CORRECT={'18800905':'6mh2m9609m smg93p5sys6m5s7m g 9 836.'}
LATE={'18810816':'rianvmgitmrv4w3trtiuik;ao','18810830':'tigik? etmrec2peivghwia; ac9vo','18810918':'ontpn; zsq8eear9e25dw2?6ndtmeeivao','18810928':'unpnz; tnzgitrianv? antdeivead4tao','18811018':'w2o7l4t9b8eiv9otw4pasdde7btnte9vo','18820702':'5uadliutdtync8wyremdwytwia6ivste3w3t'}
# Forms established by earlier confirmed LC15 readings, plus explicit name/initial block.
ABBR={'rec':'recu','let':'lettre','lett':'lettre','tad':'tadore','mbmb':'m b m b','mb':'m b','par':'paris','lund':'lundi','merc':'merci','ador':'adore','ecr':'ecris','craign':'craindre','rent r'.replace(' ',''):'rentre','imp at'.replace(' ',''):'impatience','mil':'mille','bai':'baisers','fol':'follement','rev':'reviens','bient':'bientot','tatt':'tattends'}
# Last five are plausible conventional expansions, not individually certified by a key.
WORD=re.compile('[a-z]+');CLEAN=re.compile('[^a-z0-9]')
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.lower().replace('œ','oe').replace('æ','ae')) if not U.combining(c))
def letters(s):return ''.join(WORD.findall(norm(s)))
def train():
    with urllib.request.urlopen(URL,timeout=180) as r:data=r.read()
    one=C.Counter();two=C.defaultdict(C.Counter);three=C.defaultdict(C.Counter);quad=np.full(26**4,.15,dtype=np.float64)
    def add(txt,weight):
        ts=WORD.findall(norm(txt));one.update({w:n*weight for w,n in C.Counter(ts).items()})
        for a,b in zip(ts,ts[1:]):two[a][b]+=weight
        for a,b,c in zip(ts,ts[1:],ts[2:]):three[a,b][c]+=weight
        raw=''.join(ts).encode();a=np.frombuffer(raw,dtype=np.uint8).astype(np.int32)-97
        if len(a)>=4:
            idx=((a[:-3]*26+a[1:-2])*26+a[2:-1])*26+a[3:];quad[:]+=weight*np.bincount(idx,minlength=26**4)
    # Batch quadgrams per novel instead of creating a dense array per paragraph.
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names=z.namelist();meta=list(csv.DictReader(z.read(next(x for x in names if x.endswith('metadata.tsv'))).decode().splitlines(),delimiter='\t'));books=0
        for m in meta:
            try:y=int(m['firsted-yr'])
            except (ValueError,KeyError):continue
            if y>1880:continue
            f=next((x for x in names if x.endswith('/level1/'+m['filename']+'.xml')),None)
            if not f:continue
            body=ET.fromstring(z.read(f)).find('.//{http://www.tei-c.org/ns/1.0}body')
            if body is None:continue
            add(' '.join(body.itertext()),1);books+=1
    p=Path(__file__).with_name('confirmed.jsonl');rows=[json.loads(l) for l in p.read_text().splitlines()]
    for r in rows:
        if r['cle'] not in ('LC15','AVRIL-initiales') and not r['cle'].startswith('VTA'):
            add(r.get('lecture_editee') or r['clair_litteral'],40)
    assert books>=40
    return one,two,three,np.log(quad/quad.sum()),books,hashlib.sha256(data).hexdigest()

def build(one):
    exact={};idx=C.defaultdict(set)
    for w,n in one.most_common(50000):
        if len(w)<=15:exact[w]=w
    for w,v in ABBR.items():exact[w]=v
    for w in exact:
        if len(w)<3:continue
        for j in range(len(w)):idx[w[:j]+w[j+1:]].add(w)
    return exact,idx

def ed1_candidates(s,exact,idx):
    if s in exact:yield s,0
    if len(s)<2:return
    out=set(idx.get(s,()))
    for j in range(len(s)):
        sub=s[:j]+s[j+1:]
        if sub in exact:out.add(sub)
        out.update(w for w in idx.get(sub,()) if len(w)==len(s))
    for w in out:
        if w!=s:yield w,1

def segment(raw,one,two,three,exact,idx,penalty,beamwidth=100):
    N=sum(one.values());V=len(one);states=[[] for _ in range(len(raw)+1)];states[0]=[(0.,0,())]
    def logp(a,b,c):
        u=(one[c]+.5)/(N+.5*V);p2=(two[b][c]+15*u)/(sum(two[b].values())+15);p3=(three[a,b][c]+10*p2)/(sum(three[a,b].values())+10);return math.log(max(p3,1e-30))
    for i in range(len(raw)):
        if not states[i]:continue
        top=sorted(states[i],reverse=True)[:beamwidth];opts=[]
        for j in range(i+1,min(len(raw),i+15)+1):
            s=raw[i:j];near=list(ed1_candidates(s,exact,idx));near.sort(key=lambda t:(t[1],-one[exact[t[0]]],t[0]))
            for w,e in near[:65]:
                if len(w)<=2 and e:continue
                opts.append((j,s,w,exact[w],e))
        # Unknown chunks remain explicit, never silently dropped.
        for j in range(i+1,min(len(raw),i+5)+1):opts.append((j,raw[i:j],'?'+raw[i:j],'?',j-i))
        for val,err,path in top:
            a=path[-2][2] if len(path)>1 else '<s>';b=path[-1][2] if path else '<s>'
            for j,s,w,c,e in opts:
                # Preserve known abbreviated surface forms, but do not pretend their expansions are exact.
                lp=logp(a,b,c) if c!='?' else -12.;bonus=2.5 if w in ABBR and e==0 else 0.
                v=val+lp-penalty*e+bonus
                states[j].append((v,err+e,path+((s,w,c,e),)))
        for j in range(i+1,min(len(raw),i+15)+1):
            if len(states[j])>beamwidth*10:states[j]=sorted(states[j],reverse=True)[:beamwidth]
    return [dict(score=v,edit_cost=e,segments=p,rendered=' '.join(x[2] if x[2]!='?' else '['+x[0]+']' for x in p)) for v,e,p in sorted(states[-1],reverse=True)[:20]]

@njit
def qscore(encoded,key,q):
    s=0.
    for a in encoded:
        if len(a)<4:continue
        for i in range(len(a)-3):s+=q[((key[a[i]]*26+key[a[i+1]])*26+key[a[i+2]])*26+key[a[i+3]]]
    return s
@njit
def search(encoded,n,q,seed,steps):
    np.random.seed(seed);key=np.random.randint(0,26,n);current=qscore(encoded,key,q);best=current;bk=key.copy()
    for i in range(steps):
        j=np.random.randint(n);old=key[j];key[j]=np.random.randint(26)
        trial=qscore(encoded,key,q);temp=max(.25,7.*(1-i/steps))
        if trial>=current or np.random.random()<np.exp((trial-current)/temp):current=trial
        else:key[j]=old
        if current>best:best=current;bk=key.copy()
    return best,bk

def late_test(q):
    # A separate late-period hypothesis, not a change to the earlier key.
    # Train 4 dates, hold out 18 Oct and 2 July; unidentified symbols on holdout are '?'.
    train=list(LATE)[:4];test=list(LATE)[4:];syms=sorted(set(''.join(CLEAN.sub('',LATE[d]) for d in train)));ix={s:i for i,s in enumerate(syms)}
    from numba.typed import List
    arrays=List()
    for d in train:arrays.append(np.array([ix[c] for c in CLEAN.sub('',LATE[d])],dtype=np.int32))
    results=[]
    for seed in range(120):
        v,k=search(arrays,len(syms),q,seed+150,25000);results.append((v,k))
    results.sort(key=lambda x:x[0],reverse=True);out=[]
    for v,k in results[:20]:
        mapping={c:chr(97+int(k[i])) for c,i in ix.items()};row={d:''.join(mapping.get(c,'?') for c in CLEAN.sub('',LATE[d])) for d in LATE};out.append(dict(score=float(v),mapping=mapping,train={d:row[d] for d in train},holdout={d:row[d] for d in test}))
    return dict(train=train,test=test,starts=len(results),steps=25000,top=out,limits='Unrestricted homophonic substitution on short texts strongly risks overfit; only independent coherent holdout can support it.')

def main():
    t=time.monotonic();one,two,three,q,books,sha=train();exact,idx=build(one);rows=[json.loads(x) for x in Path(__file__).with_name('known.jsonl').read_text().splitlines() if '"cle": "LC15"' in x];out=dict(books=books,source_sha256=sha,tokens=sum(one.values()),rows=[])
    for r in rows:
        d=Path(r['image']).stem[:8];cipher=CORRECT.get(d,r['chiffre']).lower();raw=''.join(TABLE.get(c,'?') for c in CLEAN.sub('',cipher));row=dict(date=d,image=r['image'],source_status=r['niveau'],cipher=cipher,literal=raw,prior=r['lecture_editee'],results={})
        if r['niveau']!='confirme':
            for p in (4.,7.):row['results'][str(p)]=segment(raw,one,two,three,exact,idx,p)
            print(d,raw,row['results']['4.0'][0],flush=True)
        out['rows'].append(row)
    out['seconds']=time.monotonic()-t;out['limits']='Word segmentation and edits are hypotheses. No score changes the literal table. Prioritize robust repeated chunks and material evidence.'; (OUT/'lc15_segment.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('early finished',flush=True)
    (OUT/'lc15_late_holdout.json').write_text(json.dumps(late_test(q),ensure_ascii=False,indent=2));print('late finished',flush=True)
if __name__=='__main__':main()
