"""V 1896: first B word per ad as a monotone code header, other B words as references.

Distinct from the already-refuted model in which EVERY B token must increase.
This is a trained-domain structural claim and BODI position is preregistered
for external testing, not historical plaintext.
"""
import csv,hashlib,collections,json,resource
from pathlib import Path
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
heads=[];secondary=[];mismatches=[]
for r in rows:
    gs=r["groupes_b"].split()
    ns=[int(x) for x in r["rangs_b"].split()]
    assert len(gs)==len(ns),(r["image"],gs,ns)
    if not gs:continue
    head={"image":r["image"],"group":gs[0],"rank":ns[0],
          "secondary_groups":gs[1:],"secondary_ranks":ns[1:]}
    heads.append(head)
    for k,(g,n) in enumerate(zip(gs[1:],ns[1:])):
        secondary.append({"image":r["image"],"head":ns[0],"group":g,"rank":n,"position":k+1})
    if any(n<ns[0] for n in ns[1:]):
        mismatches.append({"image":r["image"],"primary":ns[0],"ranks":ns})
assert len(heads)==37 and len(secondary)==11,(len(heads),len(secondary))
drops=[{"from":a,"to":b} for a,b in zip(heads,heads[1:]) if b["rank"]<a["rank"]]
repeated=[{"from":a,"to":b} for a,b in zip(heads,heads[1:]) if b["rank"]==a["rank"]]
assert not drops and not mismatches
assert len(repeated)==1 and repeated[0]["to"]["image"]=="18960917-V"
assert any(s["image"]=="18960911-V" and s["rank"]==50 for s in secondary)
assert any(s["image"]=="18960915-V" and s["rank"]==42 for s in secondary)
out={"source":"v-corps-source-20261128.tsv","sha256":hashlib.sha256(raw).hexdigest(),
     "headed_ads":len(heads),"all_b_occurrences":len(heads)+len(secondary),
     "head_monotonic_non_decreasing":not drops,
     "consecutive_head_drops":drops,
     "consecutive_head_repeats":repeated,
     "secondary_occurrences":len(secondary),
     "secondary_below_head":mismatches,
     "heads":heads,"secondary":secondary,
     "unobserved_head_ranks_3_56":sorted(set(range(3,57))-{h["rank"] for h in heads}),
     "pre_registered_external_prediction":{"date":"18960925","cipher":"BODI","expected_head_rank":53,"expected_position":"first B group"},
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"All head labels and positions come from the already-transcribed V series; not an out-of-sample proof that B means message sequence number. Lower secondary values could be ordinary codebook references; absence of external BODI facsimile prevents confirmation."}
print("V_PRIMARY_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
