"""Exact restricted-domain search with singleton propagation and incremental
max-marginal bounds. No objective change, no heuristic pruning. Counts include
all bound lookups, including root. Table and node limits are separate.
"""
import math
from itertools import product

def exact(model,top=5,table_limit=3000,node_limit=500):
    if min(top,table_limit,node_limit)<1:raise ValueError("invalid limits")
    domains=[list(d) for d in model.domains];n=len(domains)
    if model.injective:
        # All-different singleton propagation. Other Hall constraints are
        # handled by search, not presumed satisfied.
        while True:
            singles=[d[0] for d in domains if len(d)==1]
            if len(singles)!=len(set(singles)):
                return {"status":"impossible","reason":"singleton_collision","keys":[],"nodes":0,"table_evals":0,"bound_lookups":0}
            used=set(singles);changed=False
            for i,d in enumerate(domains):
                if len(d)==1:continue
                v=[x for x in d if x not in used]
                if not v:return {"status":"impossible","reason":"empty_domain","keys":[],"nodes":0,"table_evals":0,"bound_lookups":0}
                if v!=d:domains[i]=v;changed=True
            if not changed:break
    fixed={i:d[0] for i,d in enumerate(domains) if len(d)==1}
    order=sorted((i for i in range(n) if i not in fixed),key=lambda i:(len(domains[i]),-len(model.incidence[i]),i))
    rank={i:j for j,i in enumerate(order)}
    key=[fixed.get(i) for i in range(n)];tables=[];evals=0
    for scope,fn in model.terms:
        axes=sorted((i for i in scope if i in rank),key=lambda i:rank[i])
        pos={i:j for j,i in enumerate(axes)};maxima={}
        for vals in product(*(domains[i] for i in axes)):
            if evals>=table_limit:
                return {"status":"truncated","reason":"table_limit","keys":[],"table_evals":evals,"nodes":0,"bound_lookups":0}
            v=fn(tuple(fixed[i] if i in fixed else vals[pos[i]] for i in scope));evals+=1
            if not math.isfinite(v):raise ValueError("nonfinite factor")
            for d in range(len(axes)+1):
                p=vals[:d];maxima[p]=max(maxima.get(p,-math.inf),v)
        tables.append((axes,maxima))
    bound=[t[()] for a,t in tables];lookups=len(bound)
    best=[];nodes=pruned=leaves=0;stop=False
    def walk(depth,used):
        nonlocal nodes,pruned,leaves,stop,lookups
        if nodes>=node_limit:stop=True;return
        nodes+=1
        # Full fsum avoids accumulation error from successive bound deltas.
        ub=math.fsum(bound)
        if len(best)>=top and ub<best[-1][0]-1e-10*max(1,abs(ub)):
            pruned+=1;return
        if depth==len(order):
            leaves+=1;best.append((ub,tuple(key)));best.sort(key=lambda t:(-t[0],t[1]));del best[top:];return
        i=order[depth];inc=model.incidence[i];old=[bound[j] for j in inc]
        for v in domains[i]:
            if model.injective and v in used:continue
            if nodes>=node_limit:stop=True;break
            key[i]=v
            for j in inc:
                axes,t=tables[j];p=tuple(key[k] for k in axes if rank[k]<=depth)
                bound[j]=t[p];lookups+=1
            walk(depth+1,used|{v} if model.injective else used)
            if stop:break
        key[i]=None
        for j,v in zip(inc,old):bound[j]=v
    walk(0,set(fixed.values()) if model.injective else set())
    return {"status":"truncated" if stop else ("exhaustive" if best else "impossible"),
            "reason":"node_limit" if stop else None,"keys":best,"nodes":nodes,"pruned":pruned,
            "leaves":leaves,"table_evals":evals,"bound_lookups":lookups,
            "fixed_variables":len(fixed),"free_variables":len(order)}
