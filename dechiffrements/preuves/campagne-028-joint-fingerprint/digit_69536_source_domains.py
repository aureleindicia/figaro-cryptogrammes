"""Exact source-number domains for repeated 69536 under additive book-code model.

Inspect historical source windows only AFTER enumerating potential numbers;
comparison is against the already-read Brachet 1851 diplomatic TSV.
No plaintext labels assumed and no dictionary attributed on score alone.
"""
from pathlib import Path
import csv,re,hashlib,collections,json,resource
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
N=100000;FULL=(1<<N)-1
bits=bytearray((N+7)//8)
for k in range(N):
    if all(c!="0" for c in f"{(-k)%N:05d}"):
        bits[k>>3]|=1<<(k&7)
base=int.from_bytes(bits,"little")
def allowed(c):
    return ((base<<c)|(base>>(N-c)))&FULL
def words(record):
    s=record["chiffre"]
    if record["image"]=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
    if record["image"]=="18860717-90":s=s.replace("64325","64835")
    return [int(x) for x in re.findall(r"\b\d{4,5}\b",s) if int(x)>=10000]
rows={}
for fn in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for r in csv.DictReader((S/fn).open(encoding="utf-8"),delimiter="\t"):
        rows[r["image"]]=words(r)
def keyset(ids):
    mask=FULL
    for id in ids:
        for c in sorted(set(rows[id])):
            mask &= allowed(c)
    return mask
br=P/"brachet-diplomatic-windows.tsv"
diplomatic=[]
for line in br.read_text().splitlines():
    if not line or line.startswith("#"):continue
    pg,num,entry,kind=line.split("\t",3)
    diplomatic.append({"page":int(pg),"number":int(num),"entry":entry,"kind":kind})
out=[]
for ids in [["18790703-5225","18790724-5225"],["18860721-90","18860731-90"]]:
    assert all(69536 in rows[id] for id in ids)
    m=keyset(ids)
    K=[k for k in range(N) if m>>k&1]
    nums=sorted({(69536-k)%N for k in K})
    assert len(K)==len(nums)
    overlap=[z for z in diplomatic if z["number"] in nums]
    out.append({"dates":ids,"surviving_additive_keys":len(K),
        "candidate_numbers_for_69536":nums,
        "min_candidate":min(nums) if nums else None,
        "max_candidate":max(nums) if nums else None,
        "candidate_prefix_counts":dict(sorted(collections.Counter(str(n)[:2] for n in nums).items())),
        "verified_brachet_window_matches":overlap,
        "source_digits_nonzero":all("0" not in str(n) and len(str(n))==5 for n in nums)})
result={"anchor_cipher":69536,"brachet_windows_sha256":hashlib.sha256(br.read_bytes()).hexdigest(),
        "brachet_window_entries_count":len(diplomatic),
        "conditions":"Source 5-digit 1..9 label, additive C=(S+k)%100000, same k across dates within each pair",
        "pairs":out,
        "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "limitations":"Printed Brachet window entries are a tiny non-random subset of the full lexicon; no match is NOT evidence that all candidate numbers are absent from Brachet. Positive matches are only conditional word candidates, never a decipherment. Keys change between 1879 and 1886 unless independently proven identical."}
print("SOURCE_DOMAIN_JSON="+json.dumps(result,ensure_ascii=False,sort_keys=True))
