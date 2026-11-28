"""Immutable content-addressed checkpoint blocks.
Experimental: local temporary filesystem tested; Android shared storage not
validated. Old files are never deleted or overwritten. Orphans are harmless.
"""
import hashlib,json,os,tempfile,fcntl
from pathlib import Path
from collections import OrderedDict

def encode(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":")).encode()
def digest(raw):return hashlib.sha256(raw).hexdigest()

def seal(body):
    return {"body":body,"sha256":digest(encode(body))}

def unseal(envelope):
    body=envelope["body"]
    if digest(encode(body))!=envelope["sha256"]:raise ValueError("checkpoint integrity failure")
    return body

class Blocks:
    def __init__(self,root,max_bytes=1048576):
        self.root=Path(root);self.max_bytes=max_bytes
        if type(max_bytes) is not int or max_bytes<1:raise ValueError("invalid block cap")
    def path(self,h):
        if not isinstance(h,str) or len(h)!=64 or any(c not in "0123456789abcdef" for c in h):
            raise ValueError("invalid hash")
        return self.root/(h+".json")
    def get(self,h):
        p=self.path(h)
        with p.open("rb") as f:raw=f.read(self.max_bytes+1)
        if len(raw)>self.max_bytes or digest(raw)!=h:raise ValueError("invalid block integrity or size")
        return json.loads(raw)
    def put(self,obj):
        raw=encode(obj)
        if len(raw)>self.max_bytes:raise ValueError("block cap; no truncated commit")
        h=digest(raw);p=self.path(h)
        # This Python environment lacks os.link. Cooperating block writers
        # share a persistent lock inode; do not remove it. Noncooperating
        # writers are outside this guarantee. No blocking lock wait.
        with (self.root/".blocks.lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            if p.exists():
                if encode(self.get(h))!=raw:raise ValueError("existing block mismatch")
                return h
            fd,tmp=tempfile.mkstemp(prefix=".block-",dir=self.root)
            try:
                with os.fdopen(fd,"wb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
                os.replace(tmp,p)
                d=os.open(self.root,os.O_RDONLY)
                try:os.fsync(d)
                finally:os.close(d)
            finally:
                if os.path.exists(tmp):os.unlink(tmp)
        return h

class TableRefs:
    """Lazy completed tables; bounded read cache. Mutable tables are not
    exposed to the solver except by read-only convention."""
    def __init__(self,store,refs,guard,capacity=2):
        if type(capacity) is not int or capacity<1:raise ValueError("invalid cache capacity")
        self.store=store;self.refs=list(refs);self.guard=guard
        self.capacity=capacity;self.cache=OrderedDict()
    def __len__(self):return len(self.refs)
    def __getitem__(self,j):
        if type(j) is not int or not 0<=j<len(self.refs):raise IndexError(j)
        # A warm Python cache is not proof that the referenced immutable
        # block still exists and matches its address (storage can be damaged
        # after an earlier successful read).
        cached=self.cache.get(j)
        if cached is not None:
            self.guard();self.store.get(self.refs[j])
            self.cache.move_to_end(j);return cached
        if j not in self.cache:
            self.guard();self.cache[j]=self.store.get(self.refs[j])
            if len(self.cache)>self.capacity:self.cache.popitem(last=False)
        self.cache.move_to_end(j);return self.cache[j]
    def append(self,table):
        self.guard();self.refs.append(self.store.put(table))
    def __deepcopy__(self,memo):
        # All published tables immutable; cache may be shared for this batch.
        other=TableRefs(self.store,self.refs,self.guard,self.capacity)
        other.cache=self.cache.copy()
        return other

class CompactExact:
    """Adapter for MIX25c exact state version 1. Pointer state is committed
    by the existing Scheduler only after its final thermal check.
    Missing/corrupt blocks stop the job; never silently restart.
    """
    def __init__(self,solver,store):
        self.solver=solver;self.store=store
    def initial(self):
        return self.pack_legacy(self.solver.initial(),lambda:None)
    def pack_legacy(self,cp,guard):
        if cp.get("version")!=1 or not isinstance(cp.get("tables"),list):
            raise ValueError("unsupported legacy checkpoint")
        if cp["factor"]!=len(cp["tables"]):raise ValueError("legacy table count mismatch")
        s=dict(cp);refs=[]
        for t in s.pop("tables"):
            guard();refs.append(self.store.put(t))
        return seal({"codec":1,"state":s,"table_refs":refs})
    def batch(self,cp,guard,units=16):
        guard()
        cp=unseal(cp)
        if cp.get("codec")!=1:raise ValueError("unsupported codec")
        state=dict(cp["state"])
        if state.get("version")!=1 or state["factor"]!=len(cp["table_refs"]):
            raise ValueError("inconsistent table references")
        state["tables"]=TableRefs(self.store,cp["table_refs"],guard)
        next_state,done=self.solver.batch(state,guard,units)
        refs=next_state.pop("tables").refs
        return seal({"codec":1,"state":next_state,"table_refs":refs}),done
    def result(self,cp):
        d=unseal(cp)
        state=dict(d["state"])
        if state.get("factor")!=len(d.get("table_refs",[])):
            raise ValueError("inconsistent table references")
        if state.get("phase")=="done":self.terminal_certificate(cp)
        state["tables"]=TableRefs(self.store,d["table_refs"],lambda:None)
        return self.solver.result(state)
    def terminal_certificate(self,cp,guard=lambda:None):
        d=unseal(cp)
        if d.get("codec")!=1 or d["state"].get("factor")!=len(d.get("table_refs",[])):
            raise ValueError("foreign compact exact checkpoint")
        state=dict(d["state"])
        state["tables"]=[self.store.get(h) for h in d["table_refs"]]
        return self.solver.terminal_certificate(state,guard)
    def scheduled_batch(self,scheduler,job,manifest_sha,units=16):
        return scheduler.run_one(job,manifest_sha,self.initial(),lambda s,g:self.batch(s,g,units),
                                 validate_checkpoint=self.terminal_certificate)
