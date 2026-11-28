"""Original 1851 Brachet + constant additive key per INDIVIDUAL notice:
four authentic occurrences of Figaro cipher 69536, independently of any
assumption that a key is shared between dates.
"""
from pathlib import Path
import csv,re,json,hashlib,resource
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
terminal=P/"brachet-1851-terminal-diplomatic.tsv"
end=[z.split("\t") for z in terminal.read_text().splitlines() if z and not z.startswith("#")]
assert any(z[1]=="301" and z[2]=="51851" and z[-1]=="FIN" for z in end)
LAST=51851
sources={}
for fn in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for row in csv.DictReader((S/fn).open(encoding="utf-8"),delimiter="\t"):
        text=row["chiffre"]
        if row["image"]=="18860719-90":text=text.replace("Le 17 lis 64835, non 64325","")
        if row["image"]=="18860717-90":text=text.replace("64325","64835")
        sources[row["image"]]=[int(x) for x in re.findall(r"\b\d{4,5}\b",text) if int(x)>=10000]
targets=["18790703-5225","18790724-5225","18860721-90","18860731-90"]
results=[]
for id in targets:
    nums=sorted(set(sources[id]))
    assert 69536 in nums
    compatible=[]
    for k in range(100000):
        if all("0" not in f"{(c-k)%100000:05d}" for c in nums):
            compatible.append((k,(69536-k)%100000))
    in_printed=[(k,s) for k,s in compatible if s<=LAST]
    results.append({"image":id,"total_five_digit_tokens":len(sources[id]),
         "unique_five_digit_tokens":len(nums),"all_100000_offsets_tested":True,
         "keys_morphologically_possible":len(compatible),
         "min_source_of_69536":min(s for _,s in compatible),
         "max_source_of_69536":max(s for _,s in compatible),
         "keys_with_69536_in_original_Brachet_printed_range":len(in_printed),
         "source_numbers_within_brachet_range":sorted(set(s for _,s in in_printed)),
         "strict_exclusion_if_all_codes_Brachet_original_and_single_key":not bool(in_printed)})
out={"source":"Brachet 1851 original final folio 301 -> last code 51851",
     "exact_Brachet_last_label":LAST,
     "dates":targets,"results":results,
     "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limits":"Only tests numerical-range NECESSITY for the code 69536 and nonzero source digits; even keys surviving do not validate actual printed Brachet word entries or semantic plaintext. Per-word offsets, reindexing, non-original sources, page-rank and transforms besides additive C=(S+k)%100000 remain open."}
print("BRACHET_SINGLE_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
