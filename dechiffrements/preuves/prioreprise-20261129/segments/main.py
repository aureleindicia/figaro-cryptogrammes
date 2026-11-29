"""Localize encrypted spans instead of scoring whole mixed notices. Remote only.
No automatic validation. Independently transfer known keys and search new monoalphabetic candidates.
"""
import collections as C, csv,json,math,os,re,unicodedata as U,time,itertools
from pathlib import Path
import numpy as np
import subprocess
from concurrent.futures import ProcessPoolExecutor,as_completed
OUT=Path('/kaggle/working');ROOT=Path('/kaggle/input');T=time.time()
def loc(n):return next(ROOT.rglob(n))
def jl(p):return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
def norm(s):return ''.join(c for c in U.normalize('NFKD',str(s).lower().replace('œ','oe').replace('æ','ae')) if not U.combining(c))
def words(s):return re.findall('[a-z]+',norm(s))
ABC='abcdefghijklmnopqrstuvwxyz';A25=ABC.replace('w','')
prev=jl(loc('individual_results.jsonl'));assert len(prev)==621
exclude={r['image'] for r in prev}
closed={'18891101-VE3','18900701-VE3','18901026-VE3','18910611-VE3','18911226-VE3','18920721-VE3','18830725','18980903-FFCC','18790915-OR','18760206-bonjour','18760213-bonjour','18851020-22','18901018-222','18901101-222','18880803-930','18900709-Po','18900619-GEO','18991014-P','18990802-SB26'}
meta={r['image']:r for r in jl(loc('annonces.jsonl'))};cat=jl(loc('lectures.jsonl'))
corpus=list(dict.fromkeys([norm(r['texte_clair']) for i,r in meta.items() if i not in exclude and r.get('texte_clair') and r.get('statut_source')=='resolus']+[norm(r['clair_litteral']) for r in cat if r['niveau']=='confirme' and r['image'] not in exclude]))
V=C.Counter(w for s in corpus for w in words(s)); W={w:math.log1p(f)+.38*len(w) for w,f in V.items() if len(w)>=4 and f>=2 and len(set(w))>=3}
Q=np.full(26**4,.15)
for s in corpus:
 a=np.array([ord(c)-97 for c in ''.join(words(s))],dtype=np.int64)
 if len(a)>3:np.add.at(Q,((a[:-3]*26+a[1:-2])*26+a[2:-1])*26+a[3:],1)
Q=np.log(Q/Q.sum())
# Deterministic known word matching; suppress short repeats and isolated accidental words.
def span_score(ws):
 return sum(W.get(w,0) for w in ws),sum(len(w) for w in ws if w in W),len(set(w for w in ws if w in W))
def shift(ws,a,k):
 tr=str.maketrans(a,a[k:]+a[:k]);return [w.translate(tr) for w in ws]
def periodic(ws,a,key,phase=0):
 j=phase;out=[]
 for w in ws:
  t=''
  for c in w:
   t+=a[(a.index(c)-key[j%len(key)])%len(a)] if c in a else '?';j+=1
  out.append(t)
 return out
CPP=r'''
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 if(argc!=4)return 2;ifstream f(argv[1],ios::binary);vector<double> q(26*26*26*26);f.read((char*)q.data(),q.size()*sizeof(double));if(!f)return 3;
 string s=argv[2];vector<int>a;for(char c:s){if(c<'a'||c>'z')return 4;a.push_back(c-'a');}
 mt19937 rng(stoul(argv[3]));uniform_real_distribution<double>u(0,1);uniform_int_distribution<int>d(0,25);
 array<int,26> k,bk;for(int x=0;x<26;x++)k[x]=x;double best=-1e30;
 auto score=[&](){double v=0;for(size_t j=0;j+3<a.size();j++)v+=q[((k[a[j]]*26+k[a[j+1]])*26+k[a[j+2]])*26+k[a[j+3]]];return v;};
 for(int r=0;r<40;r++){shuffle(k.begin(),k.end(),rng);double v=score();for(int st=0;st<18000;st++){int x=d(rng),y=d(rng);swap(k[x],k[y]);double p=score(),temp=5.*(1.-double(st)/18000)+.12;if(p>=v||u(rng)<exp((p-v)/temp))v=p;else swap(k[x],k[y]);if(v>best){best=v;bk=k;}}}
 cout.precision(12);cout<<best<<'\n';for(int x:bk)cout<<char('a'+x);cout<<'\n';return 0;
}
'''
TMP=Path('/tmp/figaro_spans_native');TMP.mkdir(exist_ok=True)
(TMP/'anneal.cpp').write_text(CPP);Q.astype('<f8').tofile(TMP/'model.bin')
subprocess.run(['g++','-O3','-std=c++17',str(TMP/'anneal.cpp'),'-o',str(TMP/'anneal')],check=True)
def anneal(a,q,restarts,steps,seed):
 s=''.join(ABC[x] for x in a);r=subprocess.run([str(TMP/'anneal'),str(TMP/'model.bin'),s,str(seed)],capture_output=True,text=True,timeout=120,check=True);v,k=r.stdout.splitlines();return float(v),np.array([ord(c)-97 for c in k])
def scan(r):
 i=r['image'];s=Path(i).stem;res=[];n=0;long=[]
 if s in closed:return {'image':i,'closed':True,'spans':[],'anneal':[],'tests':0}
 for source,raw in r.get('ocr',[]):
  if source=='ocr_error':continue
  # Keep original word boundaries and exact offsets. Digits mark span boundaries.
  for line in norm(raw).splitlines():
   ws=re.findall('[a-z0-9]+',line)
   if len(ws)<2:continue
   for start in range(len(ws)):
    if not ws[start].isalpha():continue
    w=[]
    for z in range(start,min(len(ws),start+14)):
     if not ws[z].isalpha():break
     w.append(ws[z]);ln=sum(map(len,w))
     if ln>110:break
     if ln<13 or len(w)<2 or len(set(''.join(w)))<6:continue
     orig,_,_=span_score(w)
     for a in (A25,ABC):
      if any(c not in a for c in ''.join(w)):continue
      for k in range(1,len(a)):
       p=shift(w,a,k);v,c,d=span_score(p);n+=1
       if d>=2 and c>=12 and c/ln>=.55 and v>orig+5:
        res.append(dict(source=source,cipher=' '.join(w),plain=' '.join(p),key=f'caesar:{len(a)}:{k}',score=v-orig,coverage=c/ln,distinct=d))
      for key,ks in [('CEAD',(2,4,0,3)),('ECAD',(4,2,0,3))]:
       for ph in range(4):
        p=periodic(w,a,ks,ph);v,c,d=span_score(p);n+=1
        if d>=2 and c>=12 and c/ln>=.55 and v>orig+5:res.append(dict(source=source,cipher=' '.join(w),plain=' '.join(p),key=f'{key}:{len(a)}:{ph}',score=v-orig,coverage=c/ln,distinct=d))
   # Long alphabetic strings: word separators may be absent, but no digit removal.
   for w in ws:
    if 32<=len(w)<=220 and len(set(w))>=10:long.append((source,w))
 # preserve best independent strings, not 20 near duplicates
 uniq={}
 for x in res:
  k=(x['key'],x['plain']);
  if k not in uniq or x['score']>uniq[k]['score']:uniq[k]=x
 best=sorted(uniq.values(),key=lambda x:-(x['score']+x['coverage']*4))[:12]
 aa=[]
 for source,w in list(dict.fromkeys(long))[:3]:
  a=np.array([ord(c)-97 for c in w],dtype=np.int64);v,k=anneal(a,Q,40,18000,int(i[:4])+len(w));p=''.join(ABC[x] for x in k[a]);aa.append(dict(source=source,cipher=w,plain=p,score=float(v/(len(w)-3)),key=''.join(ABC[x] for x in k),moves=720000));n+=720000
 return dict(image=i,spans=best,anneal=aa,tests=n,closed=False)
if __name__=='__main__':
 with (OUT/'spans.jsonl').open('w') as f:
  for j,row in enumerate(prev,1):
   try:r=scan(row)
   except Exception as e:r=dict(image=row['image'],error=repr(e),tests=0,spans=[],anneal=[])
   f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush()
   if j%50==0:print(j,time.time()-T,flush=True)
 rows=jl(OUT/'spans.jsonl');assert len(rows)==621
 cand=[dict(image=r['image'],**c) for r in rows for c in r['spans']];cand.sort(key=lambda x:-x['score']);aa=[dict(image=r['image'],**c) for r in rows for c in r['anneal']];aa.sort(key=lambda x:-x['score'])
 (OUT/'span_candidates.json').write_text(json.dumps(cand,ensure_ascii=False,indent=2));(OUT/'substitution_candidates.json').write_text(json.dumps(aa,ensure_ascii=False,indent=2));(OUT/'summary.json').write_text(json.dumps(dict(rows=len(rows),closed=sum(r.get('closed',False) for r in rows),tests=sum(r['tests'] for r in rows),span_candidates=len(cand),annealed=len(aa),errors=[r for r in rows if 'error' in r],seconds=time.time()-T),indent=2));print('DONE',len(cand),len(aa),flush=True)
