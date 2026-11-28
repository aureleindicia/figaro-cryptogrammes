"""V 1896: exact rank-coding hypothesis and held-out missing label BODI.

A pre-registration for BODI=53 was committed before this script or BODI
facsimile inspection. This test checks a rule against ranks already printed
in an earlier TSV; it does NOT make rank 53 into a lexical decipherment.
"""
import csv,hashlib,json,collections,resource
from pathlib import Path
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
raw=src.read_bytes()
EXPECTED_SHA="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
assert hashlib.sha256(raw).hexdigest()==EXPECTED_SHA,(len(raw),hashlib.sha256(raw).hexdigest())
CONSONANTS="bcdfgjklmnprstvxz"
VOWELS="aeio"
FINALS="oaui"
assert len(CONSONANTS)==17
def encode_rank(n):
    if not isinstance(n,int) or n<0 or n>=68:raise ValueError(n)
    v,k=divmod(n,17)
    return "b"+VOWELS[v]+CONSONANTS[k]+FINALS[v]
def decode(token):
    t=token.lower().strip(".,;:!?")
    if len(t)!=4 or t[0]!="b" or t[1] not in VOWELS:return None
    v=VOWELS.index(t[1])
    if t[-1]!=FINALS[v] or t[2] not in CONSONANTS:return None
    return 17*v+CONSONANTS.index(t[2])
for n in range(68):assert decode(encode_rank(n))==n
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
assert len(rows)==55,len(rows)
observed=[]
mismatches=[]
for row in rows:
    tokens=row["groupes_b"].split()
    ranks=[int(s) for s in row["rangs_b"].split()]
    if len(tokens)!=len(ranks):
        mismatches.append({"image":row["image"],"reason":"number of labels differs", "tokens":tokens,"ranks":ranks})
        continue
    for token,rank in zip(tokens,ranks):
        computed=decode(token)
        entry={"image":row["image"],"token":token,"transcribed_rank":rank,"computed_rank":computed}
        observed.append(entry)
        if computed!=rank:mismatches.append(entry)
freq=collections.Counter(o["computed_rank"] for o in observed)
assert not mismatches,mismatches
assert encode_rank(53)=="bodi" and encode_rank(55)=="bogi"
# Consecutive controls registered in source before any BODI image:
for n,t in ((51,"bobi"),(52,"boci"),(54,"bofi"),(56,"boji"),
            (3,"bafo"),(16,"bazo"),(17,"beba"),(33,"beza"),
            (34,"bibu"),(47,"bitu"),(50,"bizu")):
    assert encode_rank(n)==t
out={"source":"v-corps-source-20261128.tsv","bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),
     "rows":len(rows),"checked_rank_occurrences":len(observed),
     "checked_distinct_ranks":len(freq),"mismatches":mismatches,
     "observed_rank_min":min(freq),"observed_rank_max":max(freq),
     "rule":{"consonants":CONSONANTS,"vowel_levels":VOWELS,"ending_levels":FINALS,
             "formula":"n=17*index(second vowel A,E,I,O)+index(third consonant in BCDFGJKLMNPRSTVXZ)",
             "first_character":"B","alphabet_size":68},
     "pre_registered_prediction":{"BODI":53},"additional_untested_prediction":{"BOGI":55},
     "neighbours":{t:decode(t) for t in ("bobi","boci","bodi","bofi","bogi","boji")},
     "previously_printed_controls":observed,
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"The transcribed ordinal labels are not external independently attested plain text. BODI and BOGI are predictions without their original fascimiles; no codebook publication or semantic word is identified."}
print("V_RANK_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
