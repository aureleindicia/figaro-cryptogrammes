"""Exact zero-digit gate for period register Brachet (1851) versus numeric Figaro.
Alphabet Brachet (number glyphs 1..9) verified on numbered historical pages.
This rejects only *direct, untransformed* identity encoding; not reindexings.
"""
import csv,re,json,hashlib,collections,resource
from pathlib import Path
P=Path(__file__).resolve().parent
S=P.parent/"campagne-026-affine-historique"
inputs=["5225-444-transcriptions.tsv","77-90-transcriptions.tsv"]
out={"mechanism":"direct untransformed Brachet 1851 number labels (digits 1..9 only)","inputs":{},
"by_year":{},"examples":[]}
seen={}
all_ids=set()
for name in inputs:
    path=S/name
    out["inputs"][name]={"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
    with path.open(encoding="utf-8") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        date=row["image"];assert date not in all_ids,date
        all_ids.add(date);year=date[:4];assert year in ("1879","1886")
        z=out["by_year"].setdefault(year,{"announcements":0,"tokens":0,"distinct":set(),"all_have_zero":0,"nonleading_zero_tokens":0,"zero_distinct":set(),"unmodified_brachet_compatible_tokens":0,"leading_zero_padded":0})
        z["announcements"]+=1
        s=row["chiffre"]
        # The 19 July correction names two *printed* code numbers but is
        # metatext, not two transmitted cipher tokens. Correct 17 July.
        if date=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if date=="18860717-90":s=s.replace("64325","64835")
        raw=re.findall(r"(?<![0-9])([0-9]{4,5})(?![0-9])",s)
        # Frozen historical source format: 1879 padded to five, 1886 decimal.
        for value in raw:
            norm=str(int(value))
            z["tokens"]+=1;z["distinct"].add(norm)
            if value.startswith("0"):z["leading_zero_padded"]+=1
            if "0" in value:z["all_have_zero"]+=1
            if "0" in norm:
                z["nonleading_zero_tokens"]+=1;z["zero_distinct"].add(norm)
                if len(out["examples"])<40:out["examples"].append({"image":date,"printed":value,"normalized":norm})
            else:z["unmodified_brachet_compatible_tokens"]+=1
            seen.setdefault(norm,[]).append(date)
assert len(all_ids)==32,(len(all_ids),all_ids)
# Previous independent corpus reading: 95 padded 1879, 221 decimal 1886.
assert out["by_year"]["1879"]["tokens"]==95,out["by_year"]["1879"]["tokens"]
assert out["by_year"]["1886"]["tokens"]==221,out["by_year"]["1886"]["tokens"]
for year,z in out["by_year"].items():
    z["distinct_codes"]=len(z.pop("distinct"))
    z["zero_distinct_codes"]=len(z.pop("zero_distinct"))
out["total_tokens"]=sum(z["tokens"] for z in out["by_year"].values())
out["unmodified_brachet_incompatible_tokens"]=sum(z["nonleading_zero_tokens"] for z in out["by_year"].values())
out["unmodified_brachet_incompatible_distinct"]=len({n for n in seen if "0" in n})
out["specific_pair"]={n:{"observed_in":seen.get(n,[]),"has_zero":'0' in n} for n in ("41005","22805","5521","69536","64814","64835")}
assert out["specific_pair"]["41005"]["has_zero"] and out["specific_pair"]["22805"]["has_zero"]
out["rss_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
out["limits"]="Only direct identity of decimal tokens with original Brachet numbered labels is excluded when a zero occurs. Book-derived rank mapping, digit permutation, 9-digit coding and private replacements remain untested. No lexical discoveries."
print("DIGIT_GATE_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
