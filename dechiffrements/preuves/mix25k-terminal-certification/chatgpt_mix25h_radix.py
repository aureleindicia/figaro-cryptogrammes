"""Exact geometry prefilter for numeric repertoire hypotheses.
Port of the verified MIX25 radix-free filter, not an alphabetic solver.
No live launcher, no plaintext fitting, no implicit rejection on truncation.
"""
from chatgpt_mix25b_engine import StrictScope

def radix_filter(codes, P, R, *, max_bases=10000, guard=lambda:None):
    """x=C+B*q+r, B>=1, 1<=q<=P, 1<=r<=R, shared B,C.
    Noncanonical packing: overlapping coordinate rows allowed. Do not use
    as a sufficient test for canonical decimal packing or a real book.
    A compatible result contains a single witness, not all keys.
    """
    def valid(n,lo,hi):return type(n) is int and lo<=n<=hi
    if not isinstance(codes,(list,tuple)) or not 1<=len(codes)<=100000:
        raise ValueError("invalid code count")
    if not all(valid(x,0,10**9) for x in codes) or not valid(P,1,10**6) or not valid(R,1,10**6) or not valid(max_bases,0,10**6):
        raise ValueError("invalid domain")
    guard()
    a=sorted(set(codes));minimum=a[0];S=a[-1]-minimum;ds=[x-minimum for x in a];m=R-1
    tested=0
    def fit(B,r0):
        C=minimum-B-r0;coords=[]
        for x in a:
            guard()
            d=x-minimum+r0-1;k=min(P-1,d//B)
            q,r=k+1,d-k*B+1
            if not (1<=q<=P and 1<=r<=R and C+B*q+r==x):
                raise RuntimeError("internal witness mismatch")
            coords.append([x,q,r])
        return dict(status="compatible",B=B,C=C,coordinates=coords,tested=tested)
    if S<=m:return fit(1,1)
    if P==1:return dict(status="impossible",reason="single_row_span",tested=tested)
    lower=max(1,(S-m+P-2)//(P-1))
    upper=None;j=0
    for i,x in enumerate(a):
        guard()
        j=max(j,i+1)
        while j<len(a) and a[j]-x<=m:j+=1
        if j<len(a):
            bound=a[j]-x+m
            upper=bound if upper is None else min(upper,bound)
    if upper is None:raise RuntimeError("missing upper bound")
    bounds=dict(lower=lower,upper=upper)
    if lower>upper:return dict(status="impossible",reason="contradictory_bounds",tested=tested,**bounds)
    if lower<=R:return dict(fit(lower,1),**bounds)
    for B in range(lower,upper+1):
        guard()
        if tested>=max_bases:return dict(status="truncated",tested=tested,next_base=B,**bounds)
        tested+=1
        allowed=[(1,R)]
        for d in ds:
            guard();windows=[]
            for k in range(d//B,min((d+R-1)//B,P-1)+1):
                lo=max(1,k*B-d+1);hi=min(R,k*B-d+R)
                if lo<=hi:windows.append((lo,hi))
            nxt=[];i=j=0
            while i<len(allowed) and j<len(windows):
                lo=max(allowed[i][0],windows[j][0]);hi=min(allowed[i][1],windows[j][1])
                if lo<=hi:nxt.append((lo,hi))
                if allowed[i][1]<windows[j][1]:i+=1
                else:j+=1
            allowed=nxt
            if not allowed:break
        if allowed:return dict(fit(B,allowed[0][0]),**bounds)
    return dict(status="impossible",reason="exhausted_interval",tested=tested,**bounds)

def checked_codes(scope,rows,guard):
    """StrictScope-gated numerical family input validation.
    Rows are explicitly segmented numeric cipher tokens, with image and cipher
    fields from the authenticated source. All rows share the declared B,C.
    Leading zeroes are equivalent numerically, not evidence of equivalent text.
    No plaintext or held-out labels enter this diagnostic.
    """
    if not isinstance(scope,StrictScope):raise ValueError("strict scope required")
    if not isinstance(rows,(list,tuple)) or not rows:raise ValueError("empty case")
    ids=[];codes=[]
    for row in rows:
        guard()
        if not isinstance(row,dict) or not isinstance(row.get("image"),str) or not row["image"] or not isinstance(row.get("cipher"),str) or not row["cipher"] or scope.blocked(row):
            raise ValueError("missing or excluded target")
        tokens=row.get("tokens")
        if not isinstance(tokens,(tuple,list)) or not tokens or not all(isinstance(t,str) and 1<=len(t)<=10 and t.isascii() and t.isdecimal() for t in tokens):
            raise ValueError("explicit numeric tokenization required")
        if len(codes)+len(tokens)>100000:raise ValueError("case too large")
        ids.append(row["image"]);codes.extend(map(int,tokens))
    if len(set(ids))!=len(ids):raise ValueError("duplicate image")
    return ids,codes

def screen_case(scope,rows,P,R,*,max_bases=10000,guard=lambda:None):
    ids,codes=checked_codes(scope,rows,guard)
    result=radix_filter(codes,P,R,max_bases=max_bases,guard=guard)
    return dict(result,images=ids,occurrences=len(codes),distinct=len(set(codes)),
                model="shared_offset_noncanonical_radix",scope="retrospective_geometry_only")

def physical_filter(codes,coordinates,*,max_bases=10000,guard=lambda:None):
    """Exact full-coverage test for x=C+B*q+r on a finite physical index.
    The nondegenerate case has a finite complete radix interval. A missing
    index entry is not evidence that the underlying book lacks that entry.
    No injectivity is imposed. Degenerate domains remain explicitly open.
    """
    if not isinstance(codes,(tuple,list)) or not 1<=len(codes)<=100000 or not all(type(x) is int and 0<=x<=10**9 for x in codes):
        raise ValueError("invalid codes")
    if not isinstance(coordinates,(tuple,list)) or not 1<=len(coordinates)<=10000 or not all(isinstance(t,(tuple,list)) and len(t)==2 and all(type(v) is int and 0<=v<=10**6 for v in t) for t in coordinates):
        raise ValueError("invalid physical index")
    if type(max_bases) is not int or not 0<=max_bases<=10**6:raise ValueError("invalid budget")
    guard();a=sorted(set(codes));rows=sorted(set(map(tuple,coordinates)))
    q,r=zip(*rows);P=max(q)-min(q);R=max(r)-min(r);S=a[-1]-a[0]
    if S<=R or not P:return dict(status="inconclusive_degenerate",tested=0)
    lower=max(1,(S-R+P-1)//P);upper=None;j=0
    for i,x in enumerate(a):
        guard();j=max(j,i+1)
        while j<len(a) and a[j]-x<=R:j+=1
        if j<len(a):
            u=a[j]-x+R;upper=u if upper is None else min(upper,u)
    if upper is None:raise RuntimeError("missing bound")
    tested=anchors=0;bounds=dict(lower=lower,upper=upper)
    for B in range(lower,upper+1):
        guard()
        if tested>=max_bases:return dict(status="truncated",tested=tested,anchors=anchors,next_base=B,**bounds)
        tested+=1;index={}
        for q,r in rows:
            guard();index.setdefault(B*q+r,(q,r))
        for v in sorted(index):
            guard();C=a[0]-v
            if a[1]-C not in index:continue
            anchors+=1;fit=[]
            for x in a:
                guard();t=index.get(x-C)
                if t is None:break
                fit.append([x,*t])
            else:
                return dict(status="compatible",B=B,C=C,coordinates=fit,tested=tested,anchors=anchors,**bounds)
    return dict(status="impossible_full_index",tested=tested,anchors=anchors,**bounds)

def screen_physical_case(scope,rows,coordinates,*,max_bases=10000,guard=lambda:None):
    ids,codes=checked_codes(scope,rows,guard)
    result=physical_filter(codes,coordinates,max_bases=max_bases,guard=guard)
    return dict(result,images=ids,occurrences=len(codes),distinct=len(set(codes)),
                model="shared_offset_physical_index",scope="retrospective_geometry_only")
