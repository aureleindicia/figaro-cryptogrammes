"""V 1896: audit of all B-shaped words against the existing base-17 grammar.

This test is about authentic cipher typography, not plaintext. BIGN/BIJO
were inspected materially on 2026-11-28, so their proposed neighbours
are retrospective NOT preregistered or independent validation.
"""
import csv, re, json, hashlib, resource, collections
from pathlib import Path
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
assert len(rows)==55
CONS="BCDFGJKLMNPRSTVXZ"
VOWELS="AEIO";FINALS="OAUI"
def encode(rank):
    v,c=divmod(rank,len(CONS))
    return "B"+VOWELS[v]+CONS[c]+FINALS[v]
def rank_of(token):
    t=token.upper()
    if len(t)!=4 or t[0]!="B" or t[1] not in VOWELS or t[2] not in CONS:return None
    v=VOWELS.index(t[1])
    if t[-1]!=FINALS[v]:return None
    return 17*v+CONS.index(t[2])
def hamming(a,b):
    return sum(x!=y for x,y in zip(a,b))
candidate_pattern=re.compile(r"\bB[AEIO][BCDFGJKLMNPRSTVXZ][A-Z]\b",re.I)
found=[]
for row in rows:
    for m in candidate_pattern.finditer(row["chiffre"]):
        token=m.group().upper()
        ordinal=rank_of(token)
        neighbors=sorted([{"predicted":encode(n),"rank":n} for n in range(68)
                          if hamming(token,encode(n))==1],key=lambda z:z["rank"]) if ordinal is None else []
        found.append({"image":row["image"],"token":token,"valid":ordinal is not None,
                      "rank":ordinal,"one_letter_neighbors":neighbors})
valid=[x for x in found if x["valid"]]
invalid=[x for x in found if not x["valid"]]
assert len(valid)==48,(len(valid),len(invalid))
assert [(z["image"],z["token"]) for z in invalid]==[("18960912-V","BIGN"),("18960912-V","BIJO")],invalid
assert any(z["rank"]==38 and z["predicted"]=="BIGU" for z in invalid[0]["one_letter_neighbors"])
assert any(z["rank"]==39 and z["predicted"]=="BIJU" for z in invalid[1]["one_letter_neighbors"])
assert not any(z["token"] in ("BODI","BOGI") for z in found)
result={"source":"v-corps-source-20261128.tsv","source_bytes":len(raw),
 "source_sha256":hashlib.sha256(raw).hexdigest(),
 "v_ads":sum(r["image"].endswith("-V") for r in rows),
 "b_shaped_tokens":len(found),"grammar_valid_tokens":len(valid),
 "grammar_exceptions":invalid,
 "image_18960912_V":{"bytes":54332,"sha256":"9a70034f31a19b3f405811bd16f57248a2c51f27441344ffc094163ff437b6c5",
 "material_reading":"V Ago bign bijo larpo nula ...",
 "inspection":"visually confirmed 2026-11-28; neither spelling silently corrected"},
 "nearby_observed":{"before":{"image":"18960911-V","code":"BIFU","rank":37},
                     "after":{"image":"18960915-V","code":"BILU","rank":41}},
 "hypotheses":[
 {"name":"strict_B17_all_B_shaped_tokens","status":"falsified","contradictions":["BIGN","BIJO"]},
 {"name":"B17_valid_subset_only","status":"consistent_with_48_annotations","domain":"strict final vowel O/A/U/I by palier"},
 {"name":"two_typographic_errors_BIGN_BIGU_BIJO_BIJU","status":"unverified retrospective candidate","rank_predictions":[38,39]},
 {"name":"variant_cipher_final_letters","status":"unverified","needed":"independent key rule predicting printed N and O rather than U"}],
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"The material witness was inspected before this program; proposals BIGU and BIJU are not blinded. Rank annotation is derived from the same words, not external semantics. OCR only a locator, not evidence. No confirmed plaintext or BODI verification."}
print("V_GRAMMAR_JSON="+json.dumps(result,ensure_ascii=False,sort_keys=True))
