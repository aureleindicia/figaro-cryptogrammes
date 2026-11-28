"""Remote CPU only. Full-year BnF OCR witness search, frozen before opening the source.
Candidate discovery only; positive evidence requires facsimile inspection."""
import collections as C, datetime as D, hashlib, io, json, re, string, time, unicodedata as U, urllib.request, zipfile
from pathlib import Path
import regex
ROOT=Path("/kaggle/input")
OUT=Path("/kaggle/working")
ABC=string.ascii_uppercase
PREFIX="ALICEESTBIENMONGENTIL"
KEYS={"CHOU":dict(zip(ABC.replace("W",""),PREFIX+"CHOU")),"BIJOU":dict(zip(ABC,PREFIX+"BIJOU"))}
ANCHORS=("IABMENAB","INLINLNT","GNELNE","TEONB","CEMAOCE","NEGNOCT","MNOEV","EINBNE","CNAOIT","NBSOE")
WORDS=("VOUS","VITE","VIENS","VIE","VOIR","AVRIL","VIVRE","VRAI","EXCUSE","EXACT","DEUX","DIX","PRIX","HEUREUX","ADIEUX","SIX")
PRED={k:{w:"".join(f[c] for c in w) for w in WORDS} for k,f in KEYS.items()}
# Short words alone are not discriminants in unselected ordinary print.
longpred={s for v in PRED.values() for w,s in v.items() if len(w)>=5}
NORM=lambda s:"".join(c for c in U.normalize("NFKD",s.upper().replace("Œ","OE")) if not U.combining(c))
sig=regex.compile(r"(?<![A-Z])(?:ANBIE){e<=1}(?![A-Z])")
anchor=regex.compile(r"(?<![A-Z])(?:"+"|".join("(?:"+x+"){e<=1}" for x in ANCHORS)+r")(?![A-Z])")
pred=re.compile(r"(?<![A-Z])(?:"+"|".join(sorted(longpred))+r")(?![A-Z])")
jsig=regex.compile(r"(?<![A-Z0-9])(?:[JI1L][.\s]{0,3}N[.\s]{0,3}[2Z][2Z])(?![A-Z0-9])")
numbers=re.compile(r"(?<![0-9])(?:10|13|25|40|50|75|90|100)(?![0-9])")
numrun=re.compile(r"(?<![0-9])(?:13|25|40|50|75|90|100)(?:[\s.,;:\-—]{1,6}(?:13|25|40|50|75|90|100)){2,}(?![0-9])")
pers=re.compile(r"CORRESPONDANCES?\s+(?:PERSONNELLES?|PARTICULIERES?)|PETITE[S]?\s+CORRESPONDANCE")
def read_sources():
    direct=sorted(ROOT.rglob("*.metadata.fulltext.json"))
    if direct:
        for p in direct:yield p.name,p.read_bytes()
        return
    for p in sorted(ROOT.rglob("*.zip")):
        with zipfile.ZipFile(p) as z:
            for n in sorted(z.namelist()):
                if n.endswith(".metadata.fulltext.json"):yield n,z.read(n)
def window(text,start,end,r=120):return text[max(0,start-r):min(len(text),end+r)]
def merge(windows):
    a=[]
    for start,end,kind,token in sorted(windows):
        if a and start<=a[-1][1]+50:
            a[-1][1]=max(a[-1][1],end);a[-1][2].append((kind,token))
        else:a.append([start,end,[(kind,token)]])
    return a
def scan_page(txt):
    s=NORM(txt);aw=list(anchor.finditer(s));sw=list(sig.finditer(s));pw=list(pred.finditer(s))
    out=[]
    # Anchors near each other or signature, exact rare long anchor, or signature plus exact predicted word.
    for m in aw:
        near=[x.group() for x in aw if abs(x.start()-m.start())<=180]
        ns=[x.group() for x in sw if abs(x.start()-m.start())<=180]
        if len(set(near))>=2 or ns or (len(m.group())>=7 and m.group() in ANCHORS):
            out.append((m.start(),m.end(),"anbie_anchor",m.group()))
    for m in sw:
        near=[x.group() for x in aw+pw if abs(x.start()-m.start())<=180]
        # Include exact signature unconditionally. Fuzzy signatures kept separately for human review.
        out.append((m.start(),m.end(),"anbie_exact" if m.group()=="ANBIE" else "anbie_fuzzy",m.group()))
        if near:out.append((m.start(),m.end(),"anbie_context",",".join(near)))
    for m in jsig.finditer(s):
        vals=numbers.findall(s[m.end():m.end()+180])
        if len(vals)>=2:out.append((m.start(),m.end(),"jn22_signature"," ".join(vals)))
    for m in numrun.finditer(s):
        if len(set(numbers.findall(m.group())))>=3:out.append((m.start(),m.end(),"jn22_numbers",m.group()))
    return [(window(s,a,b),tags) for a,b,tags in merge(out)]
def main():
    hits=[];coverage=[];seen=set();start=time.monotonic()
    for name,raw in read_sources():
        d=re.search(r"1882\d{4}",name)
        if not d:continue
        date=d.group()
        if date in seen:raise ValueError("duplicate issue "+date)
        seen.add(date)
        j=json.loads(raw)
        pages=j["contentAsText"]
        if isinstance(pages,str):pages=[pages]
        assert isinstance(pages,list) and all(isinstance(x,str) for x in pages)
        source=next((x for x in j.get("source",[]) if "gallica.bnf.fr/ark:" in x),"")
        coverage.append(dict(date=date,source=source,pages=len(pages),sha256=hashlib.sha256(raw).hexdigest()))
        for i,page in enumerate(pages,1):
            for context,tags in scan_page(page):
                hits.append(dict(date=date,source=source,page=i,context=context,tags=tags))
    assert len(coverage)==365,(len(coverage),sorted(seen)[:3])
    positives={d:[h for h in hits if h["date"]==d and any(t[0].startswith(kind) for t in h["tags"])] for d,kind in [("18820402","anbie"),("18820407","anbie"),("18820209","jn22"),("18820427","jn22"),("18820708","jn22"),("18821114","jn22")]}
    # Exact anchors known from two target dates; positive controls may fail because OCR is lossy.
    categories=C.Counter(t[0] for h in hits for t in h["tags"])
    result=dict(source="BnF Europeana Newspapers, complete extracted 1882 year",coverage=coverage,category_counts=categories,positive_controls=positives,hits=hits,predictions=PRED,seconds=time.monotonic()-start,limits="OCR-only discovery, contexts not diplomatic text; no new decryption without image. Exact/fuzzy signature hits may be ordinary names or OCR errors. Source page index from JSON list.")
    (OUT/"figaro_1882_witnesses.json").write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps({"issues":len(coverage),"categories":categories,"positive_controls":{k:len(v) for k,v in positives.items()},"seconds":result["seconds"]},ensure_ascii=False))
if __name__=="__main__":main()
