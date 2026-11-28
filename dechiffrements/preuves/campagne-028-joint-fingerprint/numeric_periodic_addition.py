"""Preregistered periodic additive states test on historical Figaro numeric notices.

TEST defined before running: for each notice, cipher tokens with >=5 significant
digits are C=(S+k_(token_index modulo P)) % 100000, source S within numbered
labels 12111..51851 of the original Brachet 1851, and all source digits 1..9.
The period P is fixed a priori at P=1,2,3,4 (not selected after outcomes).
The starting phase is token0 at index0. This is a necessary-condition filter,
not evidence that the period mechanism was historically used.
"""
from pathlib import Path
import csv,re,hashlib,resource,json,math
PTH=Path(__file__).parent
S=PTH.parent/"campagne-026-affine-historique"
LIMIT_LOW=12111
LIMIT_HIGH=51851
N=100000
# Source labels: deliberately permissive as many 1-9 values in range may not
# actually be printed entries in the original dictionary.
source=[s for s in range(LIMIT_LOW,LIMIT_HIGH+1) if "0" not in str(s)]
assert len(source)>0
# Vector of offsets k for each C when S in source.
# Cache by C for better runtime but validate exact formulas.
cache={}
def allowed(c):
    if c not in cache:
        cache[c]={ (c-s)%N for s in source }
    return cache[c]
rows={}
for fn in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for row in csv.DictReader((S/fn).open(encoding="utf-8"),delimiter="\t"):
        txt=row["chiffre"]
        if row["image"]=="18860719-90":txt=txt.replace("Le 17 lis 64835, non 64325","")
        if row["image"]=="18860717-90":txt=txt.replace("64325","64835")
        # No 4-digit code read as 5-digit; preserves diplomatic sequence.
        rows[row["image"]]=[int(t) for t in re.findall(r"\b\d{4,5}\b",txt) if int(t)>=10000]
targets=["18790703-5225","18790724-5225","18860721-90","18860731-90"]
assert all(69536 in rows[id] for id in targets)
def period_solve(seq,p):
    groups=[seq[i::p] for i in range(p)]
    possibilities=[]
    for group in groups:
        ks=set(range(N))
        for c in set(group):
            ks.intersection_update(allowed(c))
            if not ks:break
        possibilities.append(ks)
    return possibilities
def stats(ids,p):
    # Each notice restarts phase at its first *5-digit* ciphertext token.
    # Shared-phase transfer assumes both authors restart identically.
    grouped=[period_solve(rows[id],p) for id in ids]
    common=[set.intersection(*(g[j] for g in grouped)) for j in range(p)]
    return dict(period=p,per_notice=[dict(id=id,token_count=len(rows[id]),
            keys_per_phase=[len(v) for v in group],all_phases_feasible=all(map(bool,group)))
            for id,group in zip(ids,grouped)],
       common_keys_per_phase=[len(v) for v in common],
       shared_periodic_key_feasible=all(map(bool,common)),
       # no huge Cartesian materialization
       possible_key_tuples=math.prod(len(v) for v in common),
       first_examples_of_shared_offsets=[sorted(v)[:4] for v in common])
pairs=[["18790703-5225","18790724-5225"],["18860721-90","18860731-90"]]
res=[{"ids":ids,"period_results":[stats(ids,p) for p in (1,2,3,4)]} for ids in pairs]
out={"model":"five-significant-digit codes, 1..9 printed label 12111..51851, additive offsets alternating by code token count, phase restart each notice",
     "periods_predeclared":[1,2,3,4],
     "source_label_capacity_upper_bound":len(source),"actual_source_entries_not_verified":True,
     "pair_tests":res,
     "one_notice_tests":[{"id":"18860721-90","periods":[stats(["18860721-90"],p) for p in (1,2,3,4)]}],
     "input_files":{fn:{"size":(S/fn).stat().st_size,"sha256":hashlib.sha256((S/fn).read_bytes()).hexdigest()} for fn in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv")},
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limitations":"Phases derived only from significant 5-digit tokens, not original mixed 4/5 length fields. Four periods tested, no historical proof of alternating key. Bounds and 1-9 morphology necessary but do not validate actual Brachet entries. A successful periodic model is not a plaintext decipherment. May produce many false positives. Distinct keyword conventions and codebook derivatives remain untested."}
print("PERIODIC_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
