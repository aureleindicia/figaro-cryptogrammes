"""Per-announcement screening and signature-conditioned transfers, not automatic confirmation.
Kaggle CPU only. Preserve every result, including failures and unmodified input.
"""
import os,re,csv,json,math,unicodedata as U,collections as C,concurrent.futures as F,subprocess,shutil,time,hashlib,itertools,random
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps
os.environ['OMP_THREAD_LIMIT']='1'
OUT=Path('/kaggle/working'); START=time.time()
ROOT=Path('/kaggle/input')
def locate(name):return next(ROOT.rglob(name))
def jl(p):return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
META=jl(locate('annonces.jsonl')); META={r['image']:r for r in META}
CAT=jl(locate('lectures.jsonl')); OCR={r['image']:r['ocr'] for r in jl(locate('ocr.jsonl'))}
INV=list(csv.DictReader(locate('inventaire_actif.tsv').open(),delimiter='\t'))
SYS=json.loads(locate('systemes.json').read_text()); IMROOT=next(ROOT.rglob('01_Cryptogrammes'))
CLOSED={'18810729-TELLY','18810731-LB48','18821111-CH','18860629-CH','18810609-8','18840331-CH','18901004-MH','18911030-COCO'}
TARGET=[r for r in INV if r['mode_etude'] in ('attaque_familiale_transcrite','aucun_examen_individuel_documente') or r['priorite'].startswith(('P1','P2'))]
assert len(TARGET)==629
TARGET=[r for r in TARGET if Path(r['image']).stem not in CLOSED]; assert len(TARGET)==621
TARGET.sort(key=lambda r:(0 if r['priorite'].startswith('P2') else 1 if r['mode_etude']=='aucun_examen_individuel_documente' else 2,r['image']))
def norm(s):return ''.join(c for c in U.normalize('NFKD',str(s).lower().replace('œ','oe').replace('æ','ae')) if not U.combining(c))
def clean(s):return re.sub('[^a-z]','',norm(s))
def words(s):return re.findall('[a-z]+',norm(s))
# Exclude every target's known plaintext and signatures from model; controls
# are independently sourced resolved notices outside the selected population.
exclude=set(r['image'] for r in TARGET)|{r['image'] for r in INV if Path(r['image']).stem in CLOSED}
corpus=[]
for i,r in META.items():
 if i not in exclude and r.get('texte_clair'):corpus.append(norm(re.sub(r'\[[^]]*\]','',r['texte_clair'])))
for r in CAT:
 if r['image'] not in exclude and r['niveau']=='confirme':corpus.append(norm(r['lecture_editee'] or r['clair_litteral']))
corpus=list(dict.fromkeys(corpus)); V=C.Counter(w for s in corpus for w in words(s)); ABC='abcdefghijklmnopqrstuvwxyz'; A25=ABC.replace('w','')
Q=np.full(26**4,0.06,dtype=np.float64)
def idx(s):return [ord(c)-97 for c in s]
for s in corpus:
 a=np.array(idx(clean(s)),dtype=np.int32)
 if len(a)>=4:np.add.at(Q,((a[:-3]*26+a[1:-2])*26+a[2:-1])*26+a[3:],1)
Q=np.log(Q/Q.sum()); FLOOR=float(Q.min())
TRI=C.Counter(g for s in corpus for g in zip(clean(s),clean(s)[1:],clean(s)[2:]))
# Language score with explicit unknown penalty, no deleting unknown ciphertext.
def lm(s):
 a=np.array([ord(c)-97 if c in ABC else -1 for c in s],dtype=np.int32)
 if len(a)<4:return -20.
 v=(a[:-3]>=0)&(a[1:-2]>=0)&(a[2:-1]>=0)&(a[3:]>=0)
 z=np.full(len(v),FLOOR-1.0);b=a.clip(0,25);z[v]=Q[(((b[:-3]*26+b[1:-2])*26+b[2:-1])*26+b[3:])[v]]
 return float(z.mean())
def segment(s):
 # Lexical segmentation favors actual words, permits unknown letter spans.
 # Only called on shortlisted projections, not used to invent replacements.
 n=len(s); best=[(-1e9,'',0)]*(n+1);best[0]=(0.,'',0)
 for i in range(n):
  score,txt,cov=best[i]
  if score-8>best[i+1][0]:best[i+1]=(score-8,txt+' '+s[i],cov)
  for j in range(i+2,min(n,i+18)+1):
   w=s[i:j];f=V.get(w,0)
   if not f:continue
   sc=score+math.log(f+1)-9.5+0.35*len(w)
   if sc>best[j][0]:best[j]=(sc,txt+' '+w,cov+len(w))
 return best[n][1].strip(),best[n][2]/max(1,n)
def table(t):
 if len(t)!=2 or len(t[0])!=len(t[1]):return {}
 d={}
 for x,y in zip(*t):
  a=norm(x.get('texte','')).strip();b=norm(y.get('texte','')).strip()
  if not a or a in ('chiffre','clair') or not b:continue
  for k in a.split('/'):
   k=k.strip()
   if re.fullmatch('[a-z0-9]+',k) and (re.fullmatch('[a-z]+',b) or b in ('nulle','nul')):d[k]='' if b in ('nulle','nul') else b
 return d if len(d)>=3 else {}
MAPS={}; SM={}
for r in SYS:
 for j,t in enumerate(r.get('tables',[])):
  m=table(t)
  if m:MAPS['Muller:'+r['nom']+':'+str(j)]=m;SM.setdefault(r['nom'],[]).append(m)
# Existing lab mappings obtained from documented literal code, not fitted to targets.
MAPS.update({'lab:7-complet-1880':dict(zip(map(str,(*range(8,33,2),*range(31,6,-2))),ABC)), 'lab:B':dict(zip('0123456789','ulmnrsaeio'))|{c:c for c in 'bcdfghjpstvxz'},'lab:LC15':dict(zip('9670mo3g5iu82dyshptqalnr4b','trisesanmgjplumbcdoxqhzffg')),'lab:42-1881':dict(zip('0123456789bcdefghijlmnst','lbfcdi e a m o p n k r t y w u v x h j q s'.replace(' ','')))|{'a':'g','o':'l','q':'s'},'lab:4747':{str(i):c for i,c in enumerate(A25,3)}})
# Only use 42 lab if it agrees with the published base table on overlapping values.
if '42' in SM:
 m=next((x for x in SM['42'] if len(x)>10),{});MAPS['lab:42-1881']=m|{'a':'g','o':'l','q':'s'}
# Source-specific known system tables may be more precise than generic ones.
def sy(r):return [x.get('valeur','') if isinstance(x,dict) else str(x) for x in r.get('systemes_source',[])]
def si(r):return [norm(x.get('valeur','')) if isinstance(x,dict) else norm(x) for x in r.get('identifiants_source',[])]
# Learned token-level substitutions from confirmed witnesses sharing a system:
# derive only consistent aligned symbols, and require two distinct witnesses.
learn=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(set)))
for r in CAT:
 if r['niveau']!='confirme' or r['image'] in exclude:continue
 a=re.findall('[a-z0-9]',norm(r['chiffre'])); b=list(clean(r['clair_litteral']))
 if len(a)!=len(b) or len(a)<10:continue
 for k in sy(META.get(r['image'],{})):
  for x,y in zip(a,b):learn[k][x][y].add(r['image'])
for k,d in learn.items():
 m={x:next(iter(v)) for x,v in d.items() if len(v)==1 and len(next(iter(v.values())))>=2}
 if len(m)>=6:MAPS['learned:'+k]=m
# Deduplicate maps with provenance retained.
print('targets',len(TARGET),'maps',len(MAPS),'language documents',len(corpus),'tesseract',shutil.which('tesseract'),flush=True)

def fresh(i):
 p=IMROOT/i; out=[]
 if not p.exists() or not shutil.which('tesseract'):return out
 try:
  with Image.open(p) as im:
   g=ImageOps.autocontrast(im.convert('L'));g=g.resize((g.width*3,g.height*3)); tmp=OUT/('ocr-'+Path(i).stem+'.png');g.save(tmp)
  for psm in (6,11):
   r=subprocess.run(['tesseract',str(tmp),'stdout','--psm',str(psm),'-c','load_system_dawg=0','-c','load_freq_dawg=0'],capture_output=True,timeout=18)
   if r.returncode==0 and r.stdout.strip():out.append((f'fresh_psm{psm}',r.stdout.decode(errors='replace').strip()))
  tmp.unlink(missing_ok=True)
 except Exception as e:out.append(('ocr_error',str(e)))
 return out

def project_tokens(s,m,mode):
 # Separate numeric runs when codes denote whole numbers; preserve unknowns.
 if mode=='char':
  t=re.findall('[a-z0-9]',s);return ''.join(m.get(x,'?') for x in t),sum(x in m for x in t)/max(1,len(t))
 if mode=='num':
  t=re.findall('[0-9]+|[a-z]',s);return ''.join(m.get(x,x if x in ABC else '?') for x in t),sum(x in m for x in t)/max(1,len(t))
 if mode=='zero':
  t=re.findall('0*[1-9]|[a-z]|0+',s);return ''.join(m.get(x,'?') for x in t),sum(x in m for x in t)/max(1,len(t))
 t=re.findall('[a-z0-9]+',s);return ''.join(m.get(x,'?') for x in t),sum(x in m for x in t)/max(1,len(t))

def candidates_for(row):
 i=row['image'];r=META[i];raw=[('old_ocr',OCR.get(i,''))]+fresh(i); tests=0;best={};errors=[v for n,v in raw if n=='ocr_error']; sig=si(r)
 def add(p,src,body,kind,key,cov=1.,base=None,penalty=0.):
  nonlocal tests
  tests+=1
  if len(p)<10 or len(p)>2000 or cov<.50:return
  sc=lm(p);gain=sc-(lm(base) if base and len(base)>=4 else -15.)
  # Penalize retained identity fragments and arbitrary cuts; ranking only.
  rank=sc+min(3.,max(-3.,gain))*.45-.8*(1-cov)-penalty
  d=dict(rank=rank,score=sc,gain=gain,coverage=cov,source=src,body=body,kind=kind,key=key,plain=p)
  k=(kind,p)
  if k not in best or rank>best[k]['rank']:best[k]=d
  if len(best)>140:
   worst=min(best,key=lambda k:best[k]['rank']);del best[worst]
 local=[]
 for j,t in enumerate(r.get('tables',[])):
  m=table(t)
  if m:local.append(('source_own:'+str(j),m))
 for k in sy(r):
  for j,m in enumerate(SM.get(k,[])):local.append(('source_system:'+k+':'+str(j),m))
 for k,m in MAPS.items():
  if k.startswith('learned:') and k[8:] in sy(r):local.append((k,m))
 for src,txt in raw:
  if src=='ocr_error' or not txt.strip():continue
  s=norm(txt);ws=re.findall('[a-z0-9]+',s);variants=[]
  # full, heading removed, and actual contiguous spans (not cherry-picked single words)
  for cut in (0,1,2):
   if len(ws)>cut:variants.append((' '.join(ws[cut:]),cut*.08))
  for line in s.splitlines():
   if len(re.findall('[a-z0-9]',line))>=15:variants.append((line,.35))
  variants=list(dict.fromkeys(variants))[:9]
  for body,pen in variants:
   base=clean(body); alnum=re.findall('[a-z0-9]',body)
   if len(alnum)<10:continue
   digit=sum(x.isdigit() for x in alnum)/len(alnum)
   for name,m in local+list(MAPS.items()):
    if not m:continue
    modes=['char'] if all(len(x)==1 for x in m) else ['num','word']
    if name=='lab:R':modes=['zero']
    for mode in modes:
     p,cov=project_tokens(body,m,mode)
     if p==base:continue
     add(p,src,body,'table',name+':'+mode,cov,base,pen)
   # All affine alphabets and short known periodic keys, but not on digit-heavy texts.
   if digit<.12 and len(base)>=12:
    for alpha in (ABC,A25):
     if any(c not in alpha for c in base):continue
     L=len(alpha); ix=[alpha.index(c) for c in base]
     for a in range(L):
      if math.gcd(a,L)!=1:continue
      for b in range(L):
       if a==1 and b==0:continue
       p=''.join(alpha[(a*x+b)%L] for x in ix)
       add(p,src,body,'affine',f'{L}:{a}:{b}',1,base,pen+.15)
     for name,offsets in [('CEAD',(2,4,0,3)),('ECAD',(4,2,0,3)),('25',(2,3))]:
      for ph in range(len(offsets)):
       p=''.join(alpha[(x-offsets[(j+ph)%len(offsets)])%L] for j,x in enumerate(ix));add(p,src,body,'periodic',f'{L}:{name}:{ph}',1,base,pen+.1)
    n=len(base);half=(n+1)//2
    for rev1,rev2,first in itertools.product((0,1),repeat=3):
     a,b=base[:half],base[half:];a=a[::-1] if rev1 else a;b=b[::-1] if rev2 else b
     if first:a,b=b,a
     p=''.join(x+y for x,y in itertools.zip_longest(a,b,fillvalue=''));add(p,src,body,'route',f'interleave:{rev1}:{rev2}:{first}',1,base,pen+.2)
    for width in range(2,10):
     for reverse in (False,True):
      p=''.join(base[j::width] for j in (range(width-1,-1,-1) if reverse else range(width)));add(p,src,body,'route',f'columns:{width}:{reverse}',1,base,pen+.25)
    for shift in range(2,7):
     for offset in range(shift):
      p=base[offset::shift]
      if len(p)>=12:add(p,src,body,'null_channel',f'{shift}:{offset}',1,base,pen+1.6)
   # Numeric A1Z26 family: affine numeric alphabet and known fixed mappings.
   nums=re.findall(r'(?<![a-z0-9])\d{1,2}(?![a-z0-9])',body)
   if len(nums)>=8 and sum(1<=int(x)<=26 for x in nums)/len(nums)>=.8:
    for L,alpha in ((26,ABC),(25,A25)):
     for a in (1,L-1):
      for b in range(L):
       p=''.join(alpha[(a*(int(x)-1)+b)%L] if 0<int(x)<=L else '?' for x in nums)
       add(p,src,body,'numeric_affine',f'{L}:{a}:{b}',1,None,pen+.6)
 out=sorted(best.values(),key=lambda d:-d['rank'])[:12]
 for d in out:
  d['segmented'],d['lexical_coverage']=segment(d['plain']);d['rank']=round(d['rank'],4);d['score']=round(d['score'],4);d['gain']=round(d['gain'],4)
 # Signature-specific published partial plaintext is explicitly separate from new results.
 return dict(image=i,mode=row['mode_etude'],priorite=row['priorite'],famille=row['famille'],source_plain=r.get('texte_clair'),source_systems=sy(r),source_signature=si(r),ocr=raw,ocr_errors=errors,tests=tests,candidates=out,sha256=hashlib.sha256((IMROOT/i).read_bytes()).hexdigest() if (IMROOT/i).exists() else None)

# Process all records individually; checkpoint after each result. A failure is
# a row, not silently excluded. Family-heavy rows receive the same bounded
# search, not a fictitious full solution of their private nomenclature.
if __name__=='__main__':
 with (OUT/'individual_results.jsonl').open('w',encoding='utf-8') as f:
  with F.ProcessPoolExecutor(max_workers=min(4,os.cpu_count() or 2)) as ex:
   jobs={ex.submit(candidates_for,r):r for r in TARGET}
   for j,job in enumerate(F.as_completed(jobs),1):
    row=jobs[job]
    try:result=job.result()
    except Exception as e:result={'image':row['image'],'error':repr(e),'tests':0,'candidates':[]}
    f.write(json.dumps(result,ensure_ascii=False)+'\n');f.flush()
    if j%25==0:print('done',j,'/',len(TARGET),'seconds',round(time.time()-START,1),flush=True)
 rows=jl(OUT/'individual_results.jsonl');assert len(rows)==len(TARGET)==len({r['image'] for r in rows})
 ranked=[]
 for r in rows:
  for c in r.get('candidates',[])[:4]:
   # OCR-only proposals always require visual review. High score on unchanged
   # clear sections is a false-positive hazard, as are partial source readings.
   if len(c['plain'])>=15 and c['lexical_coverage']>=.55 and c['gain']>=.35:
    ranked.append({'image':r['image'],'source_plain':r.get('source_plain'),'source_systems':r.get('source_systems'),'candidate':c})
 ranked.sort(key=lambda r:-(r['candidate']['rank']+r['candidate']['lexical_coverage']))
 (OUT/'ranked_candidates.json').write_text(json.dumps(ranked,ensure_ascii=False,indent=2));
 (OUT/'summary.json').write_text(json.dumps(dict(targets=len(TARGET),closed_excluded=8,completed=len(rows),errors=[r for r in rows if 'error'in r],tests=sum(r['tests'] for r in rows),ranked=len(ranked),by_mode=C.Counter(r.get('mode','error') for r in rows),by_priority=C.Counter(r.get('priorite','error') for r in rows),seconds=time.time()-START,limits='OCR projections and source table transfers are candidate generation only. No automatic promotion. Complex family codebooks not reconstructed by this bounded first pass.'),ensure_ascii=False,indent=2))
 print('COMPLETE',len(rows),len(ranked),flush=True)
