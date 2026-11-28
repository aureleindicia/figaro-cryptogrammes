from pathlib import Path
import collections as C,csv,json,re,unicodedata as U,hashlib,itertools
P=Path(__file__).parent
def read(n):return (P/n).read_text()
def rows(n):return list(csv.DictReader(read(n).splitlines(),delimiter='\t'))
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.upper().replace('Œ','OE').replace('ß','SS')) if not U.combining(c))
def lemma(s):return norm(s.split(' (')[0])
def pattern(s):
 d={};return tuple(d.setdefault(x,len(d)) for x in s)
def aim():
 out=[]
 for fn in ('aim-original.json','aim-extended.json'):
  for date,rr in json.loads(read(fn))['ads'].items():
   for a in rr:
    c=a.get('coord',a.get('coordinate'))
    if '?' not in c:continue
    sides=[k for k,v in a['reading'].items() if lemma(v)==lemma(a['reference_lemma'])]
    out.append(dict(date=date,coord=c,reading=a['reading'],reference=a['reference_lemma'],matching=sides))
 out.sort(key=lambda r:r['date'])
 assert len(out)==14
 return dict(records=out,counts=dict(C.Counter('/'.join(r['matching']) for r in out)),distinct=dict(C.Counter('/'.join(s) for s in { (r['coord'],tuple(r['matching'])) for r in out} if False)) if False else len({r['coord'] for r in out}),calibration_left=sum(r['matching']==['.'] for r in out if r['date']<'18820901'),october=[r for r in out if r['date']>='18820901'])
def m1():
 rr=rows('m1.tsv');assert len(rr)==69
 p=re.compile(r'(?<![A-Za-z])(?:(a[.\s]*(?:de|d)[.\s]*)?)n[.\s]*c[.\s]*b(?![A-Za-z])',re.I)
 out=[]
 for r in rr:
  t=r['transcription']
  for m in p.finditer(t):
   raw=m.group(); letters=re.sub('[^a-z]','',raw.lower()); out.append(dict(date=r['image'],form=raw,kind='ADNCB' if m.group(1) else 'NCB',compact=raw.isalpha(),context=t[max(0,m.start()-55):m.end()+55],sha256=r['sha256']))
 return dict(records=out,counts=dict(C.Counter(x['kind'] for x in out)),early=[x for x in out if x['date']<'18890901'],late=[x for x in out if x['date']>='18890901'])
def mig():
 rr=[r for n in ('mig87.tsv','mig88.tsv','mig89.tsv','bma.tsv') for r in rows(n)]
 assert len(rr)==147, len(rr)
 # Distinguish digit runs from printed separators. Only exact transcription
 # strings; do not infer missing punctuation or treat a period as a word.
 seen={}
 for r in rr:
  s=r['transcription']; groups=tuple(re.findall(r'\d+',s));sig=r['image'].split('-')[-1]
  if not groups:continue
  # first seen segmentation for concatenated digits, separately by signature
  seen.setdefault(''.join(groups),{}).setdefault(sig,[]).append(dict(image=r['image'],groups=groups,text=s,sha256=r['sha256']))
 cross=[]
 for k,v in seen.items():
  if 'MIG' in v and 'BMA' in v:
   cross.append(dict(body=k,mig=v['MIG'],bma=v['BMA'],same_groups=any(a['groups']==b['groups'] for a in v['MIG'] for b in v['BMA'])))
 # Prospective dictionary of exact printed groups in MIG only, score BMA
 # coverage vs reverse (not literal semantic evidence).
 groups_by={s:C.Counter(g for r in rr if r['image'].endswith('-'+s) for g in re.findall(r'\d+',r['transcription'])) for s in ('MIG','BMA')}
 return dict(cross=cross,transfer={s:{'occurrences':sum(a.values()),'seen_in_other':sum(n for g,n in a.items() if g in groups_by[other]),'unseen':sorted(g for g in a if g not in groups_by[other])} for s,other in [('BMA','MIG'),('MIG','BMA')] for a in [groups_by[s]]})
A=[[20,7,3,5,2,1],[15,2,14,20,2],[3,2,8,6,3,7,1,2,24],[20,7,14],[12,7,14,8],[7,9],[20,7,3,2]]
B=[[19,24,7,4,2,7,8],[19,5,8,2],[6,13,7,3,6,1]]
D=[[23,5,9,14],[15,7,14,20,2]]
def lexicon(path):
 b=Path(path).read_bytes(); words=set()
 for w in b.decode('utf-8','replace').splitlines():
  w=norm(w)
  if re.fullmatch('[A-Z]+',w) and len(w)<=20:words.add(w)
 return words,dict(path=path,sha256=hashlib.sha256(b).hexdigest(),words=len(words),bytes=len(b))
def solve(words,groups,holdout=(),prefix=False):
 bank=C.defaultdict(set)
 for w in words:
  bank[pattern(w)].add(w)
  if prefix:
   for n in range(3,min(10,len(w))):bank[pattern(w[:n])].add(w[:n])
 G=list(map(tuple,groups)); H=list(map(tuple,holdout))
 pools={g:sorted(bank[pattern(g)]) for g in G+H}
 def compatible(g,w,k,rev):return all((n not in k or k[n]==c) and (c not in rev or rev[c]==n) for n,c in zip(g,w))
 count=nodes=0;truncated=False;out=[];matches=0
 def walk(todo,k,rev):
  nonlocal nodes,count,truncated,matches
  if nodes>=300000 or count>=10000:truncated=True;return
  nodes+=1
  if not todo:
   count+=1
   projections=[''.join(k.get(n,'?') for n in g) for g in H]
   good=all(any(compatible(g,w,k,rev) for w in pools[g]) for g in H)
   # Check holdout jointly, but do not change frozen mapping.
   def extend(i,kk,rr):
    if i==len(H):return True
    g=H[i]
    for w in pools[g]:
     if compatible(g,w,kk,rr):
      ext=dict(zip(g,w))
      if extend(i+1,kk|ext,rr|{c:n for n,c in ext.items()}):return True
    return False
   good=good and extend(0,k,rev)
   matches+=good
   if len(out)<10 or (good and sum(x['compatible_holdout'] for x in out)<10):
    out.append(dict(train=[''.join(k[n] for n in g) for g in G],holdout=projections,compatible_holdout=good,key=k))
   return
  options=[(g,[w for w in pools[g] if compatible(g,w,k,rev)]) for g in todo]
  g,ws=min(options,key=lambda z:(len(z[1]),-len(z[0]),z[0]))
  for w in ws:
   ext=dict(zip(g,w));walk([x for x in todo if x!=g],k|ext,rev|{c:n for n,c in ext.items()})
   if truncated:return
 walk(G,{},{});return dict(nodes=nodes,solutions=count,truncated=truncated,holdout_compatible=matches,candidate_counts=[len(pools[g]) for g in G],examples=out)
def pair(words):
 idx=C.defaultdict(list)
 for w in words:
  if len(w)==5 and pattern(w)==pattern(A[1]):idx[w[0]+w[2:]].append(w)
 ans=[]
 for k,v in idx.items():
  for a in v:
   for b in sorted(words_by_tail.get(k,[])):
    if pattern(b)==pattern(D[1]) and a[1]!=b[1] and b[1] not in a:
     ans.append((a,b))
 return sorted(ans)
if __name__=='__main__':
 result=dict(aim=aim(),m1=m1(),mig=mig(),sources={p.name:{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in P.iterdir() if p.suffix in ('.tsv','.json')})
 banks={};manifest=[]
 for name,file in [('fr','/usr/share/dict/french'),('de-old','/usr/share/dict/ogerman'),('de-new','/usr/share/dict/ngerman'),('en','/usr/share/dict/american-english')]:
  if not Path(file).is_file():raise RuntimeError('missing '+file)
  banks[name],m=lexicon(file);manifest.append(m)
 banks['mixed']=set.union(*banks.values())
 result['lexicons']=manifest;result['opq']={}
 for lang,words in banks.items():
  words_by_tail=C.defaultdict(list)
  for w in words:
   if len(w)==5:words_by_tail[w[0]+w[2:]].append(w)
  pairs=pair(words)
  result['opq'][lang]=dict(pair_count=len(pairs),pairs=pairs[:100],strict=solve(words,A+B,D),joint_pair=solve(words,[A[1],D[1]],A[:1]+A[2:]+B+D[:1]))
 # Prefix branch only if strict joint has no survivor; avoid unbounded exploration.
 result['opq']['mixed']['prefix']=solve(banks['mixed'],A+B,D,prefix=True)
 print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True))
