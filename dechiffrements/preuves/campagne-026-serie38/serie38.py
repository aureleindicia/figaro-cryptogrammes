"""Series 38: finite, explicitly restricted primitive two-coefficient search.
Actual six ads, no VTA. Independent exact offset counter, existing MIX25l
fixed-pair engine cross-check. No Android execution."""
import collections,hashlib,json,math,re,sys
from pathlib import Path
E=Path(__file__).resolve().parent
P=E.parent
sys.path.insert(0,str(P/"mix25l-codec3-python-v6"))
from chatgpt_mix25l_uv import EnumeratedUV
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25k_numeric import candidate_scales
guard=lambda:None
src=[
("18810929-38","2596 3686 2428, 24146 35003 9060 21695.","1edaab723e8ffe6bd4c3cc483a27ea80206e4d7614f5c30280f561c60d6f146c"),
("18810930-38","3686 2527 31047; à 6 8338 pas 6207; j 13045 25565 ou 20214; moi pas 18486 av.11609 s.;mais 10353 6428 13045 14447; j'23267 enc. 5141.","819643f0cb4fe5e76c8dd035c78a1cb7acb449b3be3ff530d0964e8dabe5e1bd"),
("18811013-38","36427. Tout 29038 bi 35370. Mais dé 29327 21638. J'9005 9488. V. 18633 15379 de m. 20137.","7cdf366602fd11e7c65db296dd87523898c2944f266db0b5a009ddbb48db3c37"),
("18811018-38","36427 m 34069. J'23267 5240 10135 16674 av. v. et 3686 Paris 15357 d. 27 a. 31; 4452 m'y 17240 alors 2527 26589 8216 15581 et v. 1569 K L M 20048.","9c6d089ba11dc96b011f2aa975aff154110314f1bbc707434ce9de34ead27154"),
("18811023-38","J'26352 26582 p 5141 14591. Je 24146 7168 gr. 1342 1381 sauf 23159. Je 21055 23010 26426.","27fbf1b0eb905c8b02c22c147906dbff749a3f7ce56aff25a6b89422e5d5d37e"),
("18811024-38","V.22587 m 12213, Ec. ici p 2428 p 1331 Paris.","c9d87134e26fb90a68cb04e79c12bf25485dccd5beab35964643b357dff9b1b1")]
raw=[list(map(int,re.findall(r"(?<!\d)\d{4,5}(?!\d)",s))) for _,s,_ in src]
groups=[sorted(set(g)) for g in raw]
assert sum(map(len,raw))==65 and len(set.union(*map(set,groups)))==56
dates=collections.Counter(x for g in groups for x in g)
assert sum(n>1 for n in dates.values())==7
idx=json.loads((P/"campagne-026-affine-historique/landais-index.json").read_text())
assert len(idx)==1345
def geom(c,kind):
    p,col,r=re.fullmatch(r"(\d+)([.a])(\d+)",c).groups()
    p,r,col=int(p),int(r),int(col=="a")
    if kind=="pagecolumn_rank":return (2*p+col,r)
    if kind=="page_rankcolumn":return (p,2*r+col)
    return p,r
scope=StrictScope({"image_ids":[f"SYNTHETIC-EXCLUSION-{i:02}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]})
def modular(g,a,b,width,miss):
    # For primitive coefficients, b invertible modulo |a|.
    # x*b^-1 ≡ C*b^-1+r mod |a|; all retained codes must fit a circular
    # arc of length width, even if some distinct x have equal residues.
    m=abs(a)
    if width>=m-1:return True
    z=sorted((x*pow(b,-1,m))%m for x in g)
    z+= [x+m for x in z]
    k=len(g)-miss
    return any(z[i+k-1]-z[i]<=width for i in range(len(g)))
def span(g,miss):
    return min(g[i+len(g)-miss-1]-g[i] for i in range(miss+1))
def exact(g,vals,miss):
    # Independent exhaustive offset oracle; no anchor shortcut.
    c=collections.Counter(x-y for x in g for y in vals)
    return sorted(o for o,n in c.items() if n>=len(g)-miss)
def run(kind,miss):
    coords=sorted({geom(k,kind) for k in idx})
    qw=max(q for q,r in coords)-min(q for q,r in coords)
    rw=max(r for q,r in coords)-min(r for q,r in coords)
    counts=collections.Counter()
    survivors=[]
    engines=[]
    for i,g in enumerate(groups):
        tokens=list(map(str,g))
        engines.append(EnumeratedUV(scope,[{"image":src[i][0],"cipher":" ".join(tokens),"tokens":tokens}],coords,bound=128,miss=miss,physical=True))
    for a in range(-128,129):
      if abs(a)<2:continue
      for b in range(-16,17):
        if abs(b)<2 or math.gcd(a,b)!=1:continue
        counts["box"]+=1
        if any(span(g,miss)>abs(a)*qw+abs(b)*rw for g in groups[:2]):continue
        counts["span_train"]+=1
        if any(not modular(g,a,b,rw,miss) for g in groups[:2]):continue
        counts["modular_train"]+=1
        vals={a*q+b*r for q,r in coords}
        offsets=[]
        for i,g in enumerate(groups[:2]):
            o=exact(g,vals,miss)
            actual=engines[i].physical_alternatives(a,b,guard)
            got=[] if actual is None else sorted(x["C"] for x in actual["messages"][0])
            assert got==o,(kind,miss,a,b,i,got,o)
            counts["engine_oracle_train"]+=1
            if not o:break
            offsets.append(o)
        if len(offsets)!=2:continue
        counts["exact_train"]+=1
        for i,g in enumerate(groups[2:],2):
            o=exact(g,vals,miss)
            actual=engines[i].physical_alternatives(a,b,guard)
            got=[] if actual is None else sorted(x["C"] for x in actual["messages"][0])
            assert got==o
            counts["engine_oracle_holdout"]+=1
            offsets.append(o)
        common=set(offsets[0]).intersection(*map(set,offsets[1:]))
        survivors.append({"a":a,"b":b,"offset_counts":list(map(len,offsets)),"common_offsets":sorted(common),"all_independent_offsets":all(offsets)})
    return {"counts":dict(counts),"survivors":survivors,"coordinate_count":len(coords),"rank_width":rw,"page_width":qw}
# Independent exhaustive small-domain check of necessary modular filter.
for m in range(2,12):
  for b in range(2,12):
    if math.gcd(m,b)!=1:continue
    for width in range(0,m):
      for g in ([1,2,3,7],[2,4,8,12],[0,2,6,9,13]):
        for miss in (0,1):
          brute=any(sum(((x*pow(b,-1,m)-o)%m)<=width for x in g)>=len(g)-miss for o in range(m))
          assert modular(g,m,b,width,miss)==brute
out={"sources":[{"image":im,"transcription":s,"sha256":h,"codes":g} for (im,s,h),g in zip(src,raw)],"counts":{"occurrences":65,"distinct":56,"interdate":7},"scope":"historical whitelist, synthetic exclusion metadata; partial index only","domain":{"abs_a":[2,128],"abs_b":[2,16],"gcd":1,"signs":"all","offset":"independent per advertisement; additionally common among survivors"},"results":{}}
for kind in ("pagecolumn_rank","page_rankcolumn","page_rank"):
  for miss in (0,1):
    out["results"][kind+":"+str(miss)]=run(kind,miss)
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))
for p in (E/"serie38.py",P/"campagne-026-affine-historique/landais-index.json"):
    print("SHA256",p.name,hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size)
