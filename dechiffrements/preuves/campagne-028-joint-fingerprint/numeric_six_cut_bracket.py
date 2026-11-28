"""Identify both six-block additive segmentations of July31 after preregistration.
No lexical selection or reinterpretation of semicolon marks.
"""
from pathlib import Path
import csv,re,hashlib,resource,json,functools,itertools,math
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
file=D/"77-90-transcriptions.tsv"
rows={r["image"]:r["chiffre"] for r in csv.DictReader(file.open(encoding="utf-8"),delimiter="\t")}
text=rows["18860731-90"]
digits=lambda s:[int(x) for x in re.findall(r"\b\d{4,5}\b",s) if int(x)>=10000]
seq=digits(text)
assert len(seq)==15
n=len(seq);N=100000
S=[s for s in range(12111,51852) if "0" not in str(s)]
assert len(S)==26119
@functools.lru_cache(maxsize=None)
def bitset(c):
    m=0
    for s in S:m|=1<<((c-s)%N)
    return m
@functools.lru_cache(maxsize=None)
def keys(i,j):
    m=(1<<N)-1
    for c in set(seq[i:j]):m &= bitset(c)
    return m
real=[];total=0
for cuts in itertools.combinations(range(1,n),5):
    total+=1
    edge=(0,)+cuts+(n,)
    masks=[keys(edge[i],edge[i+1]) for i in range(6)]
    if not all(masks):continue
    cases=[]
    for i,m in enumerate(masks):
        k=(m & -m).bit_length()-1
        src=[(c-k)%N for c in seq[edge[i]:edge[i+1]]]
        assert all(12111<=s<=51851 and "0" not in str(s) for s in src)
        assert all((s+k)%N==c for s,c in zip(src,seq[edge[i]:edge[i+1]]))
        cases.append({"start":edge[i],"end":edge[i+1],"offset_count":m.bit_count(),
                      "representative_offset":k,"representative_source_labels":src})
    real.append({"cuts":cuts,"segments":cases})
assert total==math.comb(14,5)==2002
assert len(real)==2,len(real)
pieces=text.split(";");position=0;semi=[]
for piece in pieces[:-1]:
    position+=len(digits(piece));semi.append(position)
assert semi==[2,5,7,9,11],semi
out={
 "source":"18860731-90","original_edition":"Brachet Garnier 1851 original number domain 12111..51851 no zeros",
 "cipher_significant_tokens":seq,"printed_semicolon_boundaries":semi,
 "all_six_segmentations":total,"feasible_six_segmentations":len(real),
 "survivors":[dict(item, matches_with_real_semicolons=sorted(set(item["cuts"])&set(semi)),
                mismatches_with_real_semicolons=sorted(set(item["cuts"])-set(semi)),
                missed_printed_semicolons=sorted(set(semi)-set(item["cuts"]))) for item in real],
 "input_bytes":file.stat().st_size,"input_sha256":hashlib.sha256(file.read_bytes()).hexdigest(),
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Two solutions to artificially fixed 6-segment constraints are not a historical key identification. Original punctuated strings and data known before preregistration; all physical labels in allowed numerical range may not be printed words; existence and grammar unverified."
}
print("SIX_CUTS_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
