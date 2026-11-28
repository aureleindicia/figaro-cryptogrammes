"""Numeric Figaro 1879/1886: alphabet-size obstruction for digitwise Brachet code transformations.
Uses the authentic 316 tokens with the 19 July erratum removed from cipher tokens.
No hypothesized plaintext or book attribution is fitted.
"""
from pathlib import Path
import csv,re,hashlib,collections,json,resource
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
inputs=("5225-444-transcriptions.tsv","77-90-transcriptions.tsv")
data=collections.defaultdict(list);hashes={}
for name in inputs:
    file=S/name;raw=file.read_bytes()
    hashes[name]={"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    for row in csv.DictReader(file.open(encoding="utf-8"),delimiter="\t"):
        id=row["image"];y=id[:4]
        s=row["chiffre"]
        if id=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if id=="18860717-90":s=s.replace("64325","64835")
        codes=re.findall(r"\b\d{4,5}\b",s)
        for t in codes:data[y].append((id,str(int(t))))
assert {k:len(v) for k,v in data.items()}=={"1879":95,"1886":221}
out={}
for year,rows in data.items():
    digits=set("".join(v for _,v in rows))
    five=[(id,t) for id,t in rows if len(t)==5]
    by_position=[set(t[i] for id,t in five) for i in range(5)]
    out[year]={"tokens":len(rows),"distinct_codes":len(set(t for _,t in rows)),
      "significant_digit_alphabet":"".join(sorted(digits)),"observed_alphabet_size":len(digits),
      "five_significant_digit_tokens":len(five),
      "five_digit_position_alphabets":["".join(sorted(s)) for s in by_position],
      "five_digit_position_alphabet_sizes":[len(s) for s in by_position],
      "all_ten_digits":len(digits)==10,
      "uniform_nine_source_digit_mapping_excluded":len(digits)>9,
      "positions_excluding_fixed_nine_symbol_digit_map":[i for i,s in enumerate(by_position) if len(s)>9]}
out["both"]={"tokens":sum(len(v) for v in data.values()),
  "significant_digit_alphabet":"".join(sorted(set("".join(t for rows in data.values() for _,t in rows)))),
  "fixed_global_nine_source_digit_map_excluded":len(set("".join(t for rows in data.values() for _,t in rows)))>9}
out["source_files"]=hashes
out["rss_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
out["limits"]="A single position-independent deterministic mapping of Brachet source digits 1..9 can emit at most 9 symbols. Per-position maps are separately tested only on 5-significant-digit codes. Models involving additions, state changes, multiple output digits per input, renumbering, borrowing, or distinct source editions are not excluded. No plaintext."
print("DIGIT_SYMBOL_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
