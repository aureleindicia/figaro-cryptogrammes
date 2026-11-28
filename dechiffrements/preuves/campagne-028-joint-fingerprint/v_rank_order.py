"""Falsify strict chronological message-counter model for the B ordinal labels.
Uses original 55-row V TSV, not any speculative plaintext.
"""
from pathlib import Path
import csv,hashlib,json,collections,resource
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
assert hashlib.sha256(src.read_bytes()).hexdigest()=="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
ranked=[]
for r in rows:
    group=r["groupes_b"].split()
    ranks=[int(x) for x in r["rangs_b"].split()]
    assert len(group)==len(ranks),(r["image"],group,ranks)
    ranked.extend({"image":r["image"],"group":g,"rank":n,"date":r["image"][:8],
                   "position":i} for i,(g,n) in enumerate(zip(group,ranks)))
assert len(ranked)==48
# The TSV is chronologically ordered; within each advertisement the tokens'
# left-to-right order follows the original diplomatic transcription.
assert ranked==sorted(ranked,key=lambda x:(x["date"],x["position"]))
adj=[{"left":a,"right":b,"rank_difference":b["rank"]-a["rank"]}
     for a,b in zip(ranked,ranked[1:])]
decreases=[x for x in adj if x["rank_difference"]<0]
pairs=sum(a["rank"]>b["rank"] for i,a in enumerate(ranked) for b in ranked[i+1:])
assert any(x["left"]["image"]=="18960911-V" and x["right"]["image"]=="18960911-V" for x in adj)
assert any(x["left"]["image"]=="18960911-V" and x["right"]["image"]=="18960915-V" and x["rank_difference"]<0 for x in decreases)
assert any(x["left"]["image"]=="18960915-V" and x["right"]["image"]=="18960915-V" and x["rank_difference"]<0 for x in decreases)
out={"source":"v-corps-source-20261128.tsv","sha256":hashlib.sha256(src.read_bytes()).hexdigest(),
     "chronological_rank_occurrences":len(ranked),"strict_increasing_counter_consistent":not any(x["rank_difference"]<=0 for x in adj),
     "adjacent_decreases_count":len(decreases),"decreases":decreases,"global_inversions":pairs,
     "examples_18960911":[x for x in ranked if x["image"]=="18960911-V"],
     "examples_18960915":[x for x in ranked if x["image"]=="18960915-V"],
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"Only rejects the hypothesis that every B-group occurrence denotes a consecutively increasing global message ID in printed order. References to old/future IDs, codebook indices and independent counters are not excluded. No plaintext."}
print("V_ORDER_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
