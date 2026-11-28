"""Exact joint Anbie certificates for fixed previously-published auxiliary pairs.
No new crib, no OCR, no edits to historical keys. Python runs on GitHub Actions.
"""
from pathlib import Path
import json,hashlib,collections,resource,time
P=Path(__file__).resolve().parent
src=P/"ordinal_classes.py"
frozen=P/"ordinal-results-46150425709.json"
assert hashlib.sha256(frozen.read_bytes()).hexdigest()=="4dcf86157197e9d69ecb231bd43d0e255c30b40781a14b426f4efb0d9270f90c"
prior=json.loads(frozen.read_text())
# Extract the exact construction and DP routines, omitting the prior 6-minute
# enumeration of all per-word strings. The source remains in the same repository.
code=src.read_text()
assert code.count("    result=[]")==1
prefix=code.split("    result=[]")[0]
prefix+="    return count, classes, opts, ordered, allowed, fixed, req\n"
space={"__file__":str(src),"__name__":"anbie_joint_prefix"}
exec(compile(prefix,str(src),"exec"),space)
build=space["build"]
pairs=[("GRANCS","LIGNE"),("DRANCS","LBGNE"),("GRANCS","LBGNE"),("DRANCS","LIGNE")]
def make_extra(a,b):
    return tuple(sorted(set(
        [(c,m,p) for c,m,p in zip("CNAOIT",[2,3,0,0,0,2],a)]+
        [(c,m,p) for c,m,p in zip("NBSOE",[0,0,0,0,0],b)]
    )))
def witness(cs,opts,ordered,allowed,extra,mode):
    ex=collections.defaultdict(list)
    for c,m,p in extra:ex[c].append((m,p))
    choices={c:[m for m in opts[c] if allowed(c,m,ex[c])] for c in cs}
    order=sorted(cs,key=lambda c:len(choices[c]))
    def rec(i,used,ans):
        if i==len(order):return ans.copy()
        c=order[i]
        for mask in choices[c]:
            if mask&used:continue
            ans[c]=ordered(c,mask)
            z=rec(i+1,used|mask,ans)
            if z is not None:return z
        return None
    ans=rec(0,0,{})
    if ans is None:return None
    reverse=collections.defaultdict(set)
    for c,plains in ans.items():
        for p in plains:reverse[p].add(c)
    assert all(len(val)==1 or (mode=="single_N_alias" and p=="N" and val=={"O","V"}) for p,val in reverse.items())
    for c,m,p in extra:
        assert p in ans[c] and (m==0 or ans[c][m-1]==p)
    return {c:"".join(ans[c]) for c in sorted(ans)}
t=time.monotonic();out=[]
for mode in ("leave_conflict_unlabelled","single_N_alias"):
    matching=[m for m in prior["models"] if m.get("feasible") and m["mode"]==mode]
    assert len(matching)==1 and matching[0]["orientation"]==1 and not matching[0]["default_first"]
    count,cs,opts,ordered,allowed,fixed,req=build(1,False,mode)
    for a,b in pairs:
        assert a in matching[0]["reserved"][0]["strings"] and b in matching[0]["reserved"][1]["strings"],(a,b)
        extra=make_extra(a,b)
        number=count(extra)
        proof=witness(cs,opts,ordered,allowed,extra,mode) if number else None
        assert bool(number)==bool(proof)
        out.append({"mode":mode,"cnaoit_candidate":a,"nbsoe_candidate":b,
                    "exact_joint_class_completions":number,
                    "feasible":number>0,
                    "witness_classes":proof})
assert all(not x["feasible"] for x in out if x["cnaoit_candidate"]=="GRANCS" and x["nbsoe_candidate"]=="LIGNE")
result={"source_run":46150425709,
 "source_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),
 "output_source_sha256":hashlib.sha256(frozen.read_bytes()).hexdigest(),
 "certificates":out,
 "seconds":round(time.monotonic()-t,3),
 "rss_max_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 "limitations":"Exact only for four predeclared candidate pairs and the two surviving conditional class models. The plaintext pairs were not observed independently; a full class witness is not historical validation. No new clear."}
print("JOINT_ORDINAL_JSON="+json.dumps(result,sort_keys=True,ensure_ascii=False))
