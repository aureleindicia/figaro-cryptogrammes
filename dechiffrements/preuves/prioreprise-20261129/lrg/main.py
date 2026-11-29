"""Joint monoalphabetic attack on eight manually transcribed LRG notices.
Train on first six, predict two held-out notices; never tune on held-out text.
Separate KSV exploratory attack. All computation on remote Kaggle CPU.
"""
import collections as C,concurrent.futures as F,hashlib,json,math,os,re,subprocess,time,unicodedata as U
from pathlib import Path
import numpy as np
ROOT=Path('/kaggle/input');OUT=Path('/kaggle/working');TMP=Path('/tmp/figaro_lrg_joint');TMP.mkdir(exist_ok=True);T=time.time()
rows=[('18790808-LGR','v423b265041g76f412g966c723h816114206160b74336165d760651p6536189j8974182'),('18790816-LRG','041c80p723g687g636314v6c082j60655926b649c89pv423p431763b265160b743364v6c40897'),('18790829-LRG','p47317651647c1ch85p765d76b4253m67ch49ds87d76m6d6c25142m616mb74336165d76m651'),('18790902-LRG','7h9m6p47399606178236c72347c4ch85p8316'),('18790915-LRG','m67c2b85560611763b4253f851m40763164c4936g687g63m655926142m616mb74336m2006f823'),('18790925-LRG','176325992616p4376c9061176d6p92306h921176mb06193823m404d6v423b2656c72347c4ch85'),('18791005-LRG','76c90611763v42b2656c72p4723m200b42367'),('18800705-LRG','v4ch67ch67061176p831676314516')]
ksv=[('18850716-KSV','pndbofpsvvtvkcrvtwqnvdffipskcufgfguvupgtftffqtofft')]
def norm(s):return ''.join(c for c in U.normalize('NFKD',str(s).lower().replace('œ','oe').replace('æ','ae')) if 'a'<=c<='z')
def jl(n):return [json.loads(l) for l in next(ROOT.rglob(n)).read_text().splitlines() if l.strip()]
texts=list(dict.fromkeys([norm(r['texte_clair']) for r in jl('annonces.jsonl') if r['statut_source']=='resolus' and r.get('texte_clair')]+[norm(r['clair_litteral']) for r in jl('lectures.jsonl') if r['niveau']=='confirme']))
Q=np.full(26**4,.15);tri=np.full(26**3,.3)
for s in texts:
 a=np.array([ord(c)-97 for c in s],dtype=np.int64)
 if len(a)>3:np.add.at(Q,((a[:-3]*26+a[1:-2])*26+a[2:-1])*26+a[3:],1)
 if len(a)>2:np.add.at(tri,(a[:-2]*26+a[1:-1])*26+a[2:],1)
# Interpolated conditional log score; smooth to shorter suffix distribution.
q=Q.reshape(-1,26);t=tri.reshape(-1,26);prob=q/q.sum(axis=1,keepdims=True);low=t/t.sum(axis=1,keepdims=True);weight=q.sum(axis=1,keepdims=True)/(q.sum(axis=1,keepdims=True)+15);Q=np.log(weight*prob+(1-weight)*low[np.arange(26**3)%(26**2)]).ravel();Q.astype('<f8').tofile(TMP/'model.bin')
CPP=r'''
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <vector>
using namespace std;
struct Factor{array<int,4> a;int n;};
int main(int argc,char**argv){
 if(argc!=7)return 2;ifstream m(argv[1],ios::binary);vector<double> q(26*26*26*26);m.read((char*)q.data(),q.size()*sizeof(double));if(!m)return 3;
 ifstream f(argv[2]);string s;map<array<int,4>,int> counts;while(f>>s){for(int j=0;j+3<(int)s.size();j++){array<int,4> a={s[j]-'a',s[j+1]-'a',s[j+2]-'a',s[j+3]-'a'};counts[a]++;}}
 vector<Factor> factors;array<vector<int>,26> incident;for(auto [a,n]:counts){int id=factors.size();factors.push_back({a,n});auto b=a;sort(b.begin(),b.end());for(int j=0;j<4;j++)if(!j||b[j]!=b[j-1])incident[b[j]].push_back(id);}
 vector<int> pairs[26][26];for(int x=0;x<26;x++)for(int y=0;y<26;y++){set_union(incident[x].begin(),incident[x].end(),incident[y].begin(),incident[y].end(),back_inserter(pairs[x][y]));}
 mt19937 rng(stoul(argv[3]));uniform_real_distribution<double>u(0,1);uniform_int_distribution<int>d(0,25);int restarts=stoi(argv[4]),steps=stoi(argv[5]);bool hom=stoi(argv[6]);array<int,26> k;vector<double> cache(factors.size());map<string,double> winners;
 auto eval=[&](int j){auto a=factors[j].a;return factors[j].n*q[((k[a[0]]*26+k[a[1]])*26+k[a[2]])*26+k[a[3]]];};
 auto penalty=[&](){if(!hom)return 0.;array<int,26> n{};for(int j=0;j<26;j++)if(!incident[j].empty())n[k[j]]++;double p=0;for(int x:n)if(x>1)p+=3.0*(x-1)*(x-1);return p;};
 for(int r=0;r<restarts;r++){for(int x=0;x<26;x++)k[x]=x;shuffle(k.begin(),k.end(),rng);double v=0;for(int j=0;j<(int)factors.size();j++)v+=(cache[j]=eval(j));double pen=penalty(),best=v-pen;array<int,26> bk=k;
 for(int st=0;st<steps;st++){int x=d(rng),y=d(rng);if(x==y)continue;bool replace=hom&&u(rng)<.30;int old=k[x];if(replace)k[x]=d(rng);else swap(k[x],k[y]);auto &affected=replace?incident[x]:pairs[x][y];double delta=0;for(int j:affected)delta+=eval(j)-cache[j];double pn=penalty();double diff=delta+pen-pn;double temp=8.*(1.-double(st)/steps)+.12;
 if(diff>=0||u(rng)<exp(diff/temp)){v+=delta;pen=pn;for(int j:affected)cache[j]=eval(j);if(v-pen>best){best=v-pen;bk=k;}}else{if(replace)k[x]=old;else swap(k[x],k[y]);}}
 string key;for(int j=0;j<26;j++)key+=incident[j].empty()?'?':char('a'+bk[j]);auto it=winners.find(key);if(it==winners.end()||best>it->second)winners[key]=best;}
 vector<pair<double,string>> out;for(auto [key,v]:winners)out.push_back({v,key});sort(out.rbegin(),out.rend());cout.precision(12);for(int i=0;i<min(16,(int)out.size());i++)cout<<out[i].first<<'\t'<<out[i].second<<'\n';
}
'''
(TMP/'solver.cpp').write_text(CPP);subprocess.run(['g++','-O3','-std=c++17',str(TMP/'solver.cpp'),'-o',str(TMP/'solver')],check=True)
ABC='abcdefghijklmnopqrstuvwxyz';cases=[]
for name,rr,train in [('LRG',rows,6),('KSV',ksv,1)]:
 alphabet=''.join(sorted(set(''.join(x[1] for x in rr[:train]))));assert len(alphabet)<=26
 tr={c:ABC[i] for i,c in enumerate(alphabet)};path=TMP/(name+'.txt');path.write_text('\n'.join(''.join(tr[c] for c in s) for _,s in rr[:train])+'\n')
 for hom in (0,1):
  for seed in range(4 if name=='LRG' else 2):cases.append((name,rr,train,alphabet,path,hom,20261129+seed,200 if name=='LRG' else 100,40000 if name=='LRG' else 30000))
def run(case):
 name,rr,train,alphabet,path,hom,seed,restarts,steps=case
 p=subprocess.run([str(TMP/'solver'),str(TMP/'model.bin'),str(path),str(seed),str(restarts),str(steps),str(hom)],capture_output=True,text=True,check=True,timeout=3600)
 candidates=[]
 for line in p.stdout.splitlines():
  v,key=line.split('\t');k=dict(zip(alphabet,key));pred=[dict(id=i,partition='train' if j<train else 'holdout',cipher=s,plain=''.join(k.get(c,'?') for c in s)) for j,(i,s) in enumerate(rr)];candidates.append(dict(score=float(v),mapping=k,projections=pred))
 return dict(name=name,seed=seed,homophonic=bool(hom),restarts=restarts,steps=steps,moves=restarts*steps,alphabet=alphabet,candidates=candidates)
results=[]
with F.ThreadPoolExecutor(max_workers=4) as pool, (OUT/'joint_results.jsonl').open('w') as f:
 for job in F.as_completed([pool.submit(run,c) for c in cases]):
  r=job.result();results.append(r);f.write(json.dumps(r)+'\n');f.flush();print(r['name'],r['seed'],r['homophonic'],r['candidates'][0]['score'],round(time.time()-T,1),flush=True)
(OUT/'summary.json').write_text(json.dumps(dict(documents=len(texts),cases=len(results),moves=sum(r['moves'] for r in results),seconds=time.time()-T,limits='Models are conjectural. Manual transcription provisional; held-out LRG texts not used in score; KSV single text no independent holdout. No automatic promotion.'),indent=2))
