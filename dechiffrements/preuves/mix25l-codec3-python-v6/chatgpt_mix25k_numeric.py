"""Resumable numerical preflight for an explicitly declared physical index.

One shared positive radix, signed coordinate coefficients, independent message
offsets. No language score, no recovered key, no automatic rejection of other
mechanisms. The scheduler commits a sealed cursor only after its own guard.
No live launcher. Physical tests remain subject to PAUSE.
"""
from pathlib import Path
from math import gcd,isqrt
from copy import deepcopy
from heapq import merge
from chatgpt_mix25d_store import seal,unseal,digest,encode
from chatgpt_mix25h_radix import checked_codes
from chatgpt_mix25j_physical import family_fit

def candidate_scales(groups,miss=0,guard=lambda:None):
    """Necessary divisibility condition for x=C_i+A*v, integer v, A>0.
    Exact for the congruence-only relaxation, NOT sufficient for a real index.
    A tolerated error counts a distinct code, not an occurrence.
    """
    if type(miss) is not int or miss not in (0,1):raise ValueError("invalid omission budget")
    if not isinstance(groups,(list,tuple)) or not 1<=len(groups)<=100:raise ValueError("invalid groups")
    common=None
    for g in groups:
        guard()
        if not isinstance(g,(tuple,list)) or not 1<=len(g)<=100000 or not all(type(x) is int and 0<=x<=10**9 for x in g):
            raise ValueError("invalid codes")
        a=sorted(set(g))
        if not 3+miss<=len(a)<=128:
            return dict(status="unsupported",reason="distinct_code_count")
        ds=set()
        for i in range(len(a)) if miss else (-1,):
            guard();s=a if i<0 else a[:i]+a[i+1:];h=0
            for x in s[1:]:
                guard();h=gcd(h,x-s[0])
            if not h:raise RuntimeError("degenerate span")
            for k in range(1,isqrt(h)+1):
                guard()
                if h%k==0:ds.add(k);ds.add(h//k)
        common=ds if common is None else common&ds
        # Validate all groups even if an earlier one already forces A=1.
    return dict(status="compatible_congruence",scales=sorted(common))

def _offset_stream(code,projections):
    for projection in reversed(projections):yield code-projection

def _oracle_span_bounds(codes,P,R,guard):
    a=sorted(set(codes));S=a[-1]-a[0]
    if S<=R:return (1,None)
    if not P:return (1,0)
    lower=max(1,(S-R+P-1)//P);upper=None
    for i,x in enumerate(a):
        for y in a[i+1:]:
            guard();d=y-x
            if d>R:
                z=d+R;upper=z if upper is None else min(upper,z)
    return lower,upper

def _oracle_family_bounds(groups,P,R,miss,guard):
    bounds=[]
    for group in groups:
        a=sorted(set(group));intervals=[]
        deletions=range(len(a)) if miss else (-1,)
        for i in deletions:
            guard();s=a if i<0 else a[:i]+a[i+1:]
            lo,hi=_oracle_span_bounds(s,P,R,guard)
            if hi is None or lo<=hi:intervals.append((lo,hi))
        if not intervals:return (1,0)
        bounds.append((min(x for x,y in intervals),
                       None if any(y is None for x,y in intervals) else max(y for x,y in intervals)))
    lower=max(x for x,y in bounds);finite=[y for x,y in bounds if y is not None]
    return lower,(min(finite) if finite else None)

class ResumablePhysical:
    """Trusted scheduler checkpoints, integrity-sealed and input-bound.

    Each committed unit exhausts one or more complete radix values. Interrupted
    work inside a single radix is replayed. A cap cannot become an impossibility
    result. No authentication of adversarially re-sealed checkpoints.
    """
    def __init__(self,scope,rows,coordinates,*,miss=0,signs=(1,1),base_limit=10000,guard=lambda:None):
        if type(base_limit) is not int or not 1<=base_limit<=10**6:raise ValueError("invalid total radix budget")
        ids,codes=checked_codes(scope,rows,guard)
        # Bind the actual supplied segmentation to the complete numeric payload.
        # Letters/punctuation may be separators, not an excuse to drop digits.
        for r in rows:
            guard()
            if "".join(c for c in r["cipher"] if "0"<=c<="9")!="".join(r["tokens"]):
                raise ValueError("numeric tokens do not reproduce payload")
        self.groups=[list(map(int,r["tokens"])) for r in rows]
        self.coordinates=deepcopy(coordinates);self.miss=miss;self.signs=list(signs)
        self.base_limit=base_limit;self.ids=list(ids)
        self._terminal_certified=set()
        self.probe=family_fit(self.groups,self.coordinates,miss=miss,signs=signs,max_bases=0,guard=guard)
        here=Path(__file__).resolve().parent
        files=("chatgpt_mix25k_numeric.py","chatgpt_mix25j_physical.py","chatgpt_mix25h_radix.py",
               "chatgpt_mix25d_store.py","chatgpt_mix25b_engine.py","chatgpt_mix25_scope.py","chatgpt_mix24_scope.py")
        scope_hash=digest(encode([sorted(scope.ids),sorted(scope.stems),sorted(scope.aliases),sorted(scope.ciphers),sorted(scope.texts)]))
        self.identity=digest(encode(dict(codec=1,scope=scope_hash,rows=rows,coordinates=self.coordinates,
                   miss=miss,signs=self.signs,base_limit=base_limit,code={f:digest((here/f).read_bytes()) for f in files})))
    def initial(self):
        p=deepcopy(self.probe)
        if p["status"]!="truncated":
            return seal(dict(codec=1,identity=self.identity,status=p["status"],next_base=None,tested=0,anchors=0,result=p))
        return seal(dict(codec=1,identity=self.identity,status="running",next_base=p["next_base"],tested=0,anchors=0,result=None))
    def validate(self,cp):
        s=unseal(cp)
        if digest(encode(cp)) in self._terminal_certified:return s
        if s.get("codec")!=1 or s.get("identity")!=self.identity:raise ValueError("foreign checkpoint")
        if type(s.get("tested")) is not int or not 0<=s["tested"]<=self.base_limit or type(s.get("anchors")) is not int or s["anchors"]<0:
            raise ValueError("bad counters")
        if s["status"]=="running":
            if self.probe["status"]!="truncated" or s["next_base"]!=self.probe["lower"]+s["tested"] or s["next_base"]>self.probe["upper"] or s["tested"]>=self.base_limit or s["result"] is not None:
                raise ValueError("bad radix cursor")
        elif s["status"] not in ("compatible","impossible_full_index","truncated","inconclusive_unbounded","unsupported") or s["next_base"] is not None or not isinstance(s["result"],dict):
            raise ValueError("bad terminal state")
        if s["status"]!="running":self.terminal_certificate(cp)
        return s

    def oracle_base(self,B,guard=lambda:None):
        """Independent offset enumeration for one positive radix.

        It enumerates C=x-(B*sq*q+sr*r) for every distinct code and every
        indexed coordinate, merged as sorted streams. It does not use the
        production first-(miss+1)-anchor pair filter.
        """
        sq,sr=self.signs;index={}
        for q,r in sorted(set(map(tuple,self.coordinates))):
            guard();index.setdefault(B*sq*q+sr*r,(q,r))
        if not index:return None
        projections=sorted(index);messages=[]
        for raw in self.groups:
            group=sorted(set(raw));streams=[_offset_stream(x,projections) for x in group]
            previous=None;found=None
            for C in merge(*streams):
                if C==previous:continue
                previous=C;coordinates=[];omitted=[]
                for x in group:
                    guard();point=index.get(x-C)
                    if point is None:
                        omitted.append(x)
                        if len(omitted)>self.miss:break
                    else:coordinates.append([x,*point])
                else:
                    found=dict(C=C,coordinates=coordinates,omitted=omitted);break
            if found is None:return None
            messages.append(found)
        return dict(status="compatible",B=B,messages=messages)

    def terminal_certificate(self,cp,guard=lambda:None):
        """Anchor-free mathematical certificate for every terminal radix claim."""
        key=digest(encode(cp))
        if key in self._terminal_certified:return True
        s=unseal(cp)
        if s.get("codec")!=1 or s.get("identity")!=self.identity:
            raise ValueError("foreign checkpoint")
        status=s.get("status");tested=s.get("tested");result=s.get("result")
        if type(tested) is not int or not 0<=tested<=self.base_limit or type(s.get("anchors")) is not int or s["anchors"]<0:
            raise ValueError("terminal counters")
        if status=="running":
            if self.probe["status"]!="truncated" or s.get("next_base")!=self.probe["lower"]+tested or tested>=self.base_limit or result is not None:
                raise ValueError("running radix cursor")
            return False
        if status in ("unsupported","inconclusive_unbounded"):
            if tested or result!=self.probe or s.get("next_base") is not None:
                raise ValueError("inconclusive terminal state mismatch")
            self._terminal_certified.add(key)
            return True
        if status not in ("compatible","impossible_full_index","truncated") or not isinstance(result,dict) or s.get("next_base") is not None:
            raise ValueError("unknown terminal certificate state")
        if result.get("status")!=status:raise ValueError("terminal result status mismatch")
        rows=sorted(set(map(tuple,self.coordinates)));q,r=zip(*rows)
        lower,upper=_oracle_family_bounds(self.groups,max(q)-min(q),max(r)-min(r),self.miss,guard)
        if lower!=self.probe.get("lower") or upper!=self.probe.get("upper") or upper is None:
            raise ValueError("independent physical envelope mismatch")
        if status=="compatible":
            B=result.get("B")
            if type(B) is not int or not lower<=B<=upper or tested!=B-lower+1 or result.get("tested")!=tested:
                raise ValueError("compatible radix coverage")
            witness=None
            for base in range(lower,B+1):
                guard();candidate=self.oracle_base(base,guard)
                if base<B and candidate is not None:raise ValueError("compatible result skipped an earlier radix")
                if base==B:witness=candidate
            if witness is None:raise ValueError("false compatible radix witness")
            if len(result.get("messages",[]))!=len(self.groups):raise ValueError("radix witness shape")
            for raw,m in zip(self.groups,result["messages"]):
                group=sorted(set(raw));coords=m.get("coordinates",[]);omitted=m.get("omitted",[])
                if sorted([x for x,q,r in coords]+omitted)!=group or len(omitted)>self.miss:
                    raise ValueError("radix witness code coverage")
                if any((q,r) not in rows or x!=m["C"]+B*self.signs[0]*q+self.signs[1]*r for x,q,r in coords):
                    raise ValueError("radix witness arithmetic")
        elif status=="impossible_full_index":
            expected=max(0,upper-lower+1)
            if tested!=expected or result.get("tested")!=tested:
                raise ValueError("impossibility radix coverage")
            for base in range(lower,upper+1):
                guard()
                if self.oracle_base(base,guard) is not None:raise ValueError("false full-index impossibility")
        else:
            next_base=lower+tested
            if tested!=self.base_limit or next_base>upper or result.get("next_base")!=next_base or result.get("tested")!=tested:
                raise ValueError("truncated radix coverage")
            for base in range(lower,next_base):
                guard()
                if self.oracle_base(base,guard) is not None:raise ValueError("truncated prefix skipped a witness")
        self._terminal_certified.add(key)
        return True
    def batch(self,cp,guard,units=1):
        if type(units) is not int or units<1:raise ValueError("invalid units")
        guard();s=dict(self.validate(cp))
        if s["status"]!="running":return cp,True
        n=min(units,self.base_limit-s["tested"])
        r=family_fit(self.groups,self.coordinates,miss=self.miss,signs=self.signs,max_bases=n,
                     _start_base=s["next_base"],guard=guard)
        guard()
        s["tested"]+=r["tested"];s["anchors"]+=r.get("anchors",0)
        if r["status"]=="truncated" and s["tested"]<self.base_limit:
            s["next_base"]=r["next_base"]
        else:
            status="impossible_full_index" if r["status"]=="exhausted_suffix" else r["status"]
            s.update(status=status,next_base=None,result=dict(r,status=status,tested=s["tested"],anchors=s["anchors"]))
        return seal(s),s["status"]!="running"
    def result(self,cp):
        return deepcopy(self.validate(cp))
    def scheduled_batch(self,scheduler,job,units=1):
        return scheduler.run_one(job,self.identity,self.initial(),lambda cp,g:self.batch(cp,g,units),
                                 validate_checkpoint=self.terminal_certificate)
