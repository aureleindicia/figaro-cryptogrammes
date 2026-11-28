"""V 1896: exact reconciliation of primary B header gaps with secondary B references.
Historical TSV is fixed; this is a structural inference, not a plaintext solution.
"""
from pathlib import Path
import csv,hashlib,collections,json,resource
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
heads=[];secondary=[]
for row in rows:
    gs=row["groupes_b"].split()
    ns=[int(x) for x in row["rangs_b"].split()]
    assert len(gs)==len(ns),(row["image"],gs,ns)
    if not gs:continue
    heads.append({"id":row["image"],"group":gs[0],"rank":ns[0]})
    secondary.extend({"id":row["image"],"group":g,"rank":n,"primary":ns[0]} for g,n in zip(gs[1:],ns[1:]))
assert len(heads)==37 and len(secondary)==11
head_ids={x["rank"] for x in heads}
second_ids={x["rank"] for x in secondary}
full_ids=head_ids|second_ids
all_ids=set(range(min(head_ids),max(head_ids)+1))
missing_primary=all_ids-head_ids
only_secondary=second_ids-head_ids
both=second_ids&head_ids
missing_total=all_ids-full_ids
assert len(head_ids)==36 and len(second_ids)==11 and len(full_ids)==45
assert len(missing_primary)==18 and len(only_secondary)==9 and len(both)==2
assert not any(x["rank"]<x["primary"] for x in secondary)
# Look only at *immediate* gap filling, not arbitrary future reference.
closed=[]
unclosed=[]
for a,b in zip(heads,heads[1:]):
    gap=set(range(a["rank"]+1,b["rank"]))
    if not gap:continue
    carried={s["rank"] for s in secondary if s["id"]==a["id"]}
    entry={"left":a,"right":b,"missing_rank_count":len(gap),
           "missing_ranks":sorted(gap),"secondary_in_left_ad":sorted(carried),
           "closed_immediately":gap<=carried}
    (closed if entry["closed_immediately"] else unclosed).append(entry)
assert len(closed)>=4 and len(unclosed)>=1
# Exact special cases, observed in already-read original transcripts.
must={(12,14):[13],(19,21):[20],(25,28):[26,27],(34,36):[35]}
for (a,b),vals in must.items():
    assert any(z["left"]["rank"]==a and z["right"]["rank"]==b and z["missing_ranks"]==vals for z in closed)
# Some secondary refs appear in an earlier ad than their later primary heading.
primary_first={h["rank"]:h["id"] for h in heads}
reused=[{"rank":n,"secondary_first":next(z["id"] for z in secondary if z["rank"]==n),
         "primary_first":primary_first[n]} for n in sorted(both)]
out={"source":"v-corps-source-20261128.tsv","sha256":hashlib.sha256(raw).hexdigest(),
     "primary_mentions":len(heads),"primary_distinct":len(head_ids),
     "secondary_mentions":len(secondary),"secondary_distinct":len(second_ids),
     "combined_distinct":len(full_ids),"range":[min(head_ids),max(head_ids)],
     "missing_primary":sorted(missing_primary),
     "filled_by_secondary_only":sorted(only_secondary),
     "secondary_also_primary":sorted(both),
     "missing_after_combination":sorted(missing_total),
     "gaps_between_successive_headers_closed_by_same_ad":closed,
     "gaps_between_successive_headers_not_closed":unclosed,
     "secondary_that_becomes_primary":reused,
     "secondary_lower_than_its_primary":0,
     "pre_registered_external_prediction":{"date":"18960925","code":"BODI","expected_ordinal":53,
        "expected_role":"primary B code if same series; currently unverified"},
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"All observations used existing V annotations; filling gaps in header numbers is not a plaintext decipherment. Secondary groups may be citations, planned events, future indexes or ordinary codes. BODI not checked against the inaccessible historical image."}
print("V_GAP_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
