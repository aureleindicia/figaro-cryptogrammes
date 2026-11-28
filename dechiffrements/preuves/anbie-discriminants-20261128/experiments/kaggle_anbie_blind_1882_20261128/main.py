"""Remote CPU. Signature-free word-code scan on a frozen mapping.
The two known ads are retrospective sensitivity controls, not blind tests."""
import collections as C, csv, hashlib, heapq, io, json, math, re, string, time, unicodedata as U, urllib.request, xml.etree.ElementTree as ET, zipfile
from pathlib import Path
ABC=string.ascii_uppercase
PREFIX="ALICEESTBIENMONGENTIL"
KEYS={"CHOU":dict(zip(ABC.replace("W",""),PREFIX+"CHOU")),"BIJOU":dict(zip(ABC,PREFIX+"BIJOU"))}
URL="https://codeload.github.com/COST-ELTeC/ELTeC-fra/zip/refs/tags/v1.0.1"
ROOT=Path("/kaggle/input");OUT=Path("/kaggle/working")
W=re.compile(r"[A-Z]+(?:['’][A-Z]+)*")
def norm(s):return "".join(c for c in U.normalize("NFKD",s.upper().replace("Œ","OE").replace("Æ","AE")) if not U.combining(c))
def token(s):return s.replace("'","").replace("’","")
def train():
    with urllib.request.urlopen(URL,timeout=180) as r:data=r.read()
    count=C.Counter();docs=0
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names=z.namelist()
        meta=list(csv.DictReader(z.read(next(x for x in names if x.endswith("metadata.tsv"))).decode().splitlines(),delimiter="\t"))
        for m in meta:
            try:year=int(m["firsted-yr"])
            except (ValueError,KeyError):continue
            if year>1882:continue
            name=next((x for x in names if x.endswith("/level1/"+m["filename"]+".xml")),None)
            if not name:continue
            body=ET.fromstring(z.read(name)).find(".//{http://www.tei-c.org/ns/1.0}body")
            if body is None:continue
            docs+=1
            for para in body.iter("{http://www.tei-c.org/ns/1.0}p"):
                count.update(token(x.group()) for x in W.finditer(norm("".join(para.itertext()))))
    assert docs>=40
    return count,docs,hashlib.sha256(data).hexdigest()
def build(count,key):
    enc=C.defaultdict(C.Counter)
    for w,n in count.items():
        if set(w)<=set(key):enc["".join(key[c] for c in w)][w]+=n
    scores={}
    for c,v in enc.items():
        # Conditional unigram odds against ordinary French, with smoothing.
        total=sum(v.values())
        odds=math.log((total+1)/(count.get(c,0)+1))
        scores[c]=(min(10.,odds),v.most_common(5),total)
    return scores
def sources():
    direct=sorted(ROOT.rglob("*.metadata.fulltext.json"))
    if direct:
        for p in direct:yield p.name,p.read_bytes()
    else:
        for p in sorted(ROOT.rglob("*.zip")):
            with zipfile.ZipFile(p) as z:
                for n in sorted(z.namelist()):
                    if n.endswith(".metadata.fulltext.json"):yield n,z.read(n)
def scan_page(txt,scores,limit=8):
    s=norm(txt);ms=list(W.finditer(s));ts=[token(m.group()) for m in ms]
    val=[scores.get(t) for t in ts]
    candidates=[]
    # Only start at a high-information long token, allow one missing token.
    strong=[i for i,(t,v) in enumerate(zip(ts,val)) if len(t)>=4 and v and v[0]>=2.0]
    for i in strong:
        best=None
        for a in range(max(0,i-5),i+1):
            score=0.;miss=0;good=0;long=0;letters=0;positive=0
            for b in range(a,min(a+12,len(ts))):
                v=val[b];t=ts[b];letters+=len(t)
                if v is None:
                    miss+=1;score-=3.5
                    if miss>1:break
                else:
                    good+=1;score+=v[0];positive+=v[0]>1
                    long+=len(t)>=4 and v[0]>=2
                if b<i or good<3 or letters<15 or long<2:continue
                if score<8:continue
                # Disallow arbitrary joining of distant columns/paragraphs.
                if ms[b].end()-ms[a].start()>letters*3+12:continue
                key=(score,good,-miss,letters)
                if best is None or key>best[0]:best=(key,a,b)
        if best:candidates.append(best)
    selected=[]
    for k,a,b in sorted(candidates,reverse=True):
        if any(not (b<x or a>y) for _,x,y in selected):continue
        selected.append((k,a,b))
        if len(selected)>=limit:break
    return [dict(score=round(k[0],6),matched=k[1],miss=-k[2],cipher=ts[a:b+1],top_plain=[v[1] if v else [] for v in val[a:b+1]],context=s[max(0,ms[a].start()-90):ms[b].end()+90],offset=ms[a].start()) for k,a,b in selected]
def main():
    start=time.monotonic();counts,docs,sha=train()
    tables={k:build(counts,f) for k,f in KEYS.items()}
    # Labelled synthetic oracle: these frozen words must match the key.
    for k,f in KEYS.items():
        assert "".join(f[c] for c in "TAIMERAI")=="IABMENAB"
        assert "".join(f[c] for c in "TOUJOURS")=="INLINLNT"
    rows=[];coverage=[];controls={}
    for name,raw in sources():
        date=re.search(r"1882\d{4}",name)
        if not date:continue
        date=date.group();j=json.loads(raw);pages=j["contentAsText"]
        if isinstance(pages,str):pages=[pages]
        source=next((x for x in j.get("source",[]) if "gallica.bnf.fr/ark:" in x),"")
        coverage.append(date)
        for i,page in enumerate(pages,1):
            for model,scores in tables.items():
                for h in scan_page(page,scores):
                    row=dict(date=date,source=source,page=i,model=model,**h)
                    rows.append(row)
                    if date in ("18820402","18820407") and ("ANBIE" in h["context"] or "IABMENAB" in h["context"] or "EINBNE" in h["context"]):controls.setdefault(date,[]).append(row)
    assert len(set(coverage))==len(coverage)==365
    rows.sort(key=lambda r:(-r["score"],r["date"],r["page"],r["offset"],r["model"]))
    for i,h in enumerate(rows,1):h["rank"]=i
    # retain top 200 and per-date best, with full control ranking
    bydate={}
    for h in rows:bydate.setdefault(h["date"],h)
    out=dict(issues=len(coverage),novels=docs,training_sha256=sha,word_types=len(counts),training_tokens=sum(counts.values()),total_windows=len(rows),top=rows[:200],best_per_date=bydate,positive_controls=controls,seconds=time.monotonic()-start,limits="Fixed candidate keys; historical literary unigram heuristic. No new proof without facsimile and independent plaintext evidence. Scores not calibrated probabilities; unknown OCR may hide messages.")
    (OUT/"anbie_blind_1882.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k not in ("top","best_per_date","positive_controls")},ensure_ascii=False))
    print("control ranks", {d:[(h["rank"],h["score"]) for h in v] for d,v in controls.items()})
if __name__=="__main__":main()
