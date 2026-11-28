"""Original Brachet 1851 constant-offset segments on 32 numeric Figaro adverts.
Reproducible *lower bound on number of additive-key segments*, not a key
discovery. Source labels from original printed span 12111..51851; lower end
is provisional. Repeat with 11111 as sensitivity when interpreting.
"""
from pathlib import Path
import csv,re,hashlib,resource,json,functools,collections
P=Path(__file__).parent
D=P.parent/"campagne-026-affine-historique"
N=100000
ALL=(1<<N)-1
SOURCE=[s for s in range(12111,51852) if "0" not in str(s)]
assert len(SOURCE)==26119
@functools.lru_cache(maxsize=None)
def keyset(c):
    m=0
    for s in SOURCE:
        m|=1<<((c-s)%N)
    return m
def parse(r):
    txt=r["chiffre"]
    if r["image"]=="18860719-90":txt=txt.replace("Le 17 lis 64835, non 64325","")
    if r["image"]=="18860717-90":txt=txt.replace("64325","64835")
    # Order is preserved: positions count ONLY significant five-digit numeric tokens.
    return [int(t) for t in re.findall(r"\b\d{4,5}\b",txt) if int(t)>=10000]
def solve(seq):
    n=len(seq)
    if n==0:return {"min_segments":0,"boundaries":[],"segments":[]}
    # dp[i] minimal count of runs covering seq[0:i], tie-break by lexicographically
    # smallest boundary list (deterministic).
    dp=[None]*(n+1)
    dp[0]=(0,[])
    for i in range(1,n+1):
        m=ALL
        options=[]
        for j in range(i-1,-1,-1):
            m&=keyset(seq[j])
            if not m:break
            assert dp[j] is not None
            options.append((dp[j][0]+1,dp[j][1]+[i]))
        assert options
        dp[i]=min(options,key=lambda x:(x[0],x[1]))
    endpoints=dp[n][1]
    result=[];start=0
    for end in endpoints:
        m=ALL
        for c in seq[start:end]:m&=keyset(c)
        assert m
        # The lowest set bit is reproducible and NOT chosen for lexical plausibility.
        k=(m & -m).bit_length()-1
        physical=[(c-k)%N for c in seq[start:end]]
        assert all(12111<=s<=51851 and "0" not in str(s) for s in physical)
        assert all((s+k)%N==c for s,c in zip(physical,seq[start:end]))
        result.append(dict(start=start,end_exclusive=end,code_count=end-start,
          source_numbers=physical,representative_key=k,admissible_key_count=m.bit_count()))
        start=end
    assert start==n
    # Minimality: each adjacent pair of optimized segments cannot be merged.
    # This is necessary but not a sufficient proof of global optimality; dp is exact.
    for a,b in zip(result,result[1:]):
        merged=ALL
        for c in seq[a["start"]:b["end_exclusive"]]:merged&=keyset(c)
        assert merged==0
    return {"min_segments":len(result),"boundaries":endpoints[:-1],"segments":result}
rows=[]
inputs={}
for filename in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    f=D/filename
    raw=f.read_bytes();inputs[filename]={"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw)}
    for r in csv.DictReader(f.open(encoding="utf-8"),delimiter="\t"):
        seq=parse(r)
        z=solve(seq)
        rows.append({"id":r["image"],"source_file":filename,"tokens":len(seq),
                     "sequence":seq,**z})
assert len(rows)==32
assert sum(r["tokens"] for r in rows)==253
special=["18790703-5225","18790724-5225","18860721-90","18860731-90",
         "18860717-90","18860828-77"]
report={
 "model":"Source original Brachet 1851 12111..51851 digits 1..9, C=(S+k_segment)%100000, arbitrary contiguous segment boundaries, phase starts each ad",
 "source_capacity_permissive":len(SOURCE),
 "files":inputs,"notices":len(rows),"tokens":253,
 "min_segments_distribution":dict(sorted(collections.Counter(z["min_segments"] for z in rows).items())),
 "total_min_segments":sum(z["min_segments"] for z in rows),
 "special_notices":[z for z in rows if z["id"] in special],
 "all_notices":[{"id":z["id"],"tokens":z["tokens"],"min_segments":z["min_segments"],"boundaries":z["boundaries"]} for z in rows],
 "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Bound 12111 is inferred, not physically established; 51851 physically printed. Lower bound on key changes depends on this source morphology and absence of zeros. The rule permits arbitrary change points and is not historically attributed. A representative key generates numerical labels that are not verified printed Brachet entries. No held-out plaintext, no confirmed lexeme, no predictive source identification."
}
print("SEGMENT_JSON="+json.dumps(report,ensure_ascii=False,sort_keys=True))
