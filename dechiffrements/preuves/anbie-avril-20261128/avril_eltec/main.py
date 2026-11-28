"""Remote CPU only. Frozen initial templates and candidate phrases from actual AVRIL scans."""
import collections as C, csv, hashlib, io, json, re, unicodedata as U, urllib.request, xml.etree.ElementTree as ET, zipfile
from pathlib import Path
URL="https://codeload.github.com/COST-ELTeC/ELTeC-fra/zip/refs/tags/v1.0.1"
TEMPLATES={
 "18870331":["souvenir","j","v","e","u","b","d","a"],
 "18870418":["les","jours","s","l","l","d","v"],
 "18870519":["m","p","e","t","a","v"],
 "18870805":["souvenir","m","v","n","est","p","h","l","d","v"],
 "18920410":["t","s","ne","m","q","j"],
 "18891120":["m","c","m","m","c","est","t","a","t"],
 "18921025":["j","c","que","t","n","m","a","p"],
 "18930101":["m","c","e","t","a","t"],
}
CANDIDATES={
 "18870331":["souvenir je vous envoie un baiser d amour","souvenir je vous envoie un bouquet d amitie"],
 "18870418":["les jours sont longs loin de vous"],
 "18870519":["ma pensee est toute a vous","ma pensee est tout a vous"],
 "18920410":["ton souvenir ne me quitte jamais","ta souvenir ne me quitte jamais","ta pensee ne me quitte jamais"],
 "18870805":["loin de vous","pas heureux loin de vous"],
 "18891120":["mon coeur est tout a toi"],
 "18921025":["je crois que tu ne m aimes plus","je crains que tu ne m aimes plus"],
 "18930101":["mon coeur est tout a toi"],
}
def norm(s):return "".join(c for c in U.normalize("NFKD",s.lower().replace("œ","oe").replace("æ","ae")) if not U.combining(c))
def matcher(parts):
    # one-letter strings denote an initial; others literal words.
    return re.compile(r"(?<![a-z])"+r" +".join(x+r"[a-z]*" if len(x)==1 else x for x in parts)+r"(?![a-z])")
pat={k:matcher(v) for k,v in TEMPLATES.items()}
# For a longer template, also count the two shared subphrases.
pat["shared_ldv"]=matcher(["l","d","v"])
pat["shared_ne_mqj"]=matcher(["ne","m","q","j"])
exact={p:re.compile(r"(?<![a-z])"+p+r"(?![a-z])") for ps in CANDIDATES.values() for p in ps}
counts={k:C.Counter() for k in pat};docs={k:C.defaultdict(set) for k in pat}
exact_counts=C.Counter();exact_docs=C.defaultdict(set)
# JN22 syntactic frame: observed clear words surrounding two codes.
jn=re.compile(r"(?<![a-z])a sa ([a-z]+) qu il ([a-z]+)(?![a-z])")
jn_counts=C.Counter();jn_docs=C.defaultdict(set)
with urllib.request.urlopen(URL,timeout=180) as r:data=r.read()
sha=hashlib.sha256(data).hexdigest()
n=0;words=0
with zipfile.ZipFile(io.BytesIO(data)) as z:
    names=z.namelist()
    meta=list(csv.DictReader(z.read(next(x for x in names if x.endswith("metadata.tsv"))).decode().splitlines(),delimiter="\t"))
    for m in meta:
        try:year=int(m["firsted-yr"])
        except (ValueError,KeyError):continue
        if year>1893:continue
        fn=next((x for x in names if x.endswith("/level1/"+m["filename"]+".xml")),None)
        if not fn:continue
        body=ET.fromstring(z.read(fn)).find(".//{http://www.tei-c.org/ns/1.0}body")
        if body is None:continue
        n+=1;book=m["filename"]
        for para in body.iter("{http://www.tei-c.org/ns/1.0}p"):
            # Apostrophes as separate initials; punctuation breaks matches except apostrophes.
            txt=norm(" ".join(para.itertext())).replace("’","'").replace("'"," ")
            txt=re.sub(r"[^a-z\s]"," | ",txt)
            txt=re.sub(r"\s+"," ",txt)
            words+=len(re.findall("[a-z]+",txt))
            for k,rx in pat.items():
                for match in rx.finditer(txt):
                    s=match.group();counts[k][s]+=1;docs[k][s].add(book)
            for s,rx in exact.items():
                c=sum(1 for _ in rx.finditer(txt))
                if c:exact_counts[s]+=c;exact_docs[s].add(book)
            for match in jn.finditer(txt):
                s=" ".join(match.groups());jn_counts[s]+=1;jn_docs[s].add(book)
assert n>=60,(n,meta[:1])
out=dict(source=URL,sha256=sha,novels=n,word_tokens=words,templates=TEMPLATES,candidates=CANDIDATES,
         template_results={k:dict(total=sum(v.values()),distinct=len(v),top=[dict(phrase=s,count=c,docs=len(docs[k][s])) for s,c in v.most_common(100)]) for k,v in counts.items()},
         exact_results={s:dict(count=exact_counts[s],docs=sorted(exact_docs[s])) for s in exact},
         jn22_frame={s:dict(count=c,docs=sorted(jn_docs[s])) for s,c in jn_counts.most_common(100)},
         limits="Literary usage validates linguistic plausibility, not historical cipher plaintext. No held-out ciphertext prediction.")
Path("/kaggle/working/avril_eltec_results.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in out.items() if k not in ("template_results",)},ensure_ascii=False))
