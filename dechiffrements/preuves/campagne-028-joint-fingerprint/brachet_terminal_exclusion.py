"""Independent brute-force certificate excluding ORIGINAL Brachet 1851 + constant
additive offset for historical 69536 in two pairs of Figaro notices.

Input bound comes from physically inspected FINAL printed folio 301, 'FIN',
highest printed code label 51851, not extrapolated pagination.
"""
import csv,re,json,hashlib,resource
from pathlib import Path
P=Path(__file__).parent
S=P.parent/"campagne-026-affine-historique"
end=P/"brachet-1851-terminal-diplomatic.tsv"
data=[l.split("\t") for l in end.read_text().splitlines() if l.strip() and not l.startswith("#")]
assert len(data)==2,data
last=next(x for x in data if x[1]=="301")
prev=next(x for x in data if x[1]=="300")
assert last[2:5]==["51851","Zz-","51851"] and last[-1]=="FIN"
assert last[5:7]==["24972","048fea81689121795f662ffc8eb37f7670fb8b20cb6a8b658bb434ed322f8bf7"]
assert prev[2:5]==["51822","Zigzag","0"]
terminal=int(last[4])
assert terminal==51851
records={}
for file in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for row in csv.DictReader((S/file).open(encoding="utf-8"),delimiter="\t"):
        id=row["image"]
        s=row["chiffre"]
        if id=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if id=="18860717-90":s=s.replace("64325","64835")
        records[id]=[int(t) for t in re.findall(r"\b\d{4,5}\b",s) if int(t)>=10000]
prior=json.loads((P/"digit-source-domain-results-46157713304.json").read_text())
assert len(prior["pairs"])==2 and prior["anchor_cipher"]==69536
results=[]
for pair in prior["pairs"]:
    ids=pair["dates"]
    codes=sorted(set(c for id in ids for c in records[id]))
    assert all(69536 in records[id] for id in ids)
    # Independent exhaustive enumeration without bitset rotation.
    valid=[]
    for k in range(100000):
        if all("0" not in f"{(c-k)%100000:05d}" for c in codes):
            valid.append((69536-k)%100000)
    numbers=sorted(valid)
    assert numbers==pair["candidate_numbers_for_69536"],(ids,len(numbers),len(pair["candidate_numbers_for_69536"]))
    assert all(v>terminal for v in numbers)
    results.append({"dates":ids,"unique_codes":len(codes),
                    "all_100000_offsets_tested":True,
                    "compatible_numeric_offsets_without_edition_bound":len(valid),
                    "minimum_source_number":min(numbers),
                    "maximum_source_number":max(numbers),
                    "last_source_label_printed_in_exact_Brachet_1851":terminal,
                    "closest_gap_above_last":min(numbers)-terminal,
                    "compatible_with_original_Brachet_1851":False})
output={"source_edition":"Brachet, Dictionnaire chiffré, Garnier 1851, Google Books b6NAAAAAcAAJ",
        "original_folio_final":301,
        "final_printed_number":terminal,
        "folio301_image_bytes":24972,"folio301_image_sha256":last[6],
        "folio300_image_bytes":46780,"folio300_image_sha256":prev[6],
        "folio301_text":"ZOO (51836) ZZ (51851) FIN",
        "protocol":"brute-force 100000 offsets for each historical pair, against exact final printed code bound",
        "tests":results,
        "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "limitations":"Strict exclusion of unmodified original Brachet 1851 numbered labels with one additive offset COMMON to both dates of a pair and no zero glyph in source labels. Renumbered derivative, other edition/book, different offsets by date or word, truncation or reblocking not excluded. Both original-image checks were human visual inspections; stored SHAs are physical provenance and images remain in authorized Android source folder. No literary decipherment."}
print("BRACHET_END_JSON="+json.dumps(output,ensure_ascii=False,sort_keys=True))
