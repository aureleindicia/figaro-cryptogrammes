"""Exact bounded word constraints with arc consistency and shared-token domains."""
from collections import defaultdict
def mapping(g,w,injective):
    d={};r={}
    for x,c in zip(g,w):
        if x in d and d[x]!=c or injective and c in r and r[c]!=x:return None
        d[x]=c;r[c]=x
    return d

def solve(groups,lexicon,injective=True,node_limit=1000,check_limit=10000,solution_limit=100):
    if min(node_limit,check_limit,solution_limit)<1:raise ValueError("invalid bounds")
    groups=tuple(dict.fromkeys(tuple(g) for g in groups))
    bank=defaultdict(list)
    for w in sorted(set(lexicon)):bank[len(w)].append(w)
    pools={};checks=nodes=pruned=0;stop=None;solutions=set()
    for g in groups:
        pool=[]
        for w in bank[len(g)]:
            if checks>=check_limit:return {"status":"truncated","reason":"check_limit","keys":[],"checks":checks,"nodes":0}
            checks+=1;d=mapping(g,w,injective)
            if d is not None:pool.append(d)
        pools[g]=pool
    def compatible(a,b):
        nonlocal checks,stop
        if checks>=check_limit:stop="check_limit";return False
        checks+=1
        if any(x in b and b[x]!=v for x,v in a.items()):return False
        return not injective or len(set((a|b).values()))==len(a|b)
    def walk(pools,key):
        nonlocal nodes,pruned,stop
        if stop:return
        if nodes>=node_limit:stop="node_limit";return
        nodes+=1
        pools={g:list(p) for g,p in pools.items()}
        # Pairwise consistency, including all-different conflicts across disjoint groups.
        changed=True
        while changed:
            changed=False
            for g in pools:
                old=pools[g];new=[]
                for a in old:
                    if compatible(a,key) and all(any(compatible(a,b) for b in pools[h]) for h in pools if h!=g):new.append(a)
                    if stop:return
                if len(new)!=len(old):changed=True;pruned+=len(old)-len(new);pools[g]=new
                if not new:return
        if not pools:
            k=tuple(sorted(key.items()))
            if k not in solutions and len(solutions)>=solution_limit:stop="solution_limit";return
            solutions.add(k);return
        g=min(pools,key=lambda g:(len(pools[g]),-len(g),g))
        rest={h:p for h,p in pools.items() if h!=g}
        for a in pools[g]:
            walk(rest,key|a)
            if stop:return
    walk(pools,{})
    return {"status":"truncated" if stop else ("exhaustive" if solutions else "impossible"),"reason":stop,
            "keys":[dict(k) for k in sorted(solutions)],"nodes":nodes,"checks":checks,"pruned":pruned}
