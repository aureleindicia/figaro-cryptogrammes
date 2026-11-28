"""Numeric 028: test nine-source-symbol digit keys fixed PER ANNONCE.
This strengthens (or bounds) the earlier period-level pigeonhole obstruction.
No historical plaintext is inferred.
"""
from pathlib import Path
import csv,re,hashlib,collections,json,resource
P=Path(__file__).parent;S=P.parent/"campagne-026-affine-historique"
source=("5225-444-transcriptions.tsv","77-90-transcriptions.tsv")
files={};rows=[]
for n in source:
    file=S/n
    b=file.read_bytes()
    files[n]={"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
    for r in csv.DictReader(file.open(encoding="utf-8"),delimiter="\t"):
        s=r["chiffre"]
        if r["image"]=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if r["image"]=="18860717-90":s=s.replace("64325","64835")
        tokens=[str(int(v)) for v in re.findall(r"\b\d{4,5}\b",s)]
        five=[t for t in tokens if len(t)==5]
        positions=["".join(sorted({t[i] for t in five})) for i in range(5)]
        nstates=[(len(v)+8)//9 for v in positions]
        rows.append({"image":r["image"],"year":r["image"][:4],
                     "total_tokens":len(tokens),"five_significant_tokens":len(five),
                     "position_symbols":positions,"position_counts":[len(v) for v in positions],
                     "minimum_source_9_digit_states":max(nstates) if nstates else 0,
                     "nine_symbol_single_key_per_notice_excluded":any(len(v)>9 for v in positions)})
assert len(rows)==32
assert sum(r["total_tokens"] for r in rows)==316
assert sum(r["five_significant_tokens"] for r in rows)==253
counter=[r for r in rows if r["nine_symbol_single_key_per_notice_excluded"]]
out={"source_files":files,"announcements":len(rows),"year_counts":dict(collections.Counter(r["year"] for r in rows)),
     "observed_five_digit_tokens":253,"notices_requiring_more_than_one_state":len(counter),
     "counterexamples":counter,"max_position_alphabet_in_any_notice":max(max(r["position_counts"]) for r in rows),
     "all_notices":rows,"rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"The single-fixed-key-per-AD model is excluded only for notices whose one digit position exhibits all ten output digits. Nonuniform symbol mapping with state per code, modulo10 at arbitrary times, six-digit source, page/rank schemes or different source alphabet not excluded. Period-level exclusion established previously does not imply per-ad exclusion."}
print("DIGIT_NOTICE_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
