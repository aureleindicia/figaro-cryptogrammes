"""Physical-index prefilter for numeric repertoire hypotheses.

One shared positive integer radix, independent offsets per message, optional
one unmatched distinct code PER message. Exact rejection only within the
declared index and model. No text inference; no silent segmentation or pruning.
No live launcher. All local execution remains subject to PAUSE and scheduler.
"""
from chatgpt_mix25h_radix import checked_codes

def span_bounds(a,P,R,guard):
    S=a[-1]-a[0]
    if S<=R:return (1,None)
    if not P:return (1,0)
    lo=max(1,(S-R+P-1)//P);hi=None;j=0
    for i,x in enumerate(a):
        guard();j=max(i+1,j)
        while j<len(a) and a[j]-x<=R:j+=1
        if j<len(a):
            b=a[j]-x+R;hi=b if hi is None else min(hi,b)
    if hi is None:raise RuntimeError("missing finite upper bound")
    return lo,hi

def message_envelope(a,P,R,miss,guard):
    # Union of all deletion bounds, safely relaxed to its enclosing interval.
    intervals=[]
    for i in range(len(a)) if miss else (-1,):
        guard();s=a if i<0 else a[:i]+a[i+1:]
        lo,hi=span_bounds(s,P,R,guard)
        if hi is None or lo<=hi:intervals.append((lo,hi))
    if not intervals:return (1,0)
    return min(l for l,h in intervals), (None if any(h is None for l,h in intervals) else max(h for l,h in intervals))

def family_fit(groups,coordinates,*,miss=0,max_bases=10000,signs=(1,1),guard=lambda:None,_start_base=None):
    """Return one verified witness, impossible, truncated, or unbounded.

    Each group has its own offset C_i. Repeated numeric values are *not*
    required to refer to the same entry across messages. miss is 0 or 1
    unmatched DISTINCT code per group, not a count of physical occurrences.
    Finite input limits are explicit refusals, never impossibility proofs.
    """
    if type(miss) is not int or miss not in (0,1):raise ValueError("miss must be 0 or 1")
    if not isinstance(signs,(tuple,list)) or len(signs)!=2 or not all(type(v) is int and v in (-1,1) for v in signs):
        raise ValueError("invalid coefficient signs")
    sq,sr=signs
    if type(max_bases) is not int or not 0<=max_bases<=10**6:raise ValueError("invalid base budget")
    if not isinstance(groups,(list,tuple)) or not 1<=len(groups)<=100:raise ValueError("invalid group count")
    if not isinstance(coordinates,(tuple,list)) or not 1<=len(coordinates)<=10000 or not all(isinstance(t,(tuple,list)) and len(t)==2 and all(type(v) is int and 0<=v<=10**6 for v in t) for t in coordinates):
        raise ValueError("invalid index")
    aa=[]
    for g in groups:
        guard()
        if not isinstance(g,(tuple,list)) or not 1<=len(g)<=100000 or not all(type(x) is int and 0<=x<=10**9 for x in g):
            raise ValueError("invalid codes")
        a=sorted(set(g))
        if not 3+miss<=len(a)<=128:
            return dict(status="unsupported",reason="distinct_code_count",tested=0)
        aa.append(a)
    rows=sorted(set(map(tuple,coordinates)));q,r=zip(*rows)
    P=max(q)-min(q);R=max(r)-min(r)
    bounds=[message_envelope(a,P,R,miss,guard) for a in aa]
    lo=max(l for l,h in bounds);finite=[h for l,h in bounds if h is not None]
    hi=min(finite) if finite else None
    if hi is None:return dict(status="inconclusive_unbounded",lower=lo,tested=0,message_bounds=bounds)
    meta=dict(lower=lo,upper=hi,message_bounds=bounds,signs=[sq,sr])
    tested=anchors=0
    start=lo if _start_base is None else _start_base
    if type(start) is not int or not lo<=start<=max(lo,hi+1):
        raise ValueError("invalid radix cursor")
    # Prefer the tightest necessary range and longest message; no candidate
    # discarded by reordering, and output retains original message order.
    order=sorted(range(len(aa)),key=lambda i:(float("inf") if bounds[i][1] is None else bounds[i][1]-bounds[i][0],-len(aa[i]),i))
    for B in range(start,hi+1):
        guard()
        if tested>=max_bases:return dict(status="truncated",tested=tested,anchors=anchors,next_base=B,**meta)
        tested+=1;index={}
        for q,r in rows:
            guard();index.setdefault(B*sq*q+sr*r,(q,r))
        witnesses=[None]*len(aa)
        for j in order:
            a=aa[j];seen=set()
            # At least one of miss+1 disjoint anchor pairs must be intact.
            for i in range(0,2*miss+1,2):
                for v in index:
                    guard();C=a[i]-v
                    if a[i+1]-C not in index or C in seen:continue
                    seen.add(C);anchors+=1
                    fit=[];omitted=[]
                    for x in a:
                        guard();t=index.get(x-C)
                        if t is None:
                            omitted.append(x)
                            if len(omitted)>miss:break
                        else:fit.append([x,*t])
                    else:
                        witnesses[j]=dict(C=C,coordinates=fit,omitted=omitted)
                        break
                if witnesses[j] is not None:break
            if witnesses[j] is None:break
        else:
            return dict(status="compatible",B=B,messages=witnesses,tested=tested,anchors=anchors,**meta)
    # A caller starting in the middle has not established exclusion of the
    # prefix. Only the sealed resumable adapter may combine those results.
    return dict(status="impossible_full_index" if start==lo else "exhausted_suffix",tested=tested,anchors=anchors,**meta)

def screen_family(scope,rows,coordinates,*,miss=0,max_bases=10000,signs=(1,1),guard=lambda:None):
    """Same StrictScope/provenance boundary as MIX25h numeric solver."""
    ids,codes=checked_codes(scope,rows,guard)
    groups=[list(map(int,r["tokens"])) for r in rows]
    out=family_fit(groups,coordinates,miss=miss,max_bases=max_bases,signs=signs,guard=guard)
    return dict(out,images=ids,occurrences=len(codes),distinct=len(set(codes)),
                model="shared_radix_independent_offsets_physical_index",miss_per_message=miss,
                scope="retrospective_geometry_only")
