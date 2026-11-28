"""Deterministic punctuation-restricted offset segment test, preregistered
PREREGISTER-SEMICOLON-KEY-RESETS-20261128.md.
Only literal semicolons are key-change boundaries, not abbreviations / dots.
Brachet original source labels used as permissible overapproximation.
"""
from pathlib import Path
import csv,re,hashlib,resource,json,functools,collections,itertools,math
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
N=100000
SOURCES=[s for s in range(12111,51852) if "0" not in str(s)]
assert len(SOURCES)==26119
@functools.lru_cache(maxsize=None)
def keyset(c):
    m=0
    for s in SOURCES:m |= 1<<((c-s)%N)
    return m
def codes(text):
    return [int(x) for x in re.findall(r"\b\d{4,5}\b",text) if int(x)>=10000]
def intersection(nums):
    m=(1<<N)-1
    for c in set(nums):
        m &= keyset(c)
        if not m:break
    return m
def segment(text):
    chunks=text.split(";")
    chunks_codes=[codes(s) for s in chunks]
    flat=[c for group in chunks_codes for c in group]
    starts=[];x=0
    for group in chunks_codes[:-1]:
        x+=len(group);starts.append(x)
    return flat,chunks_codes,starts
files=("5225-444-transcriptions.tsv","77-90-transcriptions.tsv")
out=[]
for fn in files:
    for row in csv.DictReader((D/fn).open(encoding="utf-8"),delimiter="\t"):
        cipher=row["chiffre"]
        if row["image"]=="18860719-90":cipher=cipher.replace("Le 17 lis 64835, non 64325","")
        if row["image"]=="18860717-90":cipher=cipher.replace("64325","64835")
        seq,groups,boundaries=segment(cipher)
        amounts=[intersection(g).bit_count() for g in groups]
        assert sum(len(g) for g in groups)==len(seq)
        out.append({"id":row["image"],"all_tokens":seq,"boundaries":boundaries,
             "clause_sizes":[len(g) for g in groups],"possible_offsets_per_clause":amounts,
             "all_clauses_feasible":all(z>0 for z in amounts),
             "full_notice_one_offset":bool(intersection(seq))})
assert len(out)==32
assert sum(len(o["all_tokens"]) for o in out)==253
jul31=next(o for o in out if o["id"]=="18860731-90")
jul21=next(o for o in out if o["id"]=="18860721-90")
assert len(jul31["all_tokens"])==15
assert jul31["all_tokens"][:6]==[38101,34202,69536,38101,69521,12128]
# Number of nonempty-token clauses can be less than number of typographical
# clauses, because a segment may contain no 5-digit cipher.
nonempty_count=sum(x>0 for x in jul31["clause_sizes"])
n=len(jul31["all_tokens"])
@functools.lru_cache(maxsize=None)
def feasible(a,b):
    return bool(intersection(jul31["all_tokens"][a:b]))
adversarial={}
for k in sorted({nonempty_count,len(jul31["clause_sizes"])}):
    if k>n:continue
    checked=0;ok=0;boundary_included=0
    for cuts in itertools.combinations(range(1,n),k-1):
        checked+=1
        bounds=(0,)+cuts+(n,)
        if all(feasible(bounds[j],bounds[j+1]) for j in range(k)):
            ok+=1
            if 5 in cuts:boundary_included+=1
    assert checked==math.comb(n-1,k-1)
    adversarial[str(k)]={"tested_segmentations":checked,"feasible_segmentations":ok,
        "fraction_feasible":ok/checked,
        "feasible_with_cut_after_first_five_tokens":boundary_included}
# Pair of first two clauses: only conditional for July31
firsttwo=jul31["all_tokens"][:jul31["clause_sizes"][0]+jul31["clause_sizes"][1]]
common_firsttwo=intersection(firsttwo).bit_count()
summary={
 "rule":"Brachet 1851 12111..51851 no zero, one additive offset per literal-semicolon-delimited clause, no edits",
 "notices":len(out),"significant_tokens":sum(len(o["all_tokens"]) for o in out),
 "notices_with_semicolon":sum(len(o["clause_sizes"])>1 for o in out),
 "notices_all_clauses_feasible":sum(o["all_clauses_feasible"] for o in out),
 "notices_any_impossible_clause":[o["id"] for o in out if not o["all_clauses_feasible"]],
 "july21":jul21,"july31":jul31,
 "july31_first_two_clauses_common_keys":common_firsttwo,
 "july31_adversarial_equal_segment_count":adversarial,
 "all_notices":[{k:v for k,v in x.items() if k!="all_tokens"} for x in out],
 "input_shas":{f:hashlib.sha256((D/f).read_bytes()).hexdigest() for f in files},
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Ciphertexts and punctuation known before model. Semicolons alone may not mark historical cipher resets, short clauses are easily feasible, no physical word entries/grammatical passages verified; source lower bound provisional and source-number set is permissive. Failure doesn't refute variable keys or a renumbered book."
}
print("CLAUSE_KEYS_JSON="+json.dumps(summary,ensure_ascii=False,sort_keys=True))
