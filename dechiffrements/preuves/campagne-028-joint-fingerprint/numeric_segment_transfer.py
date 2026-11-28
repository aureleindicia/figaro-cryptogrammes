"""Preregistered discriminant: reuse a fixed Brachet-original additive offset from
21 July 1886's LAST 9 significant ciphertexts on two DISTINCT numbers in the
31 July 1886 holdout (69536 and 69521); no use of holdout in key selection.

Any survival is a necessary-condition result; no source dictionary entry or
historical plaintext is proved. Historical page max 51851 physically verified.
"""
from pathlib import Path
import csv,re,hashlib,resource,json,collections
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
src=csv.DictReader((D/"77-90-transcriptions.tsv").open(encoding="utf-8"),delimiter="\t")
rows={r["image"]:r["chiffre"] for r in src}
def codes(txt):
    return [int(s) for s in re.findall(r"\b\d{4,5}\b",txt) if int(s)>=10000]
train=codes(rows["18860721-90"])
hold=codes(rows["18860731-90"])
assert len(train)==10 and train[0]==28211
assert 69536 in train[1:] and 69536 in hold and 69521 in hold
LABELS=set(s for s in range(12111,51852) if "0" not in str(s))
assert len(LABELS)==26119
def is_printable(c,k):
    return (c-k)%100000 in LABELS
keys=[k for k in range(100000) if all(is_printable(c,k) for c in train[1:])]
assert len(keys)==270,(len(keys),train)
held_pair=[69536,69521]
surv=[k for k in keys if all(is_printable(c,k) for c in held_pair)]
only_repeated=[k for k in keys if is_printable(69536,k)]
assert len(only_repeated)==len(keys)
window_path=P/"brachet-diplomatic-windows.tsv"
lines=[line.split("\t") for line in window_path.read_text().splitlines() if line and not line.startswith("#")]
windows={int(t[1]):dict(page=int(t[0]),entry=t[2],kind=t[3]) for t in lines}
hits=[]
for k in surv:
    mapped={str(c):(c-k)%100000 for c in held_pair}
    hit={str(c):windows.get(mapped[str(c)]) for c in held_pair}
    if any(v is not None for v in hit.values()):
        hits.append({"key":k,"heldout_sources":mapped,"historical_window_entries":hit})
report={
 "construction_date":"1886-07-21","construction_code_slice":"9 significant five-digit tokens after 28211",
 "holdout_date":"1886-07-31","holdout_cipher_pair":[69536,69521],
 "source":"unmodified Brachet 1851 printed five-digit codes from 12111 through 51851, digits 1-9",
 "candidate_keys_before_holdout":len(keys),
 "after_holdout_two_distinct_codes":len(surv),
 "holdout_fraction":len(surv)/len(keys),
 "surviving_offsets":surv,
 "candidate_69536_source_numbers":sorted({(69536-k)%100000 for k in surv}),
 "candidate_69521_source_numbers":sorted({(69521-k)%100000 for k in surv}),
 "source_window_matches":hits,
 "source_windows_count":len(windows),
 "train_source_bytes":(D/"77-90-transcriptions.tsv").stat().st_size,
 "train_source_sha256":hashlib.sha256((D/"77-90-transcriptions.tsv").read_bytes()).hexdigest(),
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Construction slice selected retrospectively by prior minimal-segment DP; no independent labels. This holdout is predeclared with two distinct known ciphertext values, not plaintext. Bounds permit many labels absent from actual Brachet pages, and any source-window match is conditional, not a decipherment. A change of key between dates or renumbered book is not excluded by failure."
}
print("SEGMENT_TRANSFER_JSON="+json.dumps(report,ensure_ascii=False,sort_keys=True))
