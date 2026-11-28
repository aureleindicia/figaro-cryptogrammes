"""Frozen 25-letter Caesar search with historical abbreviation model, no VTA."""
from pathlib import Path
import collections as C, functools, hashlib, json, math, re, string, unicodedata as U, resource
P=Path(__file__).parent
R=P.parents[2]
A=string.ascii_uppercase.replace('W','');B=string.ascii_uppercase
catp=R/'dechiffrements/preuves/lectures.jsonl'
metap=R/'audit/donnees/annonces.jsonl'
ocrp=R/'dechiffrements/ocr.jsonl'
cat={r['image']:r for r in map(json.loads,catp.open())}
meta={r['image']:r for r in map(json.loads,metap.open())}
bad={im for im,r in meta.items() if 'VTA' in im.upper() or 'VALENTIN' in im.upper() or any(q in im for q in ('18781010','18790114','18781226-Valentin')) or 'VTA' in json.dumps(r.get('systemes_source',[])).upper().replace(' ','') or 'VTA' in json.dumps(r.get('identifiants_source',[])).upper().replace(' ','')}
bad.update(im for im,r in cat.items() if 'VTA' in r['cle'].upper())
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.upper().replace('Œ','OE').replace('Æ','AE')) if not U.combining(c))
PAT=re.compile(r'(?<![A-Z0-9])[A-VXYZ3]{1,12}(?![A-Z0-9])')
def segments(s):
    s=norm(s);last=None;group=[]
    for m in PAT.finditer(s):
        w=m.group()
        if not any(c.isalpha() for c in w):continue
        if last is not None and not re.fullmatch(r"[\s.,;:'’!?\-]+",s[last:m.start()]):
            if group:yield group
            group=[]
        group.append(w);last=m.end()
    if group:yield group
def windows(group):
    for i in range(len(group)):
        n=long=0
        for j in range(i,min(i+10,len(group))):
            w=group[j];n+=len(w);long+=len(w)>=3
            if n>50:break
            if j-i+1>=4 and n>=12 and long>=3:yield i,j+1,n+j-i+1
def train_ok(im,r):
    return im not in bad and im not in cat and '188911' not in im and r['statut_source']=='resolus' and r.get('texte_clair') and not re.search(r'Y7|YMS',json.dumps([r.get('systemes_source'),r.get('identifiants_source')]),re.I)
train=[];g2=C.Counter();g3=C.Counter();training_words=0
for im,r in meta.items():
    if not train_ok(im,r):continue
    for g in segments(r['texte_clair']):
        g=[w for w in g if '3' not in w]
        if not g:continue
        train.append(g)
        for w in g:
            training_words+=1
            q='^^'+w+'$'
            for i in range(len(q)-2):
                g2[q[i:i+2]]+=1;g3[q[i:i+3]]+=1
assert training_words>1000
@functools.lru_cache(maxsize=250000)
def score(w):
    q='^^'+w+'$'
    return sum(math.log((g3[q[i:i+3]]+.25)/(g2[q[i:i+2]]+.25*27)) for i in range(len(q)-2))
train_scores=sorted(sum(score(w) for w in g[i:j])/n for g in train for i,j,n in windows(g))
assert len(train_scores)>100
threshold=train_scores[len(train_scores)//10]
def table(abc,k):return dict(zip(abc,abc[k:]+abc[:k]))|{'3':'M'}
models=[('25/14',table(A,14))]+[(f'25/{k}',table(A,k)) for k in range(25) if k!=14]+[(f'26/{k}',table(B,k)) for k in range(26)]+[('atbash25',dict(zip(A,A[::-1]))|{'3':'M'})]
tabs=[str.maketrans(t) for _,t in models]
@functools.lru_cache(maxsize=100000)
def word_scores(w):return [score(w.translate(t)) for t in tabs]
def screen(s):
    hits=[];nwin=0;best=None
    for g in segments(s):
        pref=[[0.0]*len(models)]
        for w in g:pref.append([a+b for a,b in zip(pref[-1],word_scores(w))])
        for i,j,n in windows(g):
            nwin+=1
            sums=[(b-a)/n for a,b in zip(pref[i],pref[j])]
            idx=max(range(1,len(models)),key=lambda t:sums[t])
            margin=sums[0]-sums[idx]
            if best is None or margin>best['margin']:
                best=dict(cipher=' '.join(g[i:j]),decoded=' '.join(w.translate(tabs[0]) for w in g[i:j]),score=sums[0],margin=margin,runnerup=models[idx][0])
            if margin>=.12 and sums[0]>=threshold:
                hits.append(dict(cipher=' '.join(g[i:j]),decoded=' '.join(w.translate(tabs[0]) for w in g[i:j]),score=sums[0],margin=margin,runnerup=models[idx][0]))
    hits.sort(key=lambda h:(h['margin'],h['score']),reverse=True)
    return dict(windows=nwin,qualifying=len(hits),hits=hits,best=best)
targets={r['image']:r for r in cat.values() if r['cle']=='Y7-nov'}
controls={im:dict(diplomatic=screen(r['chiffre'])) for im,r in targets.items()}
records=[];neg=[];counts=C.Counter()
for r in map(json.loads,ocrp.open()):
    im=r['image']
    if im in bad:counts['excluded']+=1;continue
    if im in targets:controls[im]['ocr']=screen(r['ocr']);continue
    if im not in meta:counts['no_meta']+=1;continue
    if im not in cat and meta[im]['statut_source']=='non-resolus':
        counts['unlabelled']+=1;z=screen(r['ocr']);counts['unlabelled_windows']+=z['windows']
        if z['qualifying']:records.append(dict(image=im,ocr=r['ocr'],**z))
    elif train_ok(im,meta[im]):
        counts['negative_resolved']+=1;z=screen(r['ocr']);counts['negative_windows']+=z['windows']
        if z['qualifying']:neg.append(dict(image=im,**z))
assert all(x['image'] not in bad and x['image'] not in cat for x in records)
records.sort(key=lambda r:r['hits'][0]['margin'],reverse=True)
out=dict(training_words=training_words,training_windows=len(train_scores),threshold=threshold,counts=dict(counts),controls=controls,unlabelled_hit_images=len(records),negative_hit_images=len(neg),records=records,negative=neg,input_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (catp,metap,ocrp)},rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,limits='Corpus-derived language model, not an independent cipher key. Controls known before this test. All windows overlap; no OCR proof.')
(P/'abbrev-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
def compact(z):return {**z,'hits':z['hits'][:10]}
brief={k:v for k,v in out.items() if k not in ('records','negative','controls')}
brief['controls']={im:{t:compact(z) for t,z in d.items()} for im,d in controls.items()}
brief['records']=[compact(z) for z in records[:30]]
brief['negative_examples']=[compact(z) for z in neg[:5]]
print('ABBREV_JSON='+json.dumps(brief,ensure_ascii=False,sort_keys=True))
