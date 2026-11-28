"""Rechiffrement independent of key selection for four preregistered candidate
Brachet 1851 keys, nine significant source tokens of 21 July 1886 and
two repeated ciphertext tokens of 31 July 1886.
No new lexical fitting. The dictionary's almost contiguous no-zero numbering
means existence of printed entries has essentially ZERO discriminating value.
"""
from pathlib import Path
import csv,re,json,hashlib,resource,collections
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
path=P/"brachet-20261128-complete-nine-physical-keys.tsv"
raw=path.read_bytes()
rows=[r for r in csv.DictReader((line for line in raw.decode().splitlines() if not line.startswith("#")),delimiter="\t")]
assert len(rows)==36
keys=[21543,21544,21547,21550]
ordered=[64835,43802,47108,35742,57908,64821,59019,69536,70119]
real={}
for r in rows:
    k,c,n=map(int,(r["key"],r["cipher"],r["printed_number"]))
    assert k in keys and c in ordered and len(str(n))==5 and "0" not in str(n)
    assert 12111<=n<=51851 and (n+k)%100000==c,(k,c,n)
    assert len(r["image_sha256"])==64 and int(r["image_bytes"])>10000
    assert (k,c) not in real
    real[(k,c)]=r
assert len(real)==36
byid={}
for row in csv.DictReader((D/"77-90-transcriptions.tsv").open(encoding="utf-8"),delimiter="\t"):
    byid[row["image"]]=row["chiffre"]
s=byid["18860721-90"]
actual=[int(t) for t in re.findall(r"\b\d{4,5}\b",s) if int(t)>=10000]
assert actual[1:]==[64835,43802,47108,35742,57908,64821,59019,69536,70119],actual
held=byid["18860731-90"]
holdtokens=[int(t) for t in re.findall(r"\b\d{4,5}\b",held) if int(t)>=10000]
assert holdtokens.count(38101)==2 and holdtokens.count(34202)==3
hold_dipl=P/"brachet-20261128-preregistered-diplomatic-controls.tsv"
observed=[r for r in csv.DictReader((line for line in hold_dipl.read_text().splitlines() if not line.startswith("#")),delimiter="\t")]
heldlines={(int(r["key"]),int(r["cipher"])):r for r in observed if int(r["cipher"]) in (38101,34202)}
assert len(heldlines)==8
prior=json.loads((P/"numeric-segment-transfer-results-46160212338.json").read_text())
assert len(prior["surviving_offsets"])==264 and all(k in prior["surviving_offsets"] for k in keys)
result=[]
for k in keys:
    lex=[]
    for c in ordered:
        r=real[(k,c)]
        lex.append({"cipher":c,"printed_code":int(r["printed_number"]),"entry":r["entry"],"kind":r["kind"],"page":int(r["folio"])})
    out_held=[{"cipher":c,"printed_code":int(heldlines[(k,c)]["printed_number"]),"entry":heldlines[(k,c)]["printed_entry"],
         "kind":heldlines[(k,c)]["kind"]} for c in (38101,34202)]
    for h in out_held:assert (h["printed_code"]+k)%100000==h["cipher"]
    result.append({"key":k,"lexemes":lex,"repeated_holdout_31july":out_held,
         "incomplete_stems_in_nine_codes":sum(z["kind"]=="prefix" for z in lex),
         "numeric_roundtrip_exact":True})
output={
 "source_original_edition":"Brachet Garnier 1851, b6NAAAAAcAAJ",
 "original_notice":"18860721-90.jpg",
 "nine_cipher_codes":ordered,"heldout_notice":"18860731-90.jpg",
 "heldout_repeated_codes":{"38101":2,"34202":3},
 "four_keys_selected_retroactively":True,
 "prior_heldout_key_count":264,
 "key_tests":result,
 "physical_tsv_bytes":len(raw),"physical_tsv_sha256":hashlib.sha256(raw).hexdigest(),
 "source_input_sha256":hashlib.sha256((D/"77-90-transcriptions.tsv").read_bytes()).hexdigest(),
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "conclusion":"Exact numeric roundtrips but NO independently confirmed decoded French passage, key or dictionary attribution. All candidate keys produce at least two incomplete entry stems among nine significant tokens. The physical entry EXISTENCE is mostly tautological under a contiguous all-nozero Brachet codebook; content and grammar are the discriminants, and none supplies coherent text. Prefixes could be part of a word-forming convention not tested, so do not claim formal impossibility. Four candidate offsets selected after lexical windows; 264 other offsets not lexically transcribed."
}
print("COMPLETE_NINE_JSON="+json.dumps(output,ensure_ascii=False,sort_keys=True))
