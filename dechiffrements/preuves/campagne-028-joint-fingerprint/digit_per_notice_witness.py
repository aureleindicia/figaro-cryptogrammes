"""Numeric 028: publish the minimal ten-code physical witness of 9->10 obstruction.
Separate original printed erratum code 64325 from corrected reading 64835.
"""
import csv,re,json,hashlib,resource
from pathlib import Path
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
targets={"18860717-90":("77-90-transcriptions.tsv",[2,4]),
         "18860828-77":("77-90-transcriptions.tsv",[2])}
rows=list(csv.DictReader((S/"77-90-transcriptions.tsv").open(encoding="utf-8"),delimiter="\t"))
out={"targets":{},"source_sha256":hashlib.sha256((S/"77-90-transcriptions.tsv").read_bytes()).hexdigest()}
for id,(source,positions) in targets.items():
    record=next(r for r in rows if r["image"]==id)
    assert record["image"]==id
    original=[str(int(v)) for v in re.findall(r"\b\d{4,5}\b",record["chiffre"])]
    original=[s for s in original if len(s)==5]
    options={"printed_unchanged":original}
    if id=="18860717-90":
        assert "64325" in original
        options["corrected_per_18860719_erratum"]=[("64835" if s=="64325" else s) for s in original]
    for variant,codes in options.items():
        witness={}
        for pos in positions:
            group={str(n):sorted(set(t for t in codes if t[pos]==str(n))) for n in range(10)}
            witness[str(pos+1)]={"observed_symbols":"".join(k for k in group if group[k]),
                                 "one_code_per_symbol":{k:group[k][0] for k in group if group[k]}}
            assert len(group)==10 and all(group[k] for k in group),(id,variant,pos,group)
        out["targets"].setdefault(id,{})[variant]={"total_five_digit_tokens":len(codes),"witnesses":witness}
out["image_evidence"]={
  "18860717-90":{"bytes":117244,"sha256":"4efe7697e205d97819a6732ca718babc1d1a265208e5cd3bf2b6f91bd1a3efcf"},
  "18860828-77":{"bytes":78552,"sha256":"a224a3c6ef2aed52d5480a824b224f672048b66141a7edda7814cc98e26d3324"}}
out["rss_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
out["limitations"]="Witness codes copied from historic TSV, visually compared to two facsimiles on 2026-11-28. This certifies only ten observed decimal glyphs at output positions in these announcements, and refutes 9-input fixed one-symbol-per-position transforms for each announcement. It is not a plaintext discovery."
print("NOTICE_WITNESS_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
