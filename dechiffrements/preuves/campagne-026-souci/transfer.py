from pathlib import Path
import collections as C, itertools, json, hashlib, re, sys
sys.path.insert(0,str(Path(__file__).parent.parent/'campagne-026-lexical'))
from historical_lexical import lexicon,pattern,solve,A,B,D
fr,fr_meta=lexicon('/usr/share/dict/french')
de,de_meta=lexicon('/usr/share/dict/ogerman')
en,en_meta=lexicon('/usr/share/dict/american-english')
mixed=fr|de|en
# Real facsimile transcriptions; no OCR, VTA, or unrelated target corpus.
JAN='KEYNQUA JNZQSLNA MKQ ZBNA JQFQU LUXHQDUA JNEG'.split()
APR6='JQFQU LUX'.split()
APR13='QLEF UXHQH'.split()
ads={
'18820112-SOUCI':{'sha256':'2b99d04f2dff8706ce4d9296fd9ef1ad284ec79c50c42529bd368bcb39888164','groups':JAN,'context':'Suis b. malheur, mais ne chang. jam.'},
'18820406':{'sha256':'6e8f1d4637f1f45c62856f3de634393eb0ab4c3fce59d4f7aa34fa5838d04964','groups':APR6,'context':'Pensée. Rap. vs lett. 25 nov. chan. jam.'},
'18820413':{'sha256':'de10159f0b9df1263fd7ca9f110620dfe36a155e5f8ecfa21e7e58cad2ca23d8','groups':APR13,'context':'Etes s. pitié souff. aff. m. ne chang. pas,'}}
def vig():
 # Derive only from JAN's 5-letter group, freeze, evaluate JAN remaining
 # words, APR6 and APR13. April13 phase is allowed to vary only in continuous model.
 def vals(w):return [ord(c)-65 for c in w]
 def decode(w,k,phase,sign):
  return ''.join(chr(65+(sign*x-k[(phase+i)%len(k)])%26) for i,x in enumerate(vals(w)))
 def proj(groups,k,phase,sign,reset):
  out=[]
  for w in groups:
   out.append(decode(w,k,phase,sign))
   if not reset:phase+=len(w)
  return out
 results=[]
 offset=sum(map(len,JAN[:4]))
 candidates=sorted(w for w in fr if len(w)==5)
 for sign in (1,-1):
  for reset in (True,False):
   for period in range(1,6):
    top=[];n=full=0
    for word in candidates:
     v=[(sign*x-y)%26 for x,y in zip(vals('JQFQU'),vals(word))]
     if any(v[i]!=v[i%period] for i in range(len(v))):continue
     k=v[:period]
     p=proj(JAN,k,0 if reset else -offset,sign,reset)
     assert p[4]==word
     a=proj(APR6,k,0,sign,reset)
     others=[proj(APR13,k,z,sign,reset) for z in range(1 if reset else period)]
     scores=[sum(w in fr for w in q) for q in others]
     j=sum(w in fr for i,w in enumerate(p) if i!=4)
     score=(j,sum(w in fr for w in a[1:]),max(scores))
     n+=1;full+=score==(6,1,2)
     top.append((score,word,k,p,a,others[scores.index(max(scores))]))
    top.sort(reverse=True)
    results.append(dict(sign=sign,reset=reset,period=period,candidates=n,full=full,top=top[:5]))
 return results
def homophone_opq(words):
 # Model motivated by repeated 5-symbol group: 2 and 7 are one homophone.
 # Other distinct numeric symbols may also share letters; no bijective inverse.
 # Merge 7 into 2 only for equality constraint. Exact word boundaries.
 G=[tuple(2 if x==7 else x for x in g) for g in A+B]
 H=[tuple(2 if x==7 else x for x in g) for g in D]
 assert G[1]==H[1]
 bylen=C.defaultdict(list)
 for w in sorted(words):bylen[len(w)].append(w)
 def fits(g,w,k):
  m=dict(k)
  for n,c in zip(g,w):
   if n in m and m[n]!=c:return False
   m[n]=c
  return True
 pools={g:[w for w in bylen[len(g)] if fits(g,w,{})] for g in set(G+H)}
 nodes=solutions=held=0;truncated=False;examples=[]
 def walk(todo,k):
  nonlocal nodes,solutions,held,truncated
  if nodes>=300000 or solutions>=10000:truncated=True;return
  nodes+=1
  if not todo:
   solutions+=1
   # Only novel group in the 9 Oct message; other is forced by model.
   w=''.join(k.get(x,'?') for x in H[0]);ok=any(fits(H[0],x,k) for x in pools[H[0]])
   held+=ok
   if len(examples)<10:examples.append(dict(train=[''.join(k[x] for x in g) for g in G],holdout=w,compatible=ok,key=k))
   return
  options=[(g,[w for w in pools[g] if fits(g,w,k)]) for g in todo]
  g,ws=min(options,key=lambda z:(len(z[1]),-len(z[0]),z[0]))
  for w in ws:
   walk([x for x in todo if x!=g],k|dict(zip(g,w)))
   if truncated:return
 walk(list(dict.fromkeys(G)),{})
 return dict(nodes=nodes,solutions=solutions,holdout_compatible=held,truncated=truncated,examples=examples)
def linette():
 # Two-block boundary retained, explicit conditional cribs at first 6 positions.
 # Remainder of first block = exactly 2 words length 3..9; second block = one
 # word or two words each length >=2. No assertion that this is original segmentation.
 first=(19,3,2,16,6,2,23,4,3,14,2,17,2,5,19,18,6,2)
 second=(7,9,1,10,19,3,16)
 index=C.defaultdict(list)
 for w in sorted(fr):
  if 2<=len(w)<=9:index[pattern(w)].append(w)
 def fit(g,w,k,rev):return all((n not in k or k[n]==c) and (c not in rev or rev[c]==n) for n,c in zip(g,w))
 result={}
 for crib in ('JESUIS','JESORS','NESUIS','ILS...'):
  if pattern(crib)!=pattern(first[:6]) or not crib.isalpha():continue
  k=dict(zip(first[:6],crib));rev={c:n for n,c in k.items()}
  combos=[];total=0
  for i in range(3,10):
   for j in (0,2,3,4,5):
    groups=[first[6:6+i],first[6+i:]]
    if j:groups.extend([second[:j],second[j:]])
    else:groups.append(second)
    pools={g:[w for w in index[pattern(g)] if fit(g,w,k,rev)] for g in groups}
    count=nodes=0;examples=[];truncated=False
    def walk(todo,key,r):
     nonlocal count,nodes,truncated
     if nodes>=100000 or count>=1000:truncated=True;return
     nodes+=1
     if not todo:
      count+=1
      if len(examples)<5:examples.append([''.join(key[n] for n in g) for g in groups])
      return
     opt=[(g,[w for w in pools[g] if fit(g,w,key,r)]) for g in todo]
     g,ws=min(opt,key=lambda z:(len(z[1]),-len(z[0]),z[0]))
     for w in ws:
      ext=dict(zip(g,w));walk([x for x in todo if x!=g],key|ext,r|{c:n for n,c in ext.items()})
      if truncated:return
    walk(groups,k,rev);total+=count
    combos.append(dict(split=[i,j],count=count,nodes=nodes,truncated=truncated,examples=examples))
  result[crib]=dict(total=total,layouts=combos)
 return result
def numeric():
 k={1:'E',0:'R',4:'A',7:'I',11:'P',13:'V',9:'N',24:'D',20:'C',5:'O',3:'U',17:'Q',8:'T',2:'M'}
 g=[[24,3,9,1],[5,3,7],[11,57,1,5,7,1,0],[11,4,0],[6,13,1,0]]
 def project(q):return ''.join(k.get(x,'?') for x in q)
 return dict(frozen_key=k,projection=[project(q) for q in g],candidate_PREMIER=[dict(code=n,known=k.get(n),required=c) for n,c in zip(g[2],'PREMIER') if k.get(n)!=c],
  source='18750923-5.jpg catalogue partiel; 57,28 unassigned',status='No new literal value. PREMIER conflicts at known 5=O; assigning 57=R also duplicates 0.')
def main():
 print(json.dumps(dict(ads=ads,lexicons=[fr_meta,de_meta,en_meta],souci={
 'jan_strict':solve(fr,JAN,APR6+APR13),
 'jan_lux_split':solve(fr,JAN[:5]+['LUX','HQDUA']+JAN[6:],APR6+APR13),
 'word_periodic':vig()},opq_homophones={n:homophone_opq(w) for n,w in [('fr',fr),('de-old',de),('mixed',mixed)]},linette=linette(),numeric_1875=numeric()),ensure_ascii=False,indent=2,sort_keys=True))
if __name__=='__main__':main()
