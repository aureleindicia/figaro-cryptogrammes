"""Frozen chronological transfer test of constant additive base-10 offsets.

Construction 3 July 1879 (5225), controls 10/17/24/31 July 1879.
Separate 21 July 1886 construction, 31 July 1886 control (90).
Necessary condition on five-digit labels with digits 1..9 only.
"""
from pathlib import Path
import csv,re,hashlib,json,resource
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
N=100000;FULL=(1<<N)-1
bits=bytearray((N+7)//8)
for k in range(N):
    if all(ch!="0" for ch in f"{(-k)%N:05d}"):
        bits[k>>3]|=1<<(k&7)
BASE=int.from_bytes(bits,"little")
assert BASE.bit_count()==59049
def allowed(c):
    return (((BASE<<c)|(BASE>>(N-c)))&FULL) if c else BASE
def keys(codes):
    acc=FULL
    for c in sorted(set(codes)):
        acc&=allowed(c)
        if not acc:break
    return acc
def extract(row):
    s=row["chiffre"]
    if row["image"]=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
    if row["image"]=="18860717-90":s=s.replace("64325","64835")
    return [int(t) for t in re.findall(r"\b\d{4,5}\b",s) if int(t)>=10000]
files={}
records={}
for fn in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    f=S/fn;raw=f.read_bytes()
    files[fn]={"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw)}
    for row in csv.DictReader(f.open(encoding="utf-8"),delimiter="\t"):
        records[row["image"]]=extract(row)
experiments=[
 ("1879-5225-July","18790703-5225",["18790710-5225","18790717-5225","18790724-5225","18790731-5225"],[69536]),
 ("1886-90-July","18860721-90",["18860731-90"],[69536])]
result=[]
for name,train,controls,anchors in experiments:
    tr=keys(records[train]);assert tr
    steps=[];running=tr
    for t in controls:
        independent=tr&keys(records[t])
        running&=keys(records[t])
        steps.append({"control":t,"control_tokens":len(records[t]),
            "keys_control_alone":keys(records[t]).bit_count(),
            "keys_train_and_control":independent.bit_count(),
            "keys_cumulative_with_all_prior_controls":running.bit_count(),
            "train_and_control_impossible":independent==0})
    common_keys=tr
    for c in controls:common_keys&=keys(records[c])
    # Domain of source index for an anchor under the construction day's keys.
    domain=sorted({(c-k)%N for c in anchors for k in range(N) if tr>>k&1})
    result.append({"name":name,"construction":train,"construction_token_count":len(records[train]),
                   "construction_key_count":tr.bit_count(),
                   "ordered_controls":steps,
                   "all_dates_common_key_count":common_keys.bit_count(),
                   "anchor_codes":anchors,"source_index_candidates_if_train_only":len(domain),
                   "candidate_source_index_examples":domain[:16]})
# Distinguish opposite hypothesis: each day may choose a new key and
# same printed cipher code need not then denote one common book entry.
assert len(result)==2
out={"model":"single additive offset k modulo 100000 constant across dates in same series",
     "sources":files,"experiments":result,
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limitations":"The same-key-across-dates hypothesis is conditional, not a given. The holdouts' ciphertext was historically known, and no held-out plaintext labels were available. Positive keys are necessary-only and do not identify actual Brachet entries. No new decipherment."}
print("TRANSFER_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
