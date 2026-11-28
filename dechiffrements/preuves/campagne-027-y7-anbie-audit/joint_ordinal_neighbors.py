"""Anbie 1882: deterministic one-edit neighbourhood tests of the exact joint CSP.
Tests selected before executing exact completion counts. Not historical plaintext.
"""
from pathlib import Path
import json,hashlib,time,resource,collections
P=Path(__file__).parent
src=P/"ordinal_classes.py"
frozen=P/"ordinal-results-46150425709.json"
assert hashlib.sha256(frozen.read_bytes()).hexdigest()=="4dcf86157197e9d69ecb231bd43d0e255c30b40781a14b426f4efb0d9270f90c"
prior=json.loads(frozen.read_text())
code=src.read_text()
assert code.count("    result=[]")==1
prefix=code.split("    result=[]")[0]+"    return count, classes, opts, ordered, allowed, fixed, req\n"
space={"__file__":str(src),"__name__":"anbie_joint_neighbor_prefix"}
exec(compile(prefix,str(src),"exec"),space)
build=space["build"]
def one_edit(a,b):
    return len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==1
def select(anchor,available):
    # No semantic filters or plaintext plausibility scores: first and last
    # lexical neighbours of each one-letter position, capped at 2*len(anchor).
    out=[]
    for i in range(len(anchor)):
        neighbours=sorted({w for w in available if one_edit(anchor,w) and w[i]!=anchor[i]})
        if neighbours:
            for w in (neighbours[0],neighbours[-1]):
                if w not in out:out.append(w)
    return out
def make_extra(a,b):
    return tuple(sorted(set(
        [(c,m,p) for c,m,p in zip("CNAOIT",[2,3,0,0,0,2],a)]+
        [(c,m,p) for c,m,p in zip("NBSOE",[0,0,0,0,0],b)]
    )))
anchor_a="DRANCS";anchor_b="LIGNE"
base=next(m for m in prior["models"] if m.get("feasible") and m["mode"]=="leave_conflict_unlabelled")
A=set(base["reserved"][0]["strings"]);B=set(base["reserved"][1]["strings"])
assert anchor_a in A and anchor_b in B
nei_a=select(anchor_a,A);nei_b=select(anchor_b,B)
pairs=[(a,anchor_b,"CNAOIT_one_edit") for a in nei_a]+[(anchor_a,b,"NBSOE_one_edit") for b in nei_b]
assert len(pairs)>=8,len(pairs)
assert len(pairs)==len(set((a,b) for a,b,_ in pairs))
t=time.monotonic();tests=[]
for mode in ("leave_conflict_unlabelled","single_N_alias"):
    matching=next(m for m in prior["models"] if m.get("feasible") and m["mode"]==mode)
    assert matching["reserved"][0]["strings"]==base["reserved"][0]["strings"]
    assert matching["reserved"][1]["strings"]==base["reserved"][1]["strings"]
    count,classes,opts,ordered,allowed,fixed,req=build(1,False,mode)
    for a,b,axis in pairs:
        extra=make_extra(a,b)
        n=count(extra)
        tests.append({"mode":mode,"cipher_pair":["CNAOIT","NBSOE"],"plain_pair":[a,b],
          "axis":axis,"exact_joint_class_completions":n,"feasible":n>0,
          "one_character_difference_from_anchor":True})
summary={}
for mode in ("leave_conflict_unlabelled","single_N_alias"):
    z=[x for x in tests if x["mode"]==mode]
    summary[mode]={"tests":len(z),"feasible":sum(x["feasible"] for x in z),
       "impossible":sum(not x["feasible"] for x in z),
       "by_axis":{ax:{"tests":sum(x["axis"]==ax for x in z),
                       "feasible":sum(x["axis"]==ax and x["feasible"] for x in z)}
                  for ax in ("CNAOIT_one_edit","NBSOE_one_edit")}}
out={"original_run":46150425709,"frozen_sha256":hashlib.sha256(frozen.read_bytes()).hexdigest(),
     "anchor_pair":[anchor_a,anchor_b],
     "selection_rule":"first and last lexicographic one-character neighbour of each anchor letter position, no language or score filtering",
     "selected_a":nei_a,"selected_b":nei_b,"tests":tests,"summary":summary,
     "seconds":round(time.monotonic()-t,3),
     "rss_max_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     "limitations":"No plaintext candidate is independently established. Exact CSP feasibility is conditional on previous training labels; one-edit sensitivity does not validate any key or decipher historical text. Scope is the two previously surviving models and selected local neighbourhoods only."}
print("ANBIE_NEIGHBOR_JSON="+json.dumps(out,ensure_ascii=False,sort_keys=True))
