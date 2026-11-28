"""Anbie 1882: global necessary cross-word compatibility, not plaintext discovery.
This consumes the frozen per-word candidate lists from 46150425709 and never
re-runs the original 6-minute ordinal solver.  Necessary, not sufficient, for a
single underlying assignment.  No historical plaintext labels are introduced.
"""
import json,collections,hashlib,time,resource
from pathlib import Path
P=Path(__file__).parent
inp=P/"ordinal-results-46150425709.json"
doc=json.loads(inp.read_text())
assert len(doc["models"])==12
feasible=[m for m in doc["models"] if m.get("feasible")]
assert len(feasible)==2
def constraints(word,plain,marks):
    # Return letter -> distinct cipher classes assigned to that clear letter.
    # An unmarked letter selects a class member but not its internal ordinal.
    out=collections.defaultdict(set)
    ords=collections.defaultdict(set)
    for c,p,m in zip(word,plain,marks):
        out[p].add(c)
        if m: ords[(c,m)].add(p)
    return out,ords
def necessary(a,b,mode):
    # Model single_N_alias permits only plaintext N to use both O and V.
    # No other clear letter may belong to two cipher classes.
    ca,oa=constraints("CNAOIT",a,[2,3,0,0,0,2])
    cb,ob=constraints("NBSOE",b,[0,0,0,0,0])
    for p in ca.keys()|cb.keys():
        cs=ca.get(p,set())|cb.get(p,set())
        if len(cs)>1 and not (mode=="single_N_alias" and p=="N" and cs=={"O","V"}):
            return False
    for mark in oa.keys()|ob.keys():
        if len(oa.get(mark,set())|ob.get(mark,set()))>1:return False
    return True
def run(m):
    aa=m["reserved"][0]["strings"]; bb=m["reserved"][1]["strings"]
    assert len(aa)==1337 and len(bb)==10718
    aa=sorted(set(aa)); bb=sorted(set(bb))
    assert len(aa)==1337 and len(bb)==10718
    mode=m["mode"]
    total=len(aa)*len(bb)
    ok=0
    by_first=collections.Counter()
    by_second=collections.Counter()
    for a in aa:
        for b in bb:
            if necessary(a,b,mode):
                ok+=1;by_first[a]+=1;by_second[b]+=1
    positive=[(a,b) for a,b in [("GRANCS","LIGNE"),("GRANCS","SIGNE"),("GRANCS","RIENS")] if a in aa and b in bb]
    pairs={a+"/"+b:necessary(a,b,mode) for a,b in positive}
    assert pairs.get("GRANCS/LIGNE") is False
    assert 0<ok<total
    return {"mode":mode,"direction":m["orientation"],"unmarked_first":m["default_first"],
        "candidates_a":len(aa),"candidates_b":len(bb),
        "independent_pair_product":total,"necessary_global_pairs":ok,
        "necessarily_excluded_pairs":total-ok,
        "remaining_ratio":ok/total,
        "a_with_any_partner":len(by_first),"b_with_any_partner":len(by_second),
        "auxiliary_examples":pairs,
        "witness_pair_first": next(((a,b) for a in aa for b in bb if necessary(a,b,mode)),None)}
t=time.monotonic()
results=[run(m) for m in feasible]
assert results[0]["necessary_global_pairs"]==results[1]["necessary_global_pairs"] or results
out={"source":"46150425709","source_sha256":hashlib.sha256(inp.read_bytes()).hexdigest(),"results":results,
"elapsed_seconds":round(time.monotonic()-t,3),"ru_maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
"limitations":"Necessary global class constraints, not sufficient for alphabetic ordinal order or an exact joint witness. Both reserved ciphertexts were known when hypotheses were formulated. Do not promote examples as plaintext."}
print("JOINT_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
