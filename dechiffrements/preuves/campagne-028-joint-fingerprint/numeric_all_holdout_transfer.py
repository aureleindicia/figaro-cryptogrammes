"""Deterministic prospective-as-to-computation 264-key transfer test.
Preregistered PREREGISTER-JUL31-ALL-TOKENS-20261128.md.
Physical source code labels 12111..51851 with digits 1-9, not all entries
materially verified. Full significant token array of Jul31: strict necessary
test. No semantic assumptions, no OCR, no resegmentation or offset fitting.
"""
from pathlib import Path
import csv,re,json,hashlib,resource
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
model=json.loads((P/"numeric-segment-transfer-results-46160212338.json").read_text())
keys=model["surviving_offsets"]
assert len(keys)==264 and len(set(keys))==264
focus=[21543,21544,21547,21550]
assert all(k in keys for k in focus)
tsv=D/"77-90-transcriptions.tsv"
rows={r["image"]:r["chiffre"] for r in csv.DictReader(tsv.open(encoding="utf-8"),delimiter="\t")}
def tokens(image):
    return [int(x) for x in re.findall(r"\b\d{4,5}\b",rows[image]) if int(x)>=10000]
hold=tokens("18860731-90")
assert hold.count(38101)==2 and hold.count(34202)==3
assert 69536 in hold and 69521 in hold
LABELS=set(x for x in range(12111,51852) if "0" not in str(x))
assert len(LABELS)==26119
def src(c,k):return (c-k)%100000
def valid(c,k):return src(c,k) in LABELS
remaining=set(keys)
curve=[]
first_exclusion={}
for i,c in enumerate(hold):
    excluded={k for k in remaining if not valid(c,k)}
    for k in excluded:
        first_exclusion[k]={"token_index":i,"cipher":c,"decoded_source":src(c,k)}
    remaining.difference_update(excluded)
    curve.append({"token_index":i,"cipher":c,"surviving_keys":len(remaining),"new_exclusions":len(excluded)})
assert curve[-1]["surviving_keys"]==len(remaining)
# Duplicate codes are not independent; report unique distinct probe curve as separate diagnostic.
unique=[];seen=set()
for c in hold:
    if c not in seen:seen.add(c);unique.append(c)
distinct=[{"cipher":c,"survivors":sum(all(valid(t,k) for t in unique[:i+1]) for k in keys)} for i,c in enumerate(unique)]
per_key=[{"key":k,"valid_codes":sum(valid(c,k) for c in hold),
           "total_codes":len(hold),"first_counterexample":next(
             ({"position":i,"code":c,"source":src(c,k)}
               for i,c in enumerate(hold) if not valid(c,k)),None),
           "heldout_sources":[src(c,k) for c in hold]} for k in focus]
# Negative control: different sender and era (not evidence of shared keys).
negative_text=(D/"5225-444-transcriptions.tsv")
neg={r["image"]:r["chiffre"] for r in csv.DictReader(negative_text.open(encoding="utf-8"),delimiter="\t")}
neg_codes=[int(x) for x in re.findall(r"\b\d{4,5}\b",neg["18790724-5225"]) if int(x)>=10000]
negative_count=sum(all(valid(c,k) for c in neg_codes) for k in keys)
# independent arithmetic round trip for all source candidates left at each row
for k in keys:
    for c in hold:
        assert (src(c,k)+k)%100000==c
out={
 "precommit":"01c512481297c72a825d473f320e5b968ef8408e",
 "source":{"main":"numeric-segment-transfer-results-46160212338.json","candidate_keys":264,
           "range_min":12111,"range_max":51851,"source_capacity":len(LABELS)},
 "heldout":"18860731-90", "heldout_total_tokens":len(hold),
 "heldout_distinct_tokens":len(unique),
 "heldout_cipher_tokens":hold,
 "prefix_survivors":curve,
 "distinct_token_survivors":distinct,
 "full_holdout_surviving_offsets":sorted(remaining),
 "full_holdout_survivor_count":len(remaining),
 "four_preregistered_keys":per_key,
 "negative_control":{"image":"18790724-5225","total_tokens":len(neg_codes),
                     "complete_survivors":negative_count,
                     "meaning":"different historical notice, no shared-key hypothesis assumed"},
 "sha256_inputs":{"77-90":hashlib.sha256(tsv.read_bytes()).hexdigest(),
                  "5225-444":hashlib.sha256(negative_text.read_bytes()).hexdigest()},
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "conclusion_scope":"Only a strict one-offset full notice, original Brachet 1851 labels and no-zero code-number model. Not a refutation of changing keys, reblocking, different dictionary or historical word meanings."
}
print("ALL_HOLDOUT_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
