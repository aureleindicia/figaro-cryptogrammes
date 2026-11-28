"""CPU Kaggle only. Independent witness discovery and fixed-template text reconstruction.
No Anbie or difficult families. OCR candidates are never confirmations.
"""
import collections as C, csv, hashlib, io, json, math, re, time, unicodedata as U, urllib.request, xml.etree.ElementTree as ET, zipfile
from pathlib import Path
ROOT=Path('/kaggle/input'); OUT=Path('/kaggle/working')
URL='https://codeload.github.com/COST-ELTeC/ELTeC-fra/zip/refs/tags/v1.0.1'
# Diplomatic numbers and literal words from facsimiles. Uppercase literal words remain fixed.
T={
'18860730':'j s f d v e j l d c j d',
'18870303':'j v p p a v s v e m p c',
'18870331':'SOUVENIR j v e u b d a',
'18870418':'LES JOURS s l l d v',
'18870519':'m p e t a v',
'18870805':'SOUVENIR m v n EST p h l d v',
'18871212':'m m c JE v c t c d b',
'18880127':'m p VOTRE a l d p v c v a',
'18880212':'t e j a c j a v d a t',
'18880415':'t e m s p a c EN m',
'18880828':'t e l p a d f',
'18890409':'c a t s ME s p',
'18890510':'j t s r DE t',
'18890726':'t ES c e i t s i RETOUR p',
'18891120':'m c m m c EST t a t',
'18901007':'m c e a v DE p c d l',
'18910729':'m b A m n d m d m c',
'18910805':'r m t p n a t a',
'18920410':'t s NE m q j',
'18921025':'j c QUE t n m a p',
'18930101':'m c e t A t'}
CAND={
'18860730':['je suis fou de vous et je le dis chaque jour davantage','je suis folle de vous et je le dis chaque jour davantage','je suis fier de vous et je le dis chaque jour davantage'],
'18870418':['les jours sont longs loin de vous','les jours sont lents loin de vous'],
'18870519':['ma pensee est toute a vous','mon passe est tout a vous'],
'18890510':['je te suis reconnaissant de tout','je te suis reconnaissante de tout'],
'18891120':['ma chere m mon coeur est tout a toi'],
'18920410':['ton souvenir ne me quitte jamais','ton sourire ne me quitte jamais'],
'18921025':['je crois que tu ne m aimes plus','je crains que tu ne m aimes plus'],
'18930101':['mon coeur est tout a toi','ma confiance est toute a toi']}
LC=dict(zip('9670mo3g5iu82dyshptqalnr4b','trisesanmgjplumbcdoxqhzffg',strict=True))
WORD=re.compile('[a-z]+'); SIG_A=re.compile(r'(?<![a-z])avril\s*[.\-—:]\s*',re.I);SIG_L=re.compile(r'(?<![a-z0-9])l\s*[.]?\s*c\s*[.]?\s*15\s*[.\-—:]*\s*',re.I);SIG_J=re.compile(r'(?<![a-z])jane\s*[.\-—:]\s*',re.I)
A_TOKEN=re.compile(r'(?<![a-z0-9])(?:[1-9]|1[0-9]|2[0-6])(?![a-z0-9])');J_RUN=re.compile(r'(?<!\d)(?:[0-7]?\d[.\s-]+){8,}[0-7]?\d(?!\d)')
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.lower().replace('œ','oe').replace('æ','ae')) if not U.combining(c))
def compatible(s,t):
    p=WORD.findall(norm(s));q=t.split();return len(p)==len(q) and all(w.startswith(v) if v.islower() else w==v.lower() for w,v in zip(p,q))
def jane(n):return chr(65+n).lower() if 0<=n<=24 else 'a' if n<=39 else 'eiou'[(n-40)//10] if n<=79 else '?'
def scan():
    coverage=[]; hits=[]; by=C.Counter(); seen=set();start=time.monotonic()
    archives=sorted(ROOT.rglob('*.zip')); direct=sorted(ROOT.rglob('*.metadata.fulltext.json'))
    def source():
        if direct:
            for p in direct:yield p.name,p.read_bytes()
        else:
            for p in archives:
                with zipfile.ZipFile(p) as z:
                    for n in z.namelist():
                        if re.search(r'18\d{6}\.metadata\.fulltext\.json$',n):yield n,z.read(n)
    for name,raw in source():
        m=re.search(r'(18\d{6})\.metadata\.fulltext\.json$',name)
        if not m:continue
        date=m[1]
        if not '18750101'<=date<='18961231':continue
        if date in seen:continue
        seen.add(date);j=json.loads(raw);p=j['contentAsText'];p=[p] if isinstance(p,str) else p
        src=next((x for x in j.get('source',[]) if 'gallica.bnf.fr/ark:' in x),'');by[date[:4]]+=1;coverage.append(dict(date=date,source=src,pages=len(p)))
        for i,page in enumerate(p,1):
            s=norm(page);base=dict(date=date,source=src,page=i)
            for m in SIG_A.finditer(s):
                tail=s[m.end():m.end()+180];tokens=A_TOKEN.findall(tail[:90]);lead=re.match(r'(?:[a-z]|[1-9]|1[0-9]|2[0-6])(?:[.\s—-]+(?:[a-z]|[1-9]|1[0-9]|2[0-6])){4,}',tail)
                if len(tokens)>=4 or lead:hits.append(dict(**base,family='AVRIL',context=s[max(0,m.start()-40):m.end()+180],numeric_tokens=tokens,known_date=date in T))
            for m in SIG_L.finditer(s):
                tail=s[m.end():m.end()+180];words=re.findall('[a-z0-9]{5,}',tail);mixed=[w for w in words if any(c.isdigit() for c in w) and any(c.isalpha() for c in w)]
                if mixed:hits.append(dict(**base,family='LC15',context=s[max(0,m.start()-30):m.end()+180],decoded=[''.join(LC.get(c,'?') for c in w) for w in mixed]))
            # Jane can be an ordinary name; require a long numeric sequence nearby.
            for m in SIG_J.finditer(s):
                window=s[max(0,m.start()-500):m.end()+500]
                for r in J_RUN.finditer(window):
                    ns=list(map(int,re.findall(r'\d+',r[0])));plain=''.join(jane(n) for n in ns)
                    if len(ns)>=9:hits.append(dict(**base,family='Jane',context=window,numbers=ns,decoded=plain))
        if len(coverage)%250==0:print('scan',len(coverage),'hits',len(hits),flush=True)
    assert len(coverage)>4000,(len(coverage),archives,direct[:2])
    obj=dict(coverage=coverage,byyear=by,hits=hits,seconds=time.monotonic()-start,limits='OCR discovery only. No absence or witness confirmation from OCR alone.')
    (OUT/'avril_lc15_jane_witnesses.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2));print('scan done',len(coverage),len(hits),flush=True)

def language():
    start=time.monotonic()
    with urllib.request.urlopen(URL,timeout=180) as r:data=r.read()
    one=C.Counter();two=C.defaultdict(C.Counter);three=C.defaultdict(C.Counter);prev=C.Counter();exact=C.defaultdict(C.Counter);docs=C.defaultdict(lambda:C.defaultdict(set));books=0
    pats={d:re.compile(r'(?<![a-z])'+r' +'.join(x+r'[a-z]*' if x.islower() else x.lower() for x in t.split())+r'(?![a-z])') for d,t in T.items()}
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names=z.namelist();meta=list(csv.DictReader(z.read(next(x for x in names if x.endswith('metadata.tsv'))).decode().splitlines(),delimiter='\t'))
        for m in meta:
            try:y=int(m['firsted-yr'])
            except (ValueError,KeyError):continue
            if y>1893:continue
            f=next((x for x in names if x.endswith('/level1/'+m['filename']+'.xml')),None)
            if not f:continue
            body=ET.fromstring(z.read(f)).find('.//{http://www.tei-c.org/ns/1.0}body')
            if body is None:continue
            books+=1
            for para in body.iter('{http://www.tei-c.org/ns/1.0}p'):
                txt=norm(' '.join(para.itertext()))
                for clause in re.split(r'[.!?;:\n]+',txt):
                    ts=WORD.findall(clause)
                    if not ts:continue
                    seq=['<s>','<s>']+ts+['</s>'];one.update(ts);prev.update(seq[:-1]);
                    for a,b,c in zip(seq,seq[1:],seq[2:]):two[b][c]+=1;three[a,b][c]+=1
                    line=' '.join(ts)
                    for d,p in pats.items():
                        for match in p.finditer(line):exact[d][match[0]]+=1;docs[d][match[0]].add(m['filename'])
    assert books>=60
    total=sum(one.values());V=len(one);initials=C.defaultdict(list)
    for w,n in one.most_common():initials[w[0]].append(w)
    # Fixed interpolation and beam settings; report sensitivity, not calibrated posterior.
    def score(a,b,c,lam):
        u=(one[c]+0.2)/(total+0.2*V);p2=(two[b][c]+lam*u)/(sum(two[b].values())+lam);p3=(three[a,b][c]+lam*p2)/(sum(three[a,b].values())+lam);return math.log(max(p3,1e-30))
    def beam(template,lam,width=120):
        states=[(0.,('<s>','<s>'))]
        for token in template.split():
            best=[]
            for val,seq in states:
                a,b=seq[-2:]
                if token.isupper():opts=[token.lower()]
                else:
                    opts=set(initials[token][:100]);opts.update(w for w,n in two[b].most_common(120) if w.startswith(token));opts.update(w for w,n in three[a,b].most_common(120) if w.startswith(token))
                for c in opts:best.append((val+score(a,b,c,lam),seq+(c,)))
            states=sorted(best,reverse=True)[:width]
        return [dict(text=' '.join(s[2:]),score=v) for v,s in sorted(((v+score(s[-2],s[-1],'</s>',lam),s) for v,s in states),reverse=True)[:20]]
    out=dict(books=books,tokens=total,source_sha256=hashlib.sha256(data).hexdigest(),templates=T,results={})
    for d,t in T.items():
        row=dict(attested=[dict(text=s,count=n,books=len(docs[d][s])) for s,n in exact[d].most_common(50)],attested_total=sum(exact[d].values()),beams={str(l):beam(t,l) for l in (8,25)},candidates={})
        for s in CAND.get(d,[]):
            assert compatible(s,t),(d,s,t)
            seq=['<s>','<s>']+s.split()+['</s>'];row['candidates'][s]=dict(scores={str(l):sum(score(a,b,c,l) for a,b,c in zip(seq,seq[1:],seq[2:])) for l in (8,25)},attested=exact[d][s])
        out['results'][d]=row;print(d,row['beams']['8'][:2],flush=True)
    out['seconds']=time.monotonic()-start;out['limits']='Initial expansion is inherently lossy. Literary language scores and matches do not establish authorship or unique plaintext. Long sentences may be missing from beam.'
    (OUT/'avril_initial_reconstruction.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('language done',books,total,flush=True)
if __name__=='__main__':
    scan();language()
