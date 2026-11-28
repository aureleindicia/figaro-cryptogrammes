"""Independent historical vocabulary/surname filters, remote CPU.
No attempt to identify living or historical correspondents; only token classes."""
import collections as C, csv, gzip, hashlib, io, json, re, string, unicodedata as U, urllib.request, xml.etree.ElementTree as ET, zipfile
from pathlib import Path
ABC=string.ascii_uppercase.replace("W","")
REF=dict(zip(ABC,"ALICEESTBIENMONGENTILCHOU"))
LITTRE="https://github.com/myersm0/deep-littre/releases/download/v0.3.0/littre.tei.xml.gz"
INSEE="https://www.insee.fr/fr/statistiques/fichier/3536630/noms2008nat_txt.zip"
TARGETS=("IC","LNACI","TEONB","ANBIE","CNAOIT","NBSOE")
def norm(s):
    s=U.normalize("NFKD",s.upper().replace("Œ","OE").replace("Æ","AE"))
    return "".join(c for c in s if not U.combining(c))
def encode(s):return "".join(REF[c] for c in s)
def compare(s,t):
    e=encode(s)
    diffs=[(i+1,c,x) for i,(c,x) in enumerate(zip(t,e)) if c!=x]
    return e,diffs
def load(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Figaro historical cryptanalysis research"})
    with urllib.request.urlopen(req,timeout=90) as r:return r.read()
def littre():
    data=load(LITTRE)
    sha=hashlib.sha256(data).hexdigest()
    assert sha=="15a0ab63de23743e3071a25428b9dd715bcfbde9778f8bbeed9eb9417a314aa4",sha
    ns="{http://www.tei-c.org/ns/1.0}"
    words=set();count=0
    with gzip.open(io.BytesIO(data),"rb") as f:
        for _,e in ET.iterparse(f,events=("end",)):
            if e.tag!=ns+"entry":continue
            count+=1
            for form in e.findall(ns+"form"):
                if form.get("type") not in ("lemma","variant"):continue
                for orth in form.findall(ns+"orth"):
                    h=norm("".join(orth.itertext()).strip())
                    if h and set(h)<=set(ABC):words.add(h)
            e.clear()
    assert count>70000
    hits={}
    for t in TARGETS:
        hits[t]=[]
        for w in sorted(words):
            if len(w)!=len(t):continue
            enc,ds=compare(w,t)
            if len(ds)<=1:hits[t].append({"word":w,"encoded":enc,"diffs":ds})
    return {"sha256":sha,"entry_count":count,"words":len(words),"hits":hits}
def surnames():
    data=load(INSEE)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names=z.namelist()
        name=max([n for n in names if not n.endswith("/")],key=lambda n:z.getinfo(n).file_size)
        raw=z.read(name)
    for enc in ("utf-8-sig","cp1252"):
        try:txt=raw.decode(enc);break
        except UnicodeDecodeError:pass
    lines=txt.splitlines()
    # INSEE file is delimited; detect header, then use first/name column.
    dialect=csv.Sniffer().sniff("\n".join(lines[:20]),delimiters=";\t,|")
    reader=csv.reader(lines,dialect)
    header=next(reader)
    nameidx=next((i for i,h in enumerate(header) if "NOM" in h.upper()),0)
    # identify historical decade by header, if available.
    earlyidx=[i for i,h in enumerate(header) if "1891" in h or "189" in h]
    records=0;hits=[]
    for row in reader:
        if len(row)<=nameidx:continue
        w=norm(row[nameidx].strip().strip('"'))
        if len(w)!=5 or not set(w)<=set(ABC):continue
        records+=1
        e,ds=compare(w,"LNACI")
        if len(ds)<=1:
            hits.append({"name":w,"encoded":e,"diffs":ds,"early":{header[i]:row[i] for i in earlyidx if i<len(row)},"row":row})
    assert records>1000,(header,records)
    return dict(sha256=hashlib.sha256(data).hexdigest(),archive=names,header=header,records_5=records,hits=sorted(hits,key=lambda x:(len(x["diffs"]),x["name"])))
out={"scope":"CHOU fixed before lexical search; surname dataset starts in 1891, not evidence of identity or 1882 presence"}
for key,fn in (("littre",littre),("insee",surnames)):
    try:out[key]=fn()
    except Exception as e:out[key]={"error":repr(e)}
out["explicit_candidates"]={t:[{"plain":w,"encoded":compare(w,t)[0],"diffs":compare(w,t)[1]} for w in ws] for t,ws in {"IC":["JE","TU","TE","CE"],"LNACI":["BLANC","BRANC","BRADT"],"CNAOIT":["FRANCS","VRANCS","GRANDS"]}.items()}
Path("/kaggle/working/anbie_lex_results.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps({k:({**v,"hits_count":len(v.get("hits",[]))} if isinstance(v,dict) and k=="insee" else v) for k,v in out.items()},ensure_ascii=False)[:20000])
