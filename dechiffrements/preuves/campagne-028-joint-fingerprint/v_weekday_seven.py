"""Seven consonant day-header hypothesis for V, using independent base17 consonant order.
AKO=Monday was pre-registered before viewing 18960811b-V.jpg.
Never treat publication date as independently observed dispatch date.
"""
from pathlib import Path
import csv,datetime,json,hashlib,collections,resource
P=Path(__file__).parent
src=P/"v-corps-source-20261128.tsv"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
rows=list(csv.DictReader(src.open(encoding="utf-8"),delimiter="\t"))
assert len(rows)==55
consonants="BCDFGJK"
# Monday=0 ; the six earlier hypotheses map Abo Tue..Ajo Sun.
days={("A"+c+"O").lower():(i+1)%7 for i,c in enumerate(consonants)}
assert days=={"abo":1,"aco":2,"ado":3,"afo":4,"ago":5,"ajo":6,"ako":0}
out=[]
for r in rows:
    id=r["image"]
    if not id.endswith("-V"):continue
    stamp=datetime.datetime.strptime(id[:8],"%Y%m%d").date()
    first=r["chiffre"].split()[0].strip(".,;:!?").lower()
    if first not in days:continue
    implied=days[first]
    lag=(stamp.weekday()-implied)%7
    out.append({"image":id,"publication_day":stamp.isoformat(),
                "printed_prefix":first.upper(),"weekday_implied":implied,
                "weekday_publication":stamp.weekday(),
                "minimum_nonnegative_lag_days":lag,
                "hypothetical_issue_day":(stamp-datetime.timedelta(days=lag)).isoformat()})
assert len(out)==44,(len(out),out)
dist=dict(sorted(collections.Counter(x["minimum_nonnegative_lag_days"] for x in out).items()))
assert dist=={0:39,1:4,3:1},dist
ako=[x for x in out if x["printed_prefix"]=="AKO"]
assert len(ako)==1 and ako[0]["image"]=="18960811b-V"
assert ako[0]["hypothetical_issue_day"]=="1896-08-10"
result={"source":"v-corps-source-20261128.tsv","sha256":hashlib.sha256(raw).hexdigest(),
        "weekday_map":days,"covered":len(out),"minimum_lag_distribution":dist,
        "max_minimum_lag":max(x["minimum_nonnegative_lag_days"] for x in out),
        "nonzero_lag_cases":[x for x in out if x["minimum_nonnegative_lag_days"]],
        "ako_case":ako[0],"observations":out,
        "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "limits":"The computed previous weekday is a model-derived date, not an observed dispatch date; the lag model was suggested retrospectively by the published corpus. 44/44 lags <=3 is not blinded validation. The first-token-only rule excludes AGO inside V/A16; no plaintext is certified."}
print("V_WEEK7_JSON="+json.dumps(result,ensure_ascii=False,sort_keys=True))
