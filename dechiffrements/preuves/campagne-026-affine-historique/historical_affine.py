"""Historical affine transfer test. Fixed cribs, exact arithmetic, no lexical
optimization. No VTA training material. Run only on an independent runner."""
import csv,json,re,hashlib,sys,math,collections
from pathlib import Path
from fractions import Fraction as F
from datetime import date,timedelta
from itertools import combinations
E=Path(__file__).resolve().parent
sys.path.insert(0,str(E.parent/"mix25l-codec3-python-v6"))
from chatgpt_mix25l_uv import EnumeratedUV
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25k_numeric import candidate_scales
guard=lambda:None
meta=json.loads((E/"metadata.json").read_text())
def load(name):
    raw=(E/name).read_bytes()
    # Read tool reconstructs line terminators; preserve the original SHA as
    # provenance and report any byte-level newline difference explicitly.
    actual=hashlib.sha256(raw).hexdigest()
    assert actual==meta["source_hashes"][name] or hashlib.sha256(raw.rstrip(b"\n")).hexdigest()==meta["source_hashes"][name],(name,actual)
    return list(csv.DictReader(raw.decode().splitlines(),delimiter="\t"))
no1=load("livre-1892-1893.tsv")
other=load("5225-444-transcriptions.tsv")+load("77-90-transcriptions.tsv")
v=load("v-corps.tsv")
assert (len(no1),len(other),len(v))==(49,32,55)
def codes(row,fam):
    s=row["chiffre"]
    if fam=="no1":return [100*int(a)+int(b) for a,b in re.findall(r"(?<!\d)(\d+),(\d+)(?!\d)",s)]
    if row["image"]=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
    if row["image"]=="18860717-90":s=s.replace("64325","64835")
    return list(map(int,re.findall(r"\b\d{4,5}\b",s)))
assert sum(len(codes(r,"no1")) for r in no1)==574
assert sum(len(codes(r,"other")) for r in other)==316
idx=json.loads((E/"landais-index.json").read_text())
assert len(idx)==1345
def geom(c,kind):
    p,col,r=re.fullmatch(r"(\d+)([.a])(\d+)",c).groups()
    p,r,col=int(p),int(r),int(col=="a")
    if kind=="pagecolumn_rank":return (2*p+col,r)
    if kind=="page_rankcolumn":return (p,2*r+col)
    return p,r
def affine(train):
    (q,r,x),(a,b,y),(c,d,z)=train
    det=(a-q)*(d-r)-(c-q)*(b-r)
    if not det:return None
    u=F((y-x)*(d-r)-(z-x)*(b-r),det)
    w=F((a-q)*(z-x)-(c-q)*(y-x),det)
    return u,w,F(x)-u*q-w*r
def fmt(x):return str(x)
def predict(model,q,r):u,w,c=model;return u*q+w*r+c
# Earlier conjectures only; known printed dictionary positions, not known
# plaintext. The heldout cribs were already exposed in historical work.
landais={
 "no1":{"train":[(3327,"46.7","Avec"),(18656,"282a8","Heure"),(27112,"406a7","Pensée")],
        "test":[(2811,"42.14","Attendre"),(39125,"575a2","Vouloir (v)"),(39125,"575a3","Vouloir (n)")]},
 "other":{"train":[(5521,"42.14","Attendre"),(49611,"406a9","Penser (verbe)"),(70830,"575a4","Vous")],
          "test":[(69536,"565a15","Venir"),(23029,"193.24","Écrire"),(6934,"61.25","Bien-aimé"),(49611,"406a8","Penser (nom)")]}
}
# No VTA input in this experiment: frozen whitelist of historical families
# plus synthetic scope records. This does not claim to validate the real
# exclusion archive; the actual scope guard and code are used.
scope=StrictScope({"image_ids":[f"SYNTHETIC-EXCLUSION-{i:02}.jpg" for i in range(19)],
                   "metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]})
def engine_case(rows,fam,coords,model):
    den=math.lcm(*(x.denominator for x in model))
    u,w,c=[int(x*den) for x in model]
    if max(abs(u),abs(w))==0:return {"status":"degenerate"}
    result=[]
    for row in rows:
        xs=codes(row,fam)
        if len(set(xs))<4:continue
        if max(xs)*den>10**9:result.append({"image":row["image"],"status":"scaled_domain_unsupported"});continue
        tokens=[str(x*den) for x in xs]
        # Numeric payload is an explicit declared extraction/scaling from
        # printed groups. The original TSV remains immutable in this folder.
        source={"image":row["image"],"cipher":" ".join(tokens),"tokens":tokens}
        s=EnumeratedUV(scope,[source],coords,bound=2,miss=1,physical=True)
        a=s.physical_alternatives(u,w,guard)
        b=s.oracle_physical(u,w,guard)
        assert a==b,(row["image"],u,w)
        result.append({"image":row["image"],"status":"compatible" if a else "incompatible_fixed_pair",
                       "offsets":[] if a is None else [x["C"] for x in a["messages"][0]],
                       "calibrated_offset":c})
    return {"scaled_coefficients":[u,w,c],"scale":den,"tests":result}
def check_landais():
    out={}
    for fam,group in landais.items():
        rows=no1 if fam=="no1" else other
        for x,key,w in group["train"]+group["test"]:assert w in idx[key],(key,w,idx[key])
        targets=sorted({x for row in rows for x in codes(row,fam)})
        out[fam]={}
        for kind in ("pagecolumn_rank","page_rankcolumn","page_rank"):
            model=affine([(*geom(key,kind),x) for x,key,w in group["train"]])
            if model is None:continue
            checks=[]
            for x,key,w in group["test"]:
                pred=predict(model,*geom(key,kind));checks.append({"cipher":x,"coord":key,"word":w,"pred":fmt(pred),"exact":pred==x})
            hits=collections.defaultdict(list)
            for key,words in idx.items():
                p=predict(model,*geom(key,kind))
                if p.denominator==1 and p in targets:hits[int(p)].append([key,words])
            # Only independent advertisements not used to derive the cribs;
            # exact source rows fixed before running.
            ids=("18930706","18930320","18931228") if fam=="no1" else ("18860901-77","18860917-77","18860808-90")
            selected=[r for r in rows if r["image"] in ids]
            out[fam][kind]={"coefficients":[fmt(x) for x in model],"integer":all(x.denominator==1 for x in model),
                 "holdout":checks,"index_hits":dict(hits),"distinct_target_count":len(targets),
                 "engine":engine_case(selected,fam,sorted({geom(k,kind) for k in idx}),model)}
    return out
# Brachet printed groups transcribed from campaign 011, rank in bijective
# base nine. Distinct from the prior fixed-width or variable page-length
# model: both coordinate coefficients and intercept are arbitrary rationals.
br={"aimer":12991,"attendre":14629,"avec":14895,"coeur":19248,"lundi":35846,
    "pensee":39965,"penser":39966,"seul":47274,"samedi":46653,"supplier":47969,
    "venir":49899,"vie":51255,"voir":51514,"voiture":51524,"votre":51592,"vouloir":51598,"vous":51612}
def rank(c):return sum((int(x)-1)*9**i for i,x in enumerate(str(c)[::-1]))
br_cr={"no1":([ (1051,"aimer"),(3327,"avec"),(7421,"coeur")],
               [(27112,"pensee"),(38804,"voir"),(38808,"voiture"),(39123,"votre"),(39125,"vouloir")]),
       "other":([(1026,"aimer"),(5521,"attendre"),(13720,"coeur")],
                [(40528,"lundi"),(49611,"penser"),(62424,"seul"),(70830,"vous"),(60911,"samedi"),(64814,"supplier"),(69536,"venir"),(70119,"vie")])}
def check_br():
    out={}
    for fam,(tr,te) in br_cr.items():
        model=affine([(*divmod(x,100),rank(br[w])) for x,w in tr])
        assert model is not None
        out[fam]={"coefficients":[fmt(x) for x in model],"holdout":[{"cipher":x,"word":w,"actual_rank":rank(br[w]),
               "predicted_rank":fmt(predict(model,*divmod(x,100))),"exact":predict(model,*divmod(x,100))==rank(br[w])} for x,w in te]}
    return out
def weekday_test():
    # A and B references may refer to different days. Test that they denote
    # the same day only in head A + immediately following B (two explicit
    # adjacent groups); train epoch using early dates, holdout later dates.
    con="bcdfgjklmnprstvxz";pat=re.compile(r"^(ba|be|bi|bo)(["+con+r"])(o|a|u|i)$")
    suffix={"ba":"o","be":"a","bi":"u","bo":"i"}
    days={"ako":0,"abo":1,"aco":2,"ado":3,"afo":4,"ago":5,"ajo":6}
    observations=[]
    for row in v:
        t=re.findall(r"[a-z]+",row["chiffre"].lower())
        if len(t)<2 or t[0] not in days:continue
        m=pat.fullmatch(t[1])
        if not m or suffix[m[1]]!=m[3]:continue
        rank_b=17*list(suffix).index(m[1])+con.index(m[2])
        dt=date.fromisoformat(row["image"][:4]+"-"+row["image"][4:6]+"-"+row["image"][6:8])
        observations.append({"image":row["image"],"A":t[0],"B":t[1],"rank":rank_b,
                             "weekday":days[t[0]],"publication":dt.isoformat()})
    train=[x for x in observations if x["image"]<"18960901"]
    held=[x for x in observations if x["image"]>="18960901"]
    counts=[sum((x["rank"]+e)%7==x["weekday"] for x in train) for e in range(7)]
    modes=[e for e,n in enumerate(counts) if n==max(counts)]
    return {"train":train,"heldout":held,"train_scores":counts,"epoch_weekday_candidates":modes,
            "heldout_scores":{str(e):sum((x["rank"]+e)%7==x["weekday"] for x in held) for e in modes},
            "bodi_rank":53,"bodi_predicted_weekdays":[(53+e)%7 for e in modes],
            "bodi_status":"OCR-only; no facsimile confirmation"}
out={"landais":check_landais(),"brachet":check_br(),"V_calendar":weekday_test()}
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))
for name in ("metadata.json","landais-index.json","livre-1892-1893.tsv","5225-444-transcriptions.tsv","77-90-transcriptions.tsv","v-corps.tsv","historical_affine.py"):
    raw=(E/name).read_bytes();print("SHA256",name,hashlib.sha256(raw).hexdigest(),len(raw))
