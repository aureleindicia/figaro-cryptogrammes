from pathlib import Path
import json,string,collections as C,re,hashlib
P=Path(__file__).parent
doc=json.loads((P/'source-y7.json').read_text())
raw=doc['rows'];published={q.upper():y.upper() for x,y in zip(raw[0][1:],raw[1][1:]) for q in x.split('/')}
abc=string.ascii_uppercase.replace('W','')
key=dict(zip(abc,abc[::-1]))|{'3':'M'}
assert published==key
def decode(s,k):return ''.join(k.get(x.upper(),'?') if x.isalpha() else x for x in s)
def pure(s,k):return ' '.join(''.join(k.get(x.upper(),'?') for x in g) for g in s.split())
ads=[
 ('18820112-SOUCI','KEYNQUA JNZQSLNA MKQ ZBNA JQFQU LUXHQDUA JNEG','2b99d04f2dff8706ce4d9296fd9ef1ad284ec79c50c42529bd368bcb39888164','published reproduction'),
 ('18820406','JQFQU LUX','6e8f1d4637f1f45c62856f3de634393eb0ab4c3fce59d4f7aa34fa5838d04964','unpublished clear per metadata'),
 ('18820413','QLEF UXHQH','de10159f0b9df1263fd7ca9f110620dfe36a155e5f8ecfa21e7e58cad2ca23d8','unpublished clear per metadata'),
 ('18820418','KE JZ LQ JNEFK ZDZL','36d6332129e3077a8b27c06b86e2d4f1057cf9e6d53816c5c5bc94c2e47cc1c8','unpublished clear per metadata'),
]
results=[]
for name,s,h,status in ads:
 p=pure(s,key)
 assert pure(p,key)==s
 controls={}
 for alphabet in (abc,string.ascii_uppercase):
  for shift in (-1,0,1):
   k={x:alphabet[(len(alphabet)-1-i+shift)%len(alphabet)] for i,x in enumerate(alphabet)}
   controls[f'{len(alphabet)}:{shift}']=pure(s,k)
 results.append(dict(id=name,sha256=h,cipher=s,clear_literal=p,letters=len(s.replace(' ','')),status=status,negative_controls=controls))
assert results[0]['clear_literal']=='OUBLIEZ PLAIGNLZ MOI AYLZ PITIE NECRIVEZ PLUS'
assert results[1]['clear_literal']=='PITIE NEC'
assert results[2]['clear_literal']=='INUT ECRIR'
assert results[3]['clear_literal']=='OU PA NI PLUTO AVAN'
# The numbers are explicitly preserved; 3=M does not apply to decimal time/date fields.
mixed='21 KE 28 JZ 5 LQ 12 JNEFK ZDZL 5 rue. A. X.'
mixed_clear='21 OU 28 PA 5 NI 12 PLUTO AVAN 5 rue. A. X.'
# Anbie: use the frozen forward table from MIX25f, not a key fitted to the second ad.
k={'A':'A','D':'C','E':'E','F':'E','I':'B','J':'I','L':'N','M':'M','N':'O','O':'N','P':'G','R':'N','S':'T','T':'I','U':'L'}
inv={c:sorted(p for p,x in k.items() if x==c) for c in set(k.values())}
# Each list is one printed word; 0 means no superscript. Visual alignment
# from the original and the nearest-neighbor documentary crops.
words=['GAT','MNOEV','EINBNE','INLIE','TLBI','CNAOIT','NBSOE','ANBIE']
marks=[[0,0,2],[0,2,2,0,0],[0,0,3,0,3,0],[0,2,2,3,0],[0,0,2,3],[2,3,0,0,0,2],[0,0,0,0,0],[0,0,0,0,0]]
assert all(len(w)==len(m) for w,m in zip(words,marks))
hyp={0:'PAS',1:'MOYEN',2:'ECRIRE',3:'TOUTE',4:'SUIT',7:'ALICE'}
observations=[];label=C.defaultdict(set);conflicts=[]
for i,w in enumerate(words):
 obs=[]
 for j,(c,m) in enumerate(zip(w,marks[i])):
  p=hyp[i][j] if i in hyp else None
  if p:
   label[(c,m)].add(p)
   if p in k and k[p]!=c:conflicts.append(dict(word=i,pos=j,cipher=c,mark=m,plain=p,expected=k[p]))
  obs.append(dict(cipher=c,mark=m,frozen_inverse=inv.get(c,[]),hypothesis=p,consistent=p is not None and k.get(p)==c))
 observations.append(obs)
# Distinguish the tentative labelled rows from known frozen plain->cipher classes.
labelled=[dict(cipher=c,mark=m,plain=sorted(p)) for (c,m),p in sorted(label.items())]
frozen=sum(x['consistent'] for w in observations for x in w)
covered=sum(x['hypothesis'] in k for w in observations for x in w if x['hypothesis'])
assert conflicts==[dict(word=1,pos=4,cipher='V',mark=0,plain='N',expected='O')]
assert sum(len(hyp[i]) for i in hyp)==28
assert 'N' in inv and set(inv['N'])=={'L','O','R'}
anbie=dict(source='18820407-G.jpg',sha256='b52fd886a5d7601fab018681e4c23e7f481043c9dce0fd636077a506d5c6cfc1',prior='18820402.jpg',prior_sha256='19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2',words=words,marks=marks,conditional_cribs=hyp,observations=observations,known_covered=covered,known_matched=frozen,conflicts=conflicts,conditional_labelled_values=labelled,conditional_same_label_conflicts=[x for x in labelled if len(x['plain'])>1],unresolved=['CNAOIT','NBSOE'],status='New documentary relation: identical terminal ANBIE and strong core correspondence; superscript interpretation conjectural, no catalogue promotion.')
print(json.dumps(dict(y7_source=doc,y7_results=results,mixed_literal=mixed_clear,mixed_original=mixed,anbie=anbie),ensure_ascii=False,indent=2,sort_keys=True))
