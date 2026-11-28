"""Resumable numerical preflight for an explicitly declared physical index.

One shared positive radix, signed coordinate coefficients, independent message
offsets. No language score, no recovered key, no automatic rejection of other
mechanisms. The scheduler commits a sealed cursor only after its own guard.
No live launcher. Physical tests remain subject to PAUSE.
"""
from pathlib import Path
from math import gcd,isqrt
from copy import deepcopy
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
        if s.get("codec")!=1 or s.get("identity")!=self.identity:raise ValueError("foreign checkpoint")
        if type(s.get("tested")) is not int or not 0<=s["tested"]<=self.base_limit or type(s.get("anchors")) is not int or s["anchors"]<0:
            raise ValueError("bad counters")
        if s["status"]=="running":
            if self.probe["status"]!="truncated" or s["next_base"]!=self.probe["lower"]+s["tested"] or s["next_base"]>self.probe["upper"] or s["tested"]>=self.base_limit or s["result"] is not None:
                raise ValueError("bad radix cursor")
        elif s["status"] not in ("compatible","impossible_full_index","truncated","inconclusive_unbounded","unsupported") or s["next_base"] is not None or not isinstance(s["result"],dict):
            raise ValueError("bad terminal state")
        return s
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
        return scheduler.run_one(job,self.identity,self.initial(),lambda cp,g:self.batch(cp,g,units))
