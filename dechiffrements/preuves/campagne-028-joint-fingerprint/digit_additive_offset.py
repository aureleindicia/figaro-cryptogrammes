"""Exact all-key elimination for Brachet 5-digit 1..9 numbers + decimal offset with carry.

Mechanism: ciphertext C = (sourceBrachetNumber + offset) mod 100000;
the offset is CONSTANT within each announcement but MAY differ across
announcements. This is a structure-only necessary condition, not any
attribution to Brachet 1851 nor a plaintext hypothesis.

No Android scientific Python: execute on GitHub Actions only.
"""
from pathlib import Path
import csv,re,json,hashlib,resource
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
N=100000
FULL=(1<<N)-1
# Integer offsets k for which (-k)%N contains only digits 1...9.
bits=bytearray((N+7)//8)
for k in range(N):
    x=(-k)%N
    if all(d!="0" for d in f"{x:05d}"):
        bits[k>>3]|=1<<(k&7)
BASE=int.from_bytes(bits,"little")
assert BASE.bit_count()==9**5
def allowed_keys_for_code(c):
    # k admissible iff (c-k) mod N is a 5-digit base-9-without-zero label.
    return ((BASE<<c)|(BASE>>(N-c)))&FULL if c else BASE
def solve(codes):
    acc=FULL
    for c in sorted(set(codes)):
        acc&=allowed_keys_for_code(c)
        if not acc:break
    return acc
def unsat_core(codes):
    # Deterministic inclusion-minimal certificate, not minimum cardinality.
    cur=sorted(set(codes))
    assert solve(cur)==0
    for c in cur[:]:
        trial=[x for x in cur if x!=c]
        if solve(trial)==0:cur=trial
    assert solve(cur)==0
    assert all(solve([x for x in cur if x!=c])!=0 for c in cur)
    return cur
def extract(row):
    s=row["chiffre"]
    if row["image"]=="18860719-90":
        s=s.replace("Le 17 lis 64835, non 64325","")
    if row["image"]=="18860717-90":
        s=s.replace("64325","64835")
    five=[int(v) for v in re.findall(r"\b\d{4,5}\b",s) if int(v)>=10000]
    return five
files={}
rows=[]
for name in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    file=S/name
    raw=file.read_bytes()
    files[name]={"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    with file.open(encoding="utf-8") as f:
        for record in csv.DictReader(f,delimiter="\t"):
            nums=extract(record)
            mask=solve(nums)
            n=mask.bit_count()
            sample=[k for k in range(N) if (mask>>k)&1][:12] if n and n<1500 else []
            core=unsat_core(nums) if not n and nums else []
            rows.append({"id":record["image"],"source":name,
                         "five_digit_occurrences":len(nums),
                         "distinct_five_digit_codes":len(set(nums)),
                         "offsets_remaining":n,"key_sample":sample,
                         "impossible":bool(nums) and n==0,
                         "inclusion_minimal_unsat_core":core})
assert len(rows)==32,len(rows)
assert sum(x["five_digit_occurrences"] for x in rows)==253
# Ensure the binary rotation really matches direct modular arithmetic:
for c in (0,10000,15105,64835,99999):
    m=allowed_keys_for_code(c)
    for k in (0,1,7,1300,12345,54321,99999):
        assert bool(m>>k&1)==all(d!="0" for d in f"{(c-k)%N:05d}")
out={"model":"C=(S+k)%100000, S is five digits each in 1..9, k fixed inside each announcement",
 "source_files":files,"source_digit_alphabet":"123456789",
 "possible_source_labels":BASE.bit_count(),"tested_key_count":N,
 "announcements":len(rows),"five_digit_occurrences":253,
 "impossible_announcements":sum(x["impossible"] for x in rows),
 "possible_announcements":sum(x["offsets_remaining"]>0 for x in rows),
 "untestable_announcements":sum(not x["five_digit_occurrences"] for x in rows),
 "rows":rows,
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Only a constant decimal ADDITIVE offset with carry modulo 100000 within each announcement is tested. A different offset PER CODE, digitwise offsets, book renumbering, source codes with zeros, page/rank/column, different historical sources, and word-level transforms are not excluded. S is any 5-digit number without zero, a permissive superset of Brachet printed labels; zero survivors gives rigorous conditional exclusion. Positive survivors are not verified dictionary entries or plaintext."}
print("ADDITIVE_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
