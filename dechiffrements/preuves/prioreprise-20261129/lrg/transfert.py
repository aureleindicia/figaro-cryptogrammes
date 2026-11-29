import json,re,math,collections as C,unicodedata as U,time
from pathlib import Path
T=time.time();ROOT=Path('/kaggle/input');OUT=Path('/kaggle/working')
def jl(n):return [json.loads(l) for l in next(ROOT.rglob(n)).read_text().splitlines() if l.strip()]
def norm(s):return ''.join(c for c in U.normalize('NFKD',str(s).lower().replace('œ','oe')) if not U.combining(c))
meta=jl('annonces.jsonl');cat=jl('lectures.jsonl');old=jl('ocr.jsonl');prev=jl('individual_results.jsonl');known={r['image'] for r in cat};lrg={r['image'] for r in meta if '-LRG.' in r['image'] or '-LGR.' in r['image']}
V=C.Counter(w for r in meta if r['statut_source']=='resolus' and r.get('texte_clair') for w in re.findall('[a-z]+',norm(r['texte_clair'])))
V.update(w for r in cat if r['niveau']=='confirme' for w in re.findall('[a-z]+',norm(r['clair_litteral'])))
W={w:math.log1p(f)+.8*len(w)-3 for w,f in V.items() if len(w)>=3 and f>=2 and len(set(w))>=3};table=str.maketrans('0123456789','ltisanerou')
def seg(s):
 n=len(s);dp=[(-1e9,0,[])]*(n+1);dp[0]=(0,0,[])
 for i in range(n):
  sc,cov,p=dp[i]
  if sc-3>dp[i+1][0]:dp[i+1]=(sc-3,cov,p+[s[i]])
  for j in range(i+3,min(n,i+18)+1):
   w=s[i:j]
   if w in W and sc+W[w]>dp[j][0]:dp[j]=(sc+W[w],cov+len(w),p+[w])
 return dp[-1]
raw=C.defaultdict(list)
for r in old:raw[r['image']].append(('old_ocr',r['ocr']))
for r in prev:raw[r['image']].extend((src,s) for src,s in r.get('ocr',[]) if src not in ('old_ocr','ocr_error'))
results=[];tests=0;scan_count=0
for i,rs in raw.items():
 if i in known or i in lrg:continue
 scan_count+=1;out={}
 for src,s in rs:
  for line in norm(s).splitlines():
   toks=re.findall('[a-z0-9]+',line)
   for k in range(len(toks)):
    for z in range(k+1,min(k+12,len(toks))+1):
     ct=''.join(toks[k:z]);n=len(ct);d=sum(c.isdigit() for c in ct)
     if n<12 or n>180 or d<6 or d/n<.28:continue
     pt=ct.translate(table);score,cov,p=seg(pt);tests+=1
     ws=[w for w in p if w in W];ratio=cov/n
     if ratio<.58 or len(set(ws))<2 or cov<12:continue
     e=dict(image=i,source=src,cipher=' '.join(toks[k:z]),plain=pt,segments=' '.join(p),score=score,coverage=ratio,digits=d,distinct=len(set(ws)))
     if pt not in out or score>out[pt]['score']:out[pt]=e
 if out:results.extend(sorted(out.values(),key=lambda x:-x['score'])[:4])
results.sort(key=lambda x:-x['score']);(OUT/'transfer_candidates.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));(OUT/'summary.json').write_text(json.dumps(dict(scanned=scan_count,tests=tests,candidates=len(results),unique_ads=len({r['image'] for r in results}),seconds=time.time()-T),indent=2));print('DONE',scan_count,tests,len(results),flush=True)
