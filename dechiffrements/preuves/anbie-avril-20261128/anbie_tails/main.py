"""Remote CPU. Frozen natural-language prefix, independent Littré endings.
Score glyph and ordinal discrepancies explicitly; no catalogue inputs."""
import collections as C, gzip, hashlib, io, json, string, unicodedata as U, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
ABC=string.ascii_uppercase
PREFIX="ALICEESTBIENMONGENTIL"
FIRST="TEONB IC IABMENAB INLINLNT EI IE TENAB EBCENE IE GNELNE IE OAB GAT NE TNL MACAME LNACI EO CEMAOCE NEGNOCT MNB CE TLBIE ANBIE".split()
P1="HENRI JE TAIMERAI TOUJOURS ET JE SERAI FIDELE JE PLEURE JE NAI PAS LE SOU MADAME NAME EN DEMANDE REPONDS MOI DE SUITE ALICE".split()
SECOND="GAT MNOEV EINBNE INLIE TLBI CNAOIT NBSOE ANBIE".split()
MARKS=[[0,0,2],[0,2,2,0,0],[0,0,3,0,3,0],[0,2,2,3,0],[0,0,2,3],[2,3,0,0,0,2],[0]*5,[0]*5]
P2="PAS MOYEN ECRIRE TOUTE SUIT FRANCS LIGNE ALICE".split()
URL="https://github.com/myersm0/deep-littre/releases/download/v0.3.0/littre.tei.xml.gz"
def norm(s):return "".join(c for c in U.normalize("NFKD",s.upper().replace("Œ","OE").replace("Æ","AE")) if not U.combining(c))
with urllib.request.urlopen(URL,timeout=120) as r:data=r.read()
sha=hashlib.sha256(data).hexdigest()
assert sha=="15a0ab63de23743e3071a25428b9dd715bcfbde9778f8bbeed9eb9417a314aa4"
ns="{http://www.tei-c.org/ns/1.0}"
tails=C.defaultdict(set)
with gzip.open(io.BytesIO(data),"rb") as f:
    for _,e in ET.iterparse(f,events=("end",)):
        if e.tag!=ns+"entry":continue
        pos=set()
        for x in e.findall(".//"+ns+"pos"):
            if x.text:pos.add(x.text)
        for form in e.findall(ns+"form"):
            if form.get("type") not in ("lemma","variant"):continue
            for orth in form.findall(ns+"orth"):
                h=norm("".join(orth.itertext()).strip())
                if len(h) in (4,5) and set(h)<=set(ABC):tails[h].update(pos or {"unknown"})
        e.clear()
assert all(x in tails for x in ("CHOU","BIJOU","COEUR","AMOUR","ANGE"))
def score(alpha,tail,name,francs,order):
    table=dict(zip(alpha,PREFIX+tail))
    inv=C.defaultdict(list)
    for p in (alpha if order=="asc" else alpha[::-1]):inv[table[p]].append(p)
    g=r=0;bad=[]
    for a,ws,ps,marks in [(1,FIRST,[name if x=="NAME" else x for x in P1],[[0]*len(w) for w in FIRST]),(2,SECOND,[x if francs or x!="FRANCS" else "VRANCS" for x in P2],MARKS)]:
        for i,(w,p,ms) in enumerate(zip(ws,ps,marks)):
            if p=="?":continue
            assert len(w)==len(p)==len(ms),(w,p)
            for j,(c,q,m) in enumerate(zip(w,p,ms)):
                x=table[q];rank=inv[x].index(q)+1
                e=x!=c;b=bool(m) and (e or rank!=m)
                g+=e;r+=b
                if e or b:bad.append([a,i,j+1,c,q,x,m,rank])
    return g,r,bad
out={}
for alpha in (ABC.replace("W",""),ABC):
    nt=len(alpha)-len(PREFIX)
    pool=sorted(t for t in tails if len(t)==nt)
    for name in ("BLADT","BRADT","BLANC","?"):
        for francs in (True,False):
            for order in ("asc","desc"):
                rows=[];hist=C.Counter()
                for tail in pool:
                    g,r,bad=score(alpha,tail,name,francs,order)
                    hist[g,r]+=1
                    rows.append((g,r,tail,bad))
                rows.sort(key=lambda x:(x[0],x[1],x[2]))
                best=rows[0][:2];opt=[x for x in rows if x[:2]==best]
                ref=next((x for x in rows if x[2]=="CHOU"),None)
                out[f"{len(alpha)}:{name}:{francs}:{order}"]=dict(count=len(pool),best=list(best),opt_count=len(opt),opt=[dict(glyph=g,rank=r,tail=t,pos=sorted(tails[t]),errors=b) for g,r,t,b in opt[:100]],top=[dict(glyph=g,rank=r,tail=t,pos=sorted(tails[t]),errors=b) for g,r,t,b in rows[:25]],chou=ref,histogram={f"{g},{r}":n for (g,r),n in sorted(hist.items())})
result=dict(source=URL,sha256=sha,tail_counts={str(n):sum(len(t)==n for t in tails) for n in (4,5)},results=out,limits="Fixed prefix and known proposed words; natural single-headword endings only, no direct proof of plaintext or key. Ordinal count includes marked glyph errors.")
Path("/kaggle/working/anbie_tails_results.json").write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps({k:{a:v[a] for a in ("count","best","opt_count","chou")} for k,v in out.items()},ensure_ascii=False))
