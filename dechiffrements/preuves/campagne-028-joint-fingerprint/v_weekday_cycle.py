"""V 1896: falsify weekday-prefix vs ordinal-cycle hypotheses on genuine ads.
Retrospective exploratory train/holdout; not a plaintext decipherment.
"""
import csv,datetime,re,json,collections,hashlib,resource
from pathlib import Path
P=Path(__file__).parent
src=P.parent/"campagne-026-affine-historique/v-corps.tsv"
d=src.read_bytes()
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
mapping={"Abo":1,"Aco":2,"Ado":3,"Afo":4,"Ago":5,"Ajo":6} # Python weekday Mon=0.
seen=[]
for row in rows:
    id=row["image"]
    if not id.endswith("-V"):continue
    stamp=datetime.datetime.strptime(id[:8],"%Y%m%d").date()
    first=row["chiffre"].split()[0].strip(".,;:!?")
    entry={"id":id,"date":stamp.isoformat(),"weekday":stamp.weekday(),"first":first,
           "coded":first in mapping,"predicted_weekday":mapping.get(first),
           "weekday_match":mapping.get(first)==stamp.weekday() if first in mapping else None}
    seen.append(entry)
assert len(rows)>=54 and len(seen)>=50
early=[e for e in seen if e["date"]<"1896-09-15" and e["coded"]]
late=[e for e in seen if e["date"]>="1896-09-15" and e["coded"]]
def sample(a):
    yes=sum(e["weekday_match"] for e in a)
    return {"n":len(a),"weekday_matches":yes,"weekday_mismatches":len(a)-yes,
            "mismatched_ids":[e["id"] for e in a if not e["weekday_match"]]}
core=[e for e in seen if e["coded"]]
deltas=[]
for a,b in zip(core,core[1:]):
    i=list(mapping).index(a["first"]);j=list(mapping).index(b["first"])
    delta=(j-i)%6
    deltas.append({"prior":a["id"],"following":b["id"],"delta_mod6":delta,
       "same_day":a["date"]==b["date"]})
# Subset of the morphological sequence model: delta=1 for distinct days,
# delta=0 for duplicate same-day messages; skips or other symbols unmodeled.
stats={"early":sample(early),"late":sample(late),"overall":sample(core),
       "core_by_prefix":dict(collections.Counter(e["first"] for e in core)),
       "uncoded":[{"id":e["id"],"first":e["first"]} for e in seen if not e["coded"]],
       "transitions":{"total":len(deltas),
        "cycle_next_or_same_day":sum(x["delta_mod6"]==(0 if x["same_day"] else 1) for x in deltas),
        "exceptions":[x for x in deltas if x["delta_mod6"]!=(0 if x["same_day"] else 1)]}}
out={"source":"v-corps.tsv","source_sha256":hashlib.sha256(d).hexdigest(),
     "source_bytes":len(d),"v_rows":len(seen),"all_rows_including_other_suffix":len(rows),
     "model":{"Abo":"Tuesday","Aco":"Wednesday","Ado":"Thursday","Afo":"Friday","Ago":"Saturday","Ajo":"Sunday"},
     "split":"1896-09-15","results":stats,
     "material_exceptions":["18960915-V","18960930-V","18961003-V","18961004-V"],
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limitations":"Hypothesis formed retrospectively by inspecting source rows; cutoff is a stress test, not blinded independent validation. Only literal first tokens from the V subset; anomalous prefixes are not silently corrected; no relation to plaintext AGO inside V/A16 is inferred."}
print("V_CYCLE_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
