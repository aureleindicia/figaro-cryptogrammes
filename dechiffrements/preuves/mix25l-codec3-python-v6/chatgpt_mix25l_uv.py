"""MIX25l: finite signed two-coefficient physical-index search.
Independent offsets per message; optional one omitted distinct code.
A result excludes only the declared finite coefficient box and index.
"""
from pathlib import Path
from math import gcd
from copy import deepcopy
from bisect import bisect_left, bisect_right
from heapq import merge
from collections import OrderedDict
from chatgpt_mix25k_numeric import candidate_scales
from chatgpt_mix25h_radix import checked_codes
from chatgpt_mix25d_store import seal, unseal, digest, encode

def _offset_stream(code,projections):
    for projection in reversed(projections):
        yield code-projection

class ResumableUV:
    def __init__(self,scope,rows,coordinates,*,bound,miss=0,pair_limit=1000000,guard=lambda:None):
        if type(bound) is not int or not 2<=bound<=10000:raise ValueError("coefficient bound")
        if type(pair_limit) is not int or pair_limit<1:raise ValueError("pair budget")
        ids,_=checked_codes(scope,rows,guard)
        for row in rows:
            if "".join(c for c in row["cipher"] if "0"<=c<="9")!="".join(row["tokens"]):
                raise ValueError("numeric payload mismatch")
        self.groups=[sorted(set(map(int,row["tokens"]))) for row in rows]
        self.scale=candidate_scales(self.groups,miss,guard)
        if self.scale["status"]!="compatible_congruence":raise ValueError("unsupported code counts")
        if not isinstance(coordinates,(list,tuple)) or not coordinates or len(coordinates)>10000 or any(not isinstance(p,(list,tuple)) or len(p)!=2 or any(type(x) is not int or abs(x)>10**6 for x in p) for p in coordinates):
            raise ValueError("invalid index")
        self.rows=sorted(set(map(tuple,coordinates)))
        self.axis=tuple(range(-bound,-1))+tuple(range(2,bound+1))
        self.total=len(self.axis)**2;self.limit=pair_limit;self.miss=miss
        self._terminal_certified=set()
        self.scales=set(self.scale["scales"])
        q,r=zip(*self.rows);self.P=max(q)-min(q);self.R=max(r)-min(r)
        self.minspan=max(min(s[-1]-s[0] for s in (g[:i]+g[i+1:] for i in range(len(g)))) if miss else g[-1]-g[0] for g in self.groups)
        here=Path(__file__).resolve().parent
        files=("chatgpt_mix25l_uv.py","chatgpt_mix25k_numeric.py","chatgpt_mix25h_radix.py","chatgpt_mix25d_store.py","chatgpt_mix25b_engine.py","chatgpt_mix25_scope.py","chatgpt_mix24_scope.py","chatgpt_mix25j_physical.py")
        self.identity=digest(encode(dict(codec=1,rows=rows,index=self.rows,bound=bound,miss=miss,budget=pair_limit,scope=[sorted(getattr(scope,k)) for k in ("ids","stems","aliases","ciphers","texts")],sources={f:digest((here/f).read_bytes()) for f in files})))
    def initial(self):
        return seal(dict(codec=1,identity=self.identity,cursor=0,divisibility=0,span=0,geometry=0,checked=0,status="running",witness=None))
    def validate(self,cp,guard=lambda:None):
        s=unseal(cp)
        if digest(encode(cp)) in self._terminal_certified:return s
        if s.get("codec")!=1 or s.get("identity")!=self.identity:raise ValueError("foreign checkpoint")
        fields=("cursor","divisibility","span","geometry","checked")
        if any(type(s.get(k)) is not int or s[k]<0 for k in fields):raise ValueError("invalid counters")
        n=s["cursor"]
        if n>min(self.total,self.limit) or n!=sum(s[k] for k in fields[1:]):raise ValueError("cursor mismatch")
        status=s["status"]
        if status=="running" and (n>=min(self.total,self.limit) or s["witness"] is not None):raise ValueError("running state")
        if status=="truncated" and (n!=self.limit or n>=self.total or s["witness"] is not None):raise ValueError("budget state")
        if status=="impossible_in_box" and (n!=self.total or s["witness"] is not None):raise ValueError("exhaustion state")
        if status=="compatible":
            w=s["witness"]
            if not isinstance(w,dict) or not n or s["checked"]!=1:raise ValueError("witness state")
            u,v=self.pair(n-1)
            if (w["U"],w["V"])!=(u,v) or len(w["messages"])!=len(self.groups):raise ValueError("witness mismatch")
            for g,m in zip(self.groups,w["messages"]):
                if sorted([x for x,q,r in m["coordinates"]]+m["omitted"])!=g or len(m["omitted"])>self.miss or any((q,r) not in self.rows or x!=m["C"]+u*q+v*r for x,q,r in m["coordinates"]):raise ValueError("bad witness")
        elif status not in ("running","truncated","impossible_in_box"):raise ValueError("unknown state")
        if status!="compatible" and s["checked"]!=0:raise ValueError("unexpected accepted count")
        if status!="running" and digest(encode(cp)) not in self._terminal_certified:
            self.terminal_certificate(cp,guard)
        return s
    def pair(self,n):
        i,j=divmod(n,len(self.axis));return self.axis[i],self.axis[j]
    def physical_alternatives(self,u,v,guard):
        """Exact factorization for independent occurrences and distinct-code
        mismatch budget. Empty fibers are mandatory mismatches; optional
        omissions of matching codes are allowed up to the remaining budget.
        No cross-message equality of physical locations is assumed.
        """
        index={}
        for q,r in self.rows:
            guard();index.setdefault(u*q+v*r,[]).append([q,r])
        messages=[]
        for g in self.groups:
            seen=set();alternatives=[]
            for i in range(self.miss+1):
                for a in index:
                    guard()
                    c=g[i]-a
                    if c in seen:continue
                    seen.add(c)
                    fibers=[];missing=0
                    for x in g:
                        guard();coords=index.get(x-c,[])
                        fibers.append([x,coords])
                        missing+=not coords
                        if missing>self.miss:break
                    else:
                        alternatives.append(dict(C=c,fibers=fibers,
                                                 optional_omissions=self.miss-missing))
            if not alternatives:return None
            messages.append(sorted(alternatives,key=lambda a:a["C"]))
        return dict(U=u,V=v,messages=messages)

    def fit(self,u,v,guard):
        index={}
        for q,r in self.rows:
            guard();index.setdefault(u*q+v*r,(q,r))
        result=[]
        for g in self.groups:
            found=None;seen=set()
            # At least one of miss+1 distinct anchors must be retained.
            for i in range(self.miss+1):
                for a in index:
                    guard()
                    c=g[i]-a
                    if c in seen:continue
                    seen.add(c);fit=[];omitted=[]
                    for x in g:
                        guard()
                        if x-c in index:fit.append([x,*index[x-c]])
                        else:
                            omitted.append(x)
                            if len(omitted)>self.miss:break
                    else:
                        found=dict(C=c,coordinates=fit,omitted=omitted);break
                if found is not None:break
            if found is None:return None
            result.append(found)
        return dict(U=u,V=v,messages=result)

    def oracle_fit(self,u,v,guard):
        """Independent existence oracle: enumerate every feasible offset C.

        Unlike fit(), this does not use the first miss+1 anchors.  Every valid
        C equals x-projection for at least one retained distinct code x, so
        merging all code/projection offset streams is complete without a
        numeric interval scan.
        Omissions are counted once per distinct numeric code, never per
        repeated printed occurrence.
        """
        projections={u*q+v*r:(q,r) for q,r in self.rows}
        if not projections:return None
        values=sorted(projections);result=[]
        for g in self.groups:
            found=None
            streams=[_offset_stream(x,values) for x in g]
            previous=None
            for c in merge(*streams):
                if c==previous:continue
                previous=c
                guard();coordinates=[];omitted=[]
                for x in g:
                    point=projections.get(x-c)
                    if point is None:
                        omitted.append(x)
                        if len(omitted)>self.miss:break
                    else:coordinates.append([x,*point])
                else:
                    found=dict(C=c,coordinates=coordinates,omitted=omitted)
                    break
            if found is None:return None
            result.append(found)
        return dict(U=u,V=v,messages=result)

    def terminal_certificate(self,cp,guard=lambda:None):
        """Verify a terminal claim by an anchor-free finite-domain oracle."""
        key=digest(encode(cp))
        if key in self._terminal_certified:return True
        s=unseal(cp)
        if s.get("codec")!=1 or s.get("identity")!=self.identity:
            raise ValueError("foreign checkpoint")
        status=s.get("status");n=s.get("cursor")
        if status=="running":return False
        if status not in ("compatible","truncated","impossible_in_box"):
            raise ValueError("uncertified terminal status")
        if type(n) is not int or not 0<=n<=min(self.total,self.limit):
            raise ValueError("terminal cursor")
        counts=dict(divisibility=0,span=0,geometry=0,checked=0)
        witness=s.get("witness")
        for i in range(n):
            guard();u,v=self.pair(i)
            if gcd(abs(u),abs(v)) not in self.scales:
                if self.oracle_fit(u,v,guard) is not None:
                    raise ValueError("divisibility filter rejected a physical witness")
                counts["divisibility"]+=1;continue
            if abs(u)*self.P+abs(v)*self.R<self.minspan:
                if self.oracle_fit(u,v,guard) is not None:
                    raise ValueError("span filter rejected a physical witness")
                counts["span"]+=1;continue
            w=self.oracle_fit(u,v,guard)
            if w is None:
                counts["geometry"]+=1;continue
            if status=="compatible" and i==n-1:
                counts["checked"]+=1
            else:
                raise ValueError("false terminal exclusion: oracle found a witness")
        if any(s.get(k)!=v for k,v in counts.items()):
            raise ValueError("terminal counters disagree with independent oracle")
        if status=="compatible":
            if n==0 or witness is None or (witness.get("U"),witness.get("V"))!=self.pair(n-1):
                raise ValueError("missing terminal witness")
            # Validate the selected witness itself; oracle_fit establishes
            # existence independently but need not choose the same C.
            if len(witness.get("messages",[]))!=len(self.groups):
                raise ValueError("terminal witness shape")
            for g,m in zip(self.groups,witness["messages"]):
                if sorted([x for x,q,r in m["coordinates"]]+m["omitted"])!=g:
                    raise ValueError("terminal witness coverage")
                if len(m["omitted"])>self.miss or any(
                    (q,r) not in self.rows or x!=m["C"]+witness["U"]*q+witness["V"]*r
                    for x,q,r in m["coordinates"]):
                    raise ValueError("terminal witness arithmetic")
        elif status=="impossible_in_box":
            if n!=self.total or witness is not None:
                raise ValueError("impossibility outside complete box")
        elif status=="truncated":
            if n!=self.limit or n>=self.total or witness is not None:
                raise ValueError("truncation boundary")
        self._terminal_certified.add(key)
        return True
    def batch(self,cp,guard,units=1):
        if type(units) is not int or units<1:raise ValueError("units")
        guard();s=deepcopy(self.validate(cp,guard))
        if s["status"]=="certifying":
            accepted={i:w for i,w in s["accepted"]}
            for _ in range(units):
                if s["cert_cursor"]>=s["cursor"]:break
                guard();row=self._certify_pair(s["cert_cursor"],accepted,guard)
                s["cert_active"].append(row);s["cert_cursor"]+=1
                if len(s["cert_active"])>=self.cert_page_entries:
                    self._flush_certification_page(s)
            if s["cert_cursor"]==s["cursor"]:
                self._flush_certification_page(s)
                s["status"]=s["final_status"];s["final_status"]=None
                guard();out=seal(s);self._terminal_certified.add(digest(encode(out)))
                return out,True
            guard();return seal(s),False
        if s["status"]!="running":return cp,True
        for _ in range(units):
            guard();u,v=self.pair(s["cursor"])
            if gcd(abs(u),abs(v)) not in self.scales:k="divisibility"
            elif abs(u)*self.P+abs(v)*self.R<self.minspan:k="span"
            else:
                w=self.fit(u,v,guard)
                if w is None:k="geometry"
                else:k="checked";s.update(status="compatible",witness=w)
            s[k]+=1;s["cursor"]+=1
            if s["status"]=="compatible":break
            if s["cursor"]==self.total:s["status"]="impossible_in_box";break
            if s["cursor"]==self.limit:s["status"]="truncated";break
        guard();return seal(s),s["status"] not in ("running","certifying")
    def result(self,cp):return deepcopy(self.validate(cp))
    def scheduled_batch(self,scheduler,job,units=1):
        return scheduler.run_one(job,self.identity,self.initial(),lambda cp,g:self.batch(cp,g,units),validate_checkpoint=self.terminal_certificate)

class EnumeratedUV(ResumableUV):
    """All compatible coefficient pairs, one witness per pair, not all keys.
    Separate identity/codec; first-witness legacy checkpoints stay untouched.
    """
    def __init__(self,*args,physical=False,shared=False,factor_store=None,**kwargs):
        super().__init__(*args,**kwargs)
        if type(physical) is not bool:raise ValueError("physical mode")
        if type(shared) is not bool or shared and not physical:raise ValueError("shared mode")
        if factor_store is not None and not all(callable(getattr(factor_store,k,None)) for k in ("put","get")):
            raise ValueError("factor store must provide immutable put/get")
        self.physical=physical
        self.shared=shared
        self.factor_store=factor_store
        self._terminal_verifying=set()
        self._verified_factor_prefix=None
        self._verified_factor_index=None
        self._verified_projection_pages={}
        self._verified_bucket_nodes=OrderedDict()
        self._verified_cert_prefix=None
        self._verified_shared_radix=None
        self._verified_shared_history=None
        self.factor_page_entries=64 if factor_store is None else max(1,min(64,(getattr(factor_store,"max_bytes",6144)-256)//96))
        self.cert_page_entries=64 if factor_store is None else max(1,min(64,(getattr(factor_store,"max_bytes",6144)-256)//128))
        store_config=None if factor_store is None else {"type":type(factor_store).__name__,"max_bytes":getattr(factor_store,"max_bytes",None),"page_entries":self.factor_page_entries,"cert_page_entries":self.cert_page_entries}
        self.identity=digest(encode([self.identity,"all_pairs_v6",physical,shared,store_config]))
    def physical_alternatives(self,u,v,guard):
        w=super().physical_alternatives(u,v,guard)
        if w is None or not self.shared:return w
        # A retained code denotes the same physical coordinate everywhere.
        # Keep the local factors and an explicit equality join, not a product.
        w["association"]="shared_retained_code"
        # A compatibility query must establish that the join is nonempty.
        if not self.oracle_shared_exists(w,guard):return None
        return w

    def oracle_physical(self,u,v,guard):
        """Anchor-free exact factor oracle over every integer offset C."""
        index={}
        for q,r in self.rows:
            guard();index.setdefault(u*q+v*r,[]).append([q,r])
        if not index:return None
        values=sorted(index);messages=[]
        for g in self.groups:
            alternatives=[];streams=[_offset_stream(x,values) for x in g]
            previous=None
            for c in merge(*streams):
                if c==previous:continue
                previous=c
                guard();fibers=[];missing=0
                for x in g:
                    pts=index.get(x-c,[])
                    fibers.append([x,pts]);missing+=not pts
                    if missing>self.miss:break
                else:
                    alternatives.append(dict(C=c,fibers=fibers,
                                             optional_omissions=self.miss-missing))
            if not alternatives:return None
            messages.append(alternatives)
        return dict(U=u,V=v,messages=messages)

    def oracle_shared_exists(self,w,guard):
        """Independent DFS join; repeated retained codes share one coordinate.

        Omission budgets are per message and per distinct code.  A code
        omitted in one message imposes no equality constraint there; if it is
        retained in two messages, the physical-coordinate sets must intersect.
        """
        options=[]
        for messages in w["messages"]:
            local=[]
            for m in messages:
                guard();fibers=m["fibers"]
                missing=[x for x,pts in fibers if not pts]
                optional=[None]+([x for x,pts in fibers if pts]
                                 if m["optional_omissions"] else [])
                for extra in optional:
                    local.append((m,set(missing+([] if extra is None else [extra]))))
            if not local:return False
            options.append(local)
        def join(depth,domains):
            guard()
            if depth==len(options):return True
            for m,omitted in options[depth]:
                nxt=dict(domains);ok=True
                for x,pts in m["fibers"]:
                    if x in omitted:continue
                    values=set(map(tuple,pts))
                    if x in nxt:values.intersection_update(nxt[x])
                    if not values:ok=False;break
                    nxt[x]=values
                if ok and join(depth+1,nxt):return True
            return False
        return join(0,{})

    def _factor_identity(self,u,v):
        return digest(encode([self.identity,"factor_page_v1",u,v]))

    def _factor_index_keys(self,p):
        return p["index_count"] if self.factor_store is not None else len(p["index"])

    def _projection_rows(self,p,i,guard):
        desc=p["index_pages"][i]
        guard();rows=self.factor_store.get(desc[2])
        if (not isinstance(rows,list) or len(rows)!=desc[3] or not rows or
                any(not isinstance(r,list) or len(r)!=3 or
                    not isinstance(r[0],str) or not r[0].lstrip("-").isdigit() or
                    str(int(r[0]))!=r[0] or not isinstance(r[1],str) or
                    len(r[1])!=64 or type(r[2]) is not int or r[2]<1 for r in rows) or
                rows[0][0]!=desc[0] or rows[-1][0]!=desc[1] or
                any(int(a[0])>=int(b[0]) for a,b in zip(rows,rows[1:])) or
                sum(r[2] for r in rows)!=desc[4]):
            raise ValueError("projection page descriptor")
        return rows

    def _factor_ref_for_key(self,p,key,guard):
        value=int(key);pages=p["index_pages"]
        if not pages:return None
        starts=[int(d[0]) for d in pages];i=bisect_right(starts,value)-1
        if i<0:return None
        desc=pages[i]
        if value>int(desc[1]):return None
        rows=self._projection_rows(p,i,guard);lo=0;hi=len(rows)
        while lo<hi:
            mid=(lo+hi)//2
            if int(rows[mid][0])<value:lo=mid+1
            else:hi=mid
        if lo<len(rows) and rows[lo][0]==key:return [rows[lo][1],rows[lo][2]]
        return None

    def _factor_key_at(self,p,index,guard):
        if self.factor_store is None:return sorted(p["index"],key=int)[index]
        if type(index) is not int or not 0<=index<p["index_count"]:raise IndexError(index)
        for i,desc in enumerate(p["index_pages"]):
            if index<desc[3]:return self._projection_rows(p,i,guard)[index][0]
            index-=desc[3]
        raise ValueError("projection key cursor")

    def _vector_node(self,ref,guard):
        """Read a bounded content-addressed persistent vector node."""
        if (not isinstance(ref,list) or len(ref)!=2 or not isinstance(ref[0],str) or
                len(ref[0])!=64 or type(ref[1]) is not int or ref[1]<1):
            raise ValueError("invalid vector reference")
        guard();node=self.factor_store.get(ref[0]);n=ref[1]
        if n==1:
            if not isinstance(node,list) or len(node)!=1:raise ValueError("vector leaf shape")
            return node
        if not isinstance(node,dict) or set(node)!={"left","right"}:
            raise ValueError("vector branch shape")
        left,right=node["left"],node["right"]
        for child in (left,right):
            if (not isinstance(child,list) or len(child)!=2 or not isinstance(child[0],str) or
                    len(child[0])!=64 or type(child[1]) is not int or child[1]<1):
                raise ValueError("vector child shape")
        split=1<<((n-1).bit_length()-1)
        if left[1]!=split or right[1]!=n-split:
            raise ValueError("vector branch cardinality")
        return node

    def _vector_append(self,ref,item,guard):
        """Append one item by copying only the logarithmic right frontier."""
        guard();leaf=[self.factor_store.put([item]),1]
        def join(left,right):
            guard();return [self.factor_store.put(dict(left=left,right=right)),left[1]+right[1]]
        def append(root):
            node=self._vector_node(root,guard);n=root[1]
            if n&(n-1)==0:return join(root,leaf)
            return join(node["left"],append(node["right"]))
        return leaf if ref is None else append(ref)

    def _vector_items(self,ref,guard):
        if ref is None:return
        node=self._vector_node(ref,guard)
        if ref[1]==1:
            yield node[0]
        else:
            yield from self._vector_items(node["left"],guard)
            yield from self._vector_items(node["right"],guard)
    def _vector_at(self,ref,index,guard):
        """Read one item from a persistent vector in logarithmic time."""
        if (not isinstance(ref,list) or len(ref)!=2 or type(index) is not int or
                not 0<=index<ref[1]):
            raise IndexError(index)
        node=self._vector_node(ref,guard)
        while ref[1]>1:
            left,right=node["left"],node["right"]
            if index<left[1]:
                ref=left
            else:
                index-=left[1];ref=right
            node=self._vector_node(ref,guard)
        return node[0]

    # Inline lists remain accepted for older codec-3 checkpoints. New long
    # translation sequences use the existing bounded persistent vector.
    _translation_inline_limit=64

    @staticmethod
    def _translation_hash(h):
        if not isinstance(h,str) or len(h)!=64 or any(c not in "0123456789abcdef" for c in h):
            raise ValueError("factor translation hash")
        return h

    def _translation_count(self,refs,guard):
        if isinstance(refs,list):
            for h in refs:
                guard();self._translation_hash(h)
            return len(refs)
        if not isinstance(refs,dict) or set(refs)!={"vector"}:
            raise ValueError("factor translation reference index")
        root=refs["vector"]
        self._vector_node(root,guard)
        return root[1]

    def _translation_items(self,refs,guard):
        self._translation_count(refs,guard)
        items=refs if isinstance(refs,list) else self._vector_items(refs["vector"],guard)
        for h in items:
            guard();yield self._translation_hash(h)

    def _translation_at(self,refs,i,guard):
        if type(i) is not int or not 0<=i<self._translation_count(refs,guard):
            raise ValueError("translation ordinal")
        if isinstance(refs,list):return self._translation_hash(refs[i])
        root=refs["vector"]
        while True:
            node=self._vector_node(root,guard)
            if root[1]==1:return self._translation_hash(node[0])
            left=node["left"]
            if i<left[1]:root=left
            else:i-=left[1];root=node["right"]

    def _translation_append(self,refs,h,guard):
        self._translation_hash(h);guard()
        if isinstance(refs,list):
            if len(refs)<self._translation_inline_limit:
                refs.append(h);return refs
            root=None
            for old in refs:
                root=self._vector_append(root,self._translation_hash(old),guard)
        else:
            self._translation_count(refs,guard);root=refs["vector"]
        return {"vector":self._vector_append(root,h,guard)}

    def _load_factor_translation(self,h,guard):
        guard();item=self.factor_store.get(h)
        if not isinstance(item,dict) or "fibers_ref" not in item:
            raise ValueError("translation vector descriptor")
        ref=item["fibers_ref"]
        if ref is None:raise ValueError("empty translation vector")
        out=dict(item);out.pop("fibers_ref")
        out["fibers"]=list(self._vector_items(ref,guard))
        return out

    def _projection_put(self,p,key,point,guard):
        pages=p["index_pages"];value=int(key)
        if pages:
            starts=[int(d[0]) for d in pages];i=max(0,bisect_right(starts,value)-1)
            if value>int(pages[i][1]) and i+1<len(pages):i+=1
            rows=self._projection_rows(p,i,guard)
        else:i=0;rows=[]
        lo=0;hi=len(rows)
        while lo<hi:
            mid=(lo+hi)//2
            if int(rows[mid][0])<value:lo=mid+1
            else:hi=mid
        if lo<len(rows) and rows[lo][0]==key:
            ref=self._vector_append([rows[lo][1],rows[lo][2]],point,guard)
            rows[lo]=[key,*ref]
        else:
            rows.insert(lo,[key,*self._vector_append(None,point,guard)]);p["index_count"]+=1
        def descriptor(part):
            return [part[0][0],part[-1][0],self.factor_store.put(part),len(part),sum(r[2] for r in part)]
        if len(rows)>self.factor_page_entries:
            middle=len(rows)//2;pages[i:i+1]=[descriptor(rows[:middle]),descriptor(rows[middle:])]
        else:
            new=descriptor(rows)
            if pages:pages[i]=new
            else:pages.append(new)
        p["index_pages"]=pages

    def _factor_points(self,p,key,guard):
        if self.factor_store is None:return p["index"].get(key,[])
        desc=self._factor_ref_for_key(p,key,guard)
        if desc is None:return []
        guard()
        if not isinstance(desc,list) or len(desc)!=2 or not isinstance(desc[0],str) or type(desc[1]) is not int:
            raise ValueError("factor bucket descriptor")
        return list(self._vector_items(desc,guard))

    def _materialize_factor_witness(self,w,guard):
        if not isinstance(w,dict):raise ValueError("physical factor witness")
        if "messages" in w:return w
        if self.factor_store is None or w.get("store_identity")!=self.identity:
            raise ValueError("foreign factor page references")
        refs=w.get("messages_refs")
        if not isinstance(refs,list) or len(refs)!=len(self.groups):
            raise ValueError("factor message page index")
        messages=[]
        for group_refs in refs:
            alternatives=[]
            for h in self._translation_items(group_refs,guard):
                item=self._load_factor_translation(h,guard)
                fibers=item.get("fibers")
                if not isinstance(fibers,list):raise ValueError("factor fiber block")
                expanded=[]
                for code,desc in fibers:
                    if desc is None:points=[]
                    else:
                        if not isinstance(desc,list) or len(desc)!=2:raise ValueError("factor fiber descriptor")
                        points=list(self._vector_items(desc,guard))
                    expanded.append([code,points])
                item=dict(item,fibers=expanded)
                alternatives.append(item)
            alternatives.sort(key=lambda item:item["C"])
            messages.append(alternatives)
        out=dict(U=w.get("U"),V=w.get("V"),messages=messages)
        if "association" in w:out["association"]=w["association"]
        return out

    def _validate_factor_state(self,u,v,p,guard):
        if not isinstance(p,dict) or p.get("identity") not in (None,self._factor_identity(u,v)):
            raise ValueError("foreign factor cursor")
        row=p.get("row");group=p.get("group");anchor=p.get("anchor")
        index=p.get("index");index_pages=p.get("index_pages");index_count=p.get("index_count")
        seen=p.get("seen");current=p.get("current")
        if type(row) is not int or not 0<=row<=len(self.rows):raise ValueError("factor row cursor")
        factor_identity=self._factor_identity(u,v)
        start_hash=digest(encode([factor_identity,"factor_index_start"]))
        index_hash=p.get("index_hash")
        if not isinstance(index_hash,str) or len(index_hash)!=64:
            raise ValueError("factor index prefix proof shape")
        cached_index=self._verified_factor_index
        if cached_index is not None and cached_index[0]==factor_identity and row>=cached_index[1]:
            verified_index=cached_index[2];start=cached_index[1]
        else:verified_index=start_hash;start=0
        for ordinal in range(start,row):
            guard();q,r=self.rows[ordinal]
            verified_index=digest(encode([verified_index,ordinal,q,r,u*q+v*r]))
        if verified_index!=index_hash:raise ValueError("factor index prefix proof mismatch")
        self._verified_factor_index=(factor_identity,row,verified_index)
        if type(group) is not int or not 0<=group<len(self.groups):raise ValueError("factor group cursor")
        if type(anchor) is not int or anchor<0:raise ValueError("factor anchor cursor")
        if not isinstance(seen,list):raise ValueError("factor index state")
        if self.factor_store is None:
            if not isinstance(index,dict):raise ValueError("factor index state")
            key_count=len(index)
        else:
            if index is not None or not isinstance(index_pages,list) or type(index_count) is not int or index_count<0:
                raise ValueError("paged factor index state")
            key_count=0;point_count=0;previous=None
            for desc in index_pages:
                if (not isinstance(desc,list) or len(desc)!=5 or
                        not isinstance(desc[0],str) or not desc[0].lstrip("-").isdigit() or
                        not isinstance(desc[1],str) or not desc[1].lstrip("-").isdigit() or
                        int(desc[0])>int(desc[1]) or not isinstance(desc[2],str) or len(desc[2])!=64 or
                        type(desc[3]) is not int or not 1<=desc[3]<=self.factor_page_entries or
                        type(desc[4]) is not int or desc[4]<desc[3] or
                        (previous is not None and int(previous)>=int(desc[0]))):
                    raise ValueError("projection page index descriptor")
                previous=desc[1];key_count+=desc[3];point_count+=desc[4]
            if key_count!=index_count or point_count!=row:raise ValueError("projection page prefix cardinality")
        if anchor>key_count*(self.miss+1) or len(seen)>anchor:
            raise ValueError("factor anchor coverage")
        if row<len(self.rows) and (group!=0 or anchor!=0 or current is not None):
            raise ValueError("factor translation before complete projection")
        # A digest of the expected coordinate stream is not a proof of the
        # actual buckets. Each stored point must be in the exact prefix,
        # project to its bucket, and occur once. Given disjoint canonical keys
        # and the independently checked cardinality, this proves full coverage.
        def check_point(key,point):
            guard()
            if not isinstance(point,list) or len(point)!=2 or any(type(x) is not int for x in point):
                raise ValueError("factor coordinate")
            t=tuple(point);ordinal=bisect_left(self.rows,t)
            if ordinal>=row or self.rows[ordinal]!=t:
                raise ValueError("factor coordinate prefix/order")
            if str(u*point[0]+v*point[1])!=key:raise ValueError("factor projection mismatch")
            return ordinal
        def check_bucket(key,points,count):
            if (not isinstance(key,str) or not key.lstrip("-").isdigit() or
                    str(int(key))!=key or not isinstance(points,list) or
                    not points or len(points)!=count):
                raise ValueError("factor projection bucket")
            last=-1
            for point in points:
                ordinal=check_point(key,point)
                if ordinal<=last:raise ValueError("factor coordinate prefix/order")
                last=ordinal
            return last
        def check_vector(key,ref):
            # Immutable subtrees can be verified incrementally along the right
            # frontier. The bounded LRU is not a trusted persisted certificate.
            cache_key=(factor_identity,key,tuple(ref))
            cached=self._verified_bucket_nodes.get(cache_key)
            if cached is not None:
                self._verified_bucket_nodes.move_to_end(cache_key)
                if cached[1]>=row:raise ValueError("factor subtree outside coordinate prefix")
                return cached
            node=self._vector_node(ref,guard)
            if ref[1]==1:
                ordinal=check_point(key,node[0]);bounds=(ordinal,ordinal)
            else:
                lo=check_vector(key,node["left"]);hi=check_vector(key,node["right"])
                if lo[1]>=hi[0]:raise ValueError("factor subtree coordinate overlap/order")
                bounds=(lo[0],hi[1])
            self._verified_bucket_nodes[cache_key]=bounds
            if len(self._verified_bucket_nodes)>4096:self._verified_bucket_nodes.popitem(last=False)
            return bounds
        if self.factor_store is None:
            count=0
            for key,points in index.items():
                guard()
                if not isinstance(points,list):raise ValueError("factor projection bucket")
                check_bucket(key,points,len(points));count+=len(points)
            if count!=row:raise ValueError("factor prefix cardinality")
        else:
            # Memoize only mathematically verified immutable page descriptors
            # belonging to the current index. Changed pages are independently
            # read and checked; every actual block access still verifies SHA-256.
            verified={}
            for i,desc in enumerate(index_pages):
                guard();page_key=(factor_identity,tuple(desc))
                maximum=self._verified_projection_pages.get(page_key)
                if maximum is None:
                    maximum=-1
                    for key,h,count in self._projection_rows(p,i,guard):
                        guard();maximum=max(maximum,check_vector(key,[h,count])[1])
                if maximum>=row:raise ValueError("factor page outside coordinate prefix")
                verified[page_key]=maximum
            self._verified_projection_pages=verified
        if any(type(c) is not int for c in seen) or len(set(seen))!=len(seen):
            raise ValueError("factor anchor set")
        prefix_identity=digest(encode([self._factor_identity(u,v),row,group,
                                       index_pages if self.factor_store is not None else index]))
        cached=self._verified_factor_prefix
        if cached is not None and cached[0]==prefix_identity and anchor>=cached[1]:
            expected_seen=set(cached[2]);start=cached[1]
        else:
            expected_seen=set();start=0
        for ordinal in range(start,anchor):
            guard();i,j=divmod(ordinal,self.miss+1)
            if i>=key_count:raise ValueError("factor anchor exceeds indexed keys")
            expected_seen.add(self.groups[group][j]-int(self._factor_key_at(p,i,guard)))
        if expected_seen!=set(seen):raise ValueError("factor anchor prefix does not match cursor")
        if current is not None:
            if not isinstance(current,dict):raise ValueError("factor in-flight translation")
            if anchor==0:raise ValueError("factor in-flight translation without anchor")
            i,j=divmod(anchor-1,self.miss+1)
            expected_c=self.groups[group][j]-int(self._factor_key_at(p,i,guard))
            if current.get("C")!=expected_c:raise ValueError("factor in-flight anchor mismatch")
        self._verified_factor_prefix=(prefix_identity,anchor,frozenset(expected_seen))
        if current is not None:
            if not isinstance(current,dict) or type(current.get("C")) is not int:
                raise ValueError("factor in-flight translation")
            if self.factor_store is None:fibers=current.get("fibers")
            else:
                if "fibers_ref" not in current:raise ValueError("missing in-flight vector reference")
                fibers=list(self._vector_items(current["fibers_ref"],guard))
            missing=current.get("missing")
            if not isinstance(fibers,list) or not 0<=len(fibers)<=len(self.groups[group]):
                raise ValueError("factor in-flight fibers")
            if type(missing) is not int or missing!=sum(
                    (desc is None) if self.factor_store is not None else (not pts)
                    for x,pts in fibers for desc in ([pts] if self.factor_store is not None else [None])):
                raise ValueError("factor in-flight omissions")
            for j,item in enumerate(fibers):
                if not isinstance(item,list) or len(item)!=2 or item[0]!=self.groups[group][j]:
                    raise ValueError("factor in-flight code order")
                expected_key=str(item[0]-current["C"])
                if self.factor_store is None:
                    if item[1]!=self._factor_points(p,expected_key,guard):raise ValueError("factor in-flight fiber mismatch")
                elif item[1]!=self._factor_ref_for_key(p,expected_key,guard):
                    raise ValueError("factor in-flight fiber reference mismatch")
        if self.factor_store is None:
            alternatives=p.get("alternatives")
            if not isinstance(alternatives,list):raise ValueError("factor alternatives")
            for item in alternatives:
                if not isinstance(item,dict) or type(item.get("C")) is not int:
                    raise ValueError("factor alternative shape")
                fibers=item.get("fibers")
                if not isinstance(fibers,list) or len(fibers)!=len(self.groups[group]):
                    raise ValueError("factor alternative coverage")
                if item.get("optional_omissions")!=self.miss-sum(not pts for x,pts in fibers):
                    raise ValueError("factor alternative omission budget")
        else:
            alternatives_refs=p.get("alternatives_refs");messages_refs=p.get("messages_refs")
            if not isinstance(messages_refs,list) or len(messages_refs)!=group:
                raise ValueError("factor alternative page references")
            self._translation_count(alternatives_refs,guard)
            if any(not self._translation_count(refs,guard) for refs in messages_refs):
                raise ValueError("completed factor message references")
        return True

    def _validate_physical_factors(self,u,v,w,guard):
        """Check a completed factor payload without rebuilding its index.

        This is deliberately a structural/arithmetic check, not the terminal
        completeness oracle.  Reconstructing oracle_physical() while a shared
        association cursor is pending repeated the entire projection and
        translation search on every batch, defeating factor_page().
        """
        if isinstance(w,dict) and "messages_refs" in w:
            refs=w.get("messages_refs")
            if ((w.get("U"),w.get("V"))!=(u,v) or w.get("store_identity")!=self.identity or
                    self.factor_store is None or not isinstance(refs,list) or len(refs)!=len(self.groups)):
                raise ValueError("physical factor page identity")
            for group_refs in refs:
                guard()
                if not self._translation_count(group_refs,guard):
                    raise ValueError("physical factor page references")
            return True
        w=self._materialize_factor_witness(w,guard)
        if (not isinstance(w,dict) or type(w.get("U")) is not int or type(w.get("V")) is not int or
                (w.get("U"),w.get("V"))!=(u,v)):
            raise ValueError("physical factor identity")
        messages=w.get("messages")
        if not isinstance(messages,list) or len(messages)!=len(self.groups):
            raise ValueError("physical factor message coverage")
        for group,alternatives in zip(self.groups,messages):
            guard()
            if not isinstance(alternatives,list) or not alternatives:
                raise ValueError("empty physical factor alternatives")
            seen=set()
            for item in alternatives:
                guard()
                if not isinstance(item,dict) or type(item.get("C")) is not int or item["C"] in seen:
                    raise ValueError("physical translation descriptor")
                seen.add(item["C"])
                fibers=item.get("fibers")
                if not isinstance(fibers,list) or len(fibers)!=len(group):
                    raise ValueError("physical fiber coverage")
                missing=0
                for code,fiber in zip(group,fibers):
                    if (not isinstance(fiber,list) or len(fiber)!=2 or type(fiber[0]) is not int or
                            fiber[0]!=code or not isinstance(fiber[1],list)):
                        raise ValueError("physical fiber shape")
                    if not fiber[1]:missing+=1
                    for point in fiber[1]:
                        guard()
                        if (not isinstance(point,list) or len(point)!=2 or any(type(x) is not int for x in point) or
                                tuple(point) not in self.rows or
                                code!=item["C"]+u*point[0]+v*point[1]):
                            raise ValueError("physical fiber arithmetic")
                if (missing>self.miss or type(item.get("optional_omissions")) is not int or
                        item.get("optional_omissions")!=self.miss-missing):
                    raise ValueError("physical omission budget")
        return True

    def terminal_certificate(self,cp,guard=lambda:None):
        """Codec-3 terminal status is certified by the independent validator."""
        if digest(encode(cp)) in self._terminal_certified:return True
        s=self.validate(cp,guard)
        return s["status"] in ("exhaustive_in_box","impossible_in_box","truncated")

    def scheduler_checkpoint(self,cp,guard=lambda:None):
        """Scheduler contract: validate any checkpoint, then report terminality.
        The public terminal certificate remains strict for terminal claims.
        """
        state=self.validate(cp,guard)
        return state["status"] in ("exhaustive_in_box","impossible_in_box","truncated")

    def scheduled_batch(self,scheduler,job,units=1):
        return scheduler.run_one(job,self.identity,self.initial(),
            lambda cp,g:self.batch(cp,g,units),
            validate_checkpoint=self.scheduler_checkpoint)
    def shared_branches(self,w,guard):
        """Compatibility iterator backed by the same serializable page cursor."""
        cp=None
        while True:
            cp,branches,done=self.shared_page(w,cp,guard,units=64)
            yield from branches
            if done:return

    def shared_page(self,w,cp,guard,units=1,*,_validate_only=False):
        """Enumerate bounded pages of translation/omission combinations.

        For externally stored translations, cumulative radices are themselves
        a content-addressed persistent vector. Checkpoints retain only one
        root per message; old inline-prefix checkpoints remain readable.
        """
        if type(units) is not int or units<1 or type(_validate_only) is not bool:raise ValueError("units")
        identity=digest(encode([self.identity,"shared_page_v1",w]))
        paged="messages_refs" in w
        if paged:
            if self.factor_store is None or w.get("store_identity")!=self.identity:
                raise ValueError("foreign factor page store")
            refs=w["messages_refs"]
            def load_alt(g,i):
                return self._load_factor_translation(self._translation_at(refs[g],i,guard),guard)
        else:
            messages=w.get("messages")
            if not isinstance(messages,list) or len(messages)!=len(self.groups):raise ValueError("association messages")
        if self._verified_shared_radix is None or self._verified_shared_radix[0]!=identity:
            if paged:
                roots=[]
                for group_refs in refs:
                    if not self._translation_count(group_refs,guard):raise ValueError("empty translation page")
                    root=None;running=0
                    for h in self._translation_items(group_refs,guard):
                        item=self._load_factor_translation(h,guard);fibers=item.get("fibers")
                        if not isinstance(fibers,list) or len(fibers)!=len(self.groups[len(roots)]):
                            raise ValueError("translation fiber index")
                        present=sum(desc is not None for code,desc in fibers)
                        running+=1+(present if item.get("optional_omissions") else 0)
                        root=self._vector_append(root,running,guard)
                    if root is None or root[1]!=self._translation_count(group_refs,guard):
                        raise ValueError("association radix vector coverage")
                    roots.append(root)
                self._verified_shared_radix=(identity,"paged",roots)
            else:
                counts=[]
                for ms in messages:
                    prefix=[];n=0
                    for item in ms:
                        guard();present=sum(bool(points) for code,points in item["fibers"])
                        n+=1+(present if item["optional_omissions"] else 0);prefix.append(n)
                    if not prefix:raise ValueError("empty association radix")
                    counts.append(prefix)
                self._verified_shared_radix=(identity,"inline",counts)
        mode=self._verified_shared_radix[1]
        if paged:
            if mode!="paged":raise ValueError("association radix mode")
            prefix_refs=self._verified_shared_radix[2]
            radices=[self._vector_at(root,root[1]-1,guard) for root in prefix_refs]
        else:
            if mode!="inline":raise ValueError("association radix mode")
            prefixes=self._verified_shared_radix[2]
            radices=[prefix[-1] for prefix in prefixes]
        total=1
        for radix in radices:total*=radix
        start_hash=digest(encode([identity,"shared_page_start"]))
        if cp is None:
            if _validate_only:raise ValueError("absent association cursor")
            s=dict(identity=identity,cursor=0,total=total,history_hash=start_hash)
            if paged:s["prefix_refs"]=prefix_refs
            else:s["prefixes"]=prefixes
        else:
            s=unseal(cp)
            if paged and "prefixes" in s and "prefix_refs" not in s:
                # One-way cold migration from the earlier inline checkpoint
                # representation. Verify it exactly before replacing it.
                legacy=[list(self._vector_items(root,guard)) for root in prefix_refs]
                if s.get("prefixes")!=legacy:raise ValueError("legacy association radix mismatch")
                s.pop("prefixes");s["prefix_refs"]=prefix_refs
        if (s.get("identity")!=identity or s.get("total")!=total or
                type(s.get("cursor")) is not int or not 0<=s["cursor"]<=total):
            raise ValueError("foreign or invalid association cursor")
        if paged:
            if s.get("prefix_refs")!=prefix_refs or "prefixes" in s:
                raise ValueError("association radix reference mismatch")
        elif s.get("prefixes")!=prefixes or "prefix_refs" in s:
            raise ValueError("association radix mismatch")
        def selected(g,j):
            if paged:
                root=prefix_refs[g];lo,hi=0,root[1]
                while lo<hi:
                    mid=(lo+hi)//2
                    if self._vector_at(root,mid,guard)<=j:lo=mid+1
                    else:hi=mid
                i=lo
                if i>=root[1]:raise ValueError("association radix cursor")
                base=0 if i==0 else self._vector_at(root,i-1,guard)
            else:
                prefix=prefixes[g];i=bisect_right(prefix,j)
                if i>=len(prefix):raise ValueError("association radix cursor")
                base=0 if i==0 else prefix[i-1]
            option=j-base
            item=load_alt(g,i) if paged else messages[g][i]
            fibers=item["fibers"]
            missing=[x for x,desc in fibers if not desc]
            present=[x for x,desc in fibers if desc]
            if option>len(present) or (option and not item["optional_omissions"]):
                raise ValueError("association omission radix")
            extra=None if option==0 else present[option-1]
            return item,sorted(missing+([] if extra is None else [extra]))
        def points_for(desc):
            if not paged:return desc
            if desc is None:return []
            return list(self._vector_items(desc,guard))
        def one(ordinal):
            guard();n=ordinal;indices=[]
            if paged:
                for root in reversed(prefix_refs):
                    radix=self._vector_at(root,root[1]-1,guard)
                    n,j=divmod(n,radix);indices.append(j)
            else:
                for prefix in reversed(prefixes):
                    n,j=divmod(n,prefix[-1]);indices.append(j)
            domains={};translations=[];omissions=[];ok=True
            for g,j in enumerate(reversed(indices)):
                guard();m,omit=selected(g,j)
                translations.append(m["C"]);omissions.append(omit)
                for x,desc in m["fibers"]:
                    guard()
                    if x in omit:continue
                    pts=set(map(tuple,points_for(desc)))
                    if x in domains:pts &= domains[x]
                    if not pts:ok=False;break
                    domains[x]=pts
                if not ok:break
            return (dict(C=translations,omitted=omissions,
                         fibers=[[x,sorted(p)] for x,p in sorted(domains.items())]) if ok else None)
        history_hash=s.get("history_hash")
        if not isinstance(history_hash,str) or len(history_hash)!=64:
            raise ValueError("association cursor proof shape")
        cache_key=(identity,s["cursor"],history_hash)
        if self._verified_shared_history!=cache_key:
            verified=start_hash
            for ordinal in range(s["cursor"]):
                verified=digest(encode([verified,ordinal,one(ordinal)]))
            if verified!=history_hash:raise ValueError("association cursor proof mismatch")
            self._verified_shared_history=cache_key
        if _validate_only:return cp,[],s["cursor"]==total
        end=min(total,s["cursor"]+units);out=[];verified=history_hash
        for ordinal in range(s["cursor"],end):
            branch=one(ordinal);verified=digest(encode([verified,ordinal,branch]))
            if branch is not None:out.append(branch)
        s=dict(s,cursor=end,history_hash=verified)
        self._verified_shared_history=(identity,end,verified)
        guard();return seal(s),out,s["cursor"]==total
    def initial(self):
        return seal(dict(codec=3,identity=self.identity,cursor=0,divisibility=0,
                         span=0,geometry=0,accepted=[],pending=None,status="running",
                         cert_cursor=0,cert_pages=[],cert_active=[],final_status=None))
    def factor_page(self,u,v,state,guard,units=1):
        """Persistent local factors, one coordinate or code per work unit.

        Every valid translation maps at least one of the first miss+1
        distinct codes. Enumerate these anchors without assuming a surviving
        pair. The state is untrusted until independently certified.
        """
        if type(units) is not int or units<1:raise ValueError("units")
        p=deepcopy(state) if state is not None else dict(row=0,
            index={} if self.factor_store is None else None,
            index_pages=[] if self.factor_store is not None else None,
            index_count=0 if self.factor_store is not None else None,group=0,
            anchor=0,seen=[],current=None,
            messages=[] if self.factor_store is None else None,
            alternatives=[] if self.factor_store is None else None,
            messages_refs=[] if self.factor_store is not None else None,
            alternatives_refs=[] if self.factor_store is not None else None)
        identity=self._factor_identity(u,v)
        if p.get("identity") not in (None,identity):raise ValueError("foreign factor cursor")
        p["identity"]=identity
        if state is None:p["index_hash"]=digest(encode([identity,"factor_index_start"]))
        elif not isinstance(p.get("index_hash"),str):raise ValueError("missing factor index prefix proof")
        if state is not None:self._validate_factor_state(u,v,p,guard)
        for _ in range(units):
            guard()
            if p["row"]<len(self.rows):
                ordinal=p["row"];q,r=self.rows[ordinal];projection=u*q+v*r
                if self.factor_store is None:
                    p["index"].setdefault(str(projection),[]).append([q,r])
                else:
                    self._projection_put(p,str(projection),[q,r],guard)
                p["index_hash"]=digest(encode([p["index_hash"],ordinal,q,r,projection]))
                p["row"]=ordinal+1
                continue
            if p["group"]==len(self.groups):break
            g=self.groups[p["group"]];key_count=self._factor_index_keys(p)
            if p["current"] is not None:
                a=p["current"]
                if self.factor_store is None:processed=len(a["fibers"])
                else:processed=0 if a["fibers_ref"] is None else a["fibers_ref"][1]
                x=g[processed];key=str(x-a["C"])
                if self.factor_store is None:
                    pts=self._factor_points(p,key,guard);fiber=pts;missing=not pts
                    a["fibers"].append([x,fiber])
                else:
                    fiber=self._factor_ref_for_key(p,key,guard);missing=fiber is None
                    a["fibers_ref"]=self._vector_append(a["fibers_ref"],[x,fiber],guard)
                a["missing"]+=missing
                if a["missing"]>self.miss:p["current"]=None
                elif processed+1==len(g):
                    a["optional_omissions"]=self.miss-a.pop("missing")
                    if self.factor_store is None:p["alternatives"].append(a)
                    else:p["alternatives_refs"]=self._translation_append(p["alternatives_refs"],self.factor_store.put(a),guard)
                    p["current"]=None
                continue
            if p["anchor"]==key_count*(self.miss+1):
                if self.factor_store is None:
                    if not p["alternatives"]:return None,None,True
                    p["messages"].append(sorted(p["alternatives"],key=lambda a:a["C"]))
                    p.update(group=p["group"]+1,anchor=0,seen=[],alternatives=[])
                else:
                    if not self._translation_count(p["alternatives_refs"],guard):return None,None,True
                    p["messages_refs"].append(deepcopy(p["alternatives_refs"]))
                    p.update(group=p["group"]+1,anchor=0,seen=[],alternatives_refs=[])
                continue
            i,j=divmod(p["anchor"],self.miss+1);p["anchor"]+=1
            projection=self._factor_key_at(p,i,guard)
            c=g[j]-int(projection)
            if c not in p["seen"]:
                p["seen"].append(c)
                p["current"]=dict(C=c,fibers=[],missing=0) if self.factor_store is None else dict(C=c,fibers_ref=None,missing=0)
        if p["group"]==len(self.groups):
            if self.factor_store is None:
                return None,dict(U=u,V=v,messages=p["messages"]),True
            return None,dict(U=u,V=v,messages_refs=p["messages_refs"],
                             store_identity=self.identity),True
        return p,None,False

    def _accepted_witness(self,accepted,i):
        lo,hi=0,len(accepted)
        while lo<hi:
            mid=(lo+hi)//2
            if accepted[mid][0]<i:lo=mid+1
            else:hi=mid
        return accepted[lo][1] if lo<len(accepted) and accepted[lo][0]==i else None

    def _certify_pair(self,i,accepted,guard):
        """Independent anchor-free check for one coefficient pair."""
        u,v=self.pair(i)
        stored=self._accepted_witness(accepted,i)
        if gcd(abs(u),abs(v)) not in self.scales:
            if stored is not None:raise ValueError("filtered pair has a stored witness")
            witness=self.oracle_physical(u,v,guard) if self.physical else self.oracle_fit(u,v,guard)
            if witness is not None:raise ValueError("divisibility filter rejected an independent witness")
            return [i,"divisibility",None]
        if abs(u)*self.P+abs(v)*self.R<self.minspan:
            if stored is not None:raise ValueError("filtered pair has a stored witness")
            witness=self.oracle_physical(u,v,guard) if self.physical else self.oracle_fit(u,v,guard)
            if witness is not None:raise ValueError("span filter rejected an independent witness")
            return [i,"span",None]
        witness=self.oracle_physical(u,v,guard) if self.physical else self.oracle_fit(u,v,guard)
        if witness is not None and self.physical and self.shared and not self.oracle_shared_exists(witness,guard):
            witness=None
        if stored is not None and self.physical:stored=self._materialize_factor_witness(stored,guard)
        if witness is not None and self.physical and self.shared:
            witness["association"]="shared_retained_code"
        if (witness is None)!=(stored is None):
            raise ValueError("independent terminal existence mismatch")
        if stored is not None:
            if self.physical:
                if witness!=stored:raise ValueError("independent physical factor mismatch")
            else:
                if (type(stored.get("U")) is not int or type(stored.get("V")) is not int or
                        (stored.get("U"),stored.get("V"))!=(u,v) or
                        not isinstance(stored.get("messages"),list) or len(stored["messages"])!=len(self.groups)):
                    raise ValueError("stored numeric witness identity")
                for group,message in zip(self.groups,stored["messages"]):
                    guard()
                    if (not isinstance(message,dict) or type(message.get("C")) is not int or
                            not isinstance(message.get("coordinates"),list) or
                            not isinstance(message.get("omitted"),list) or
                            any(type(x) is not int for x in message["omitted"]) or
                            any(not isinstance(point,list) or len(point)!=3 or any(type(x) is not int for x in point)
                                for point in message["coordinates"]) or
                            sorted([x for x,q,r in message["coordinates"]]+message["omitted"])!=group or
                            len(message["omitted"])>self.miss or any(
                                (q,r) not in self.rows or x!=message["C"]+u*q+v*r
                                for x,q,r in message["coordinates"])):
                        raise ValueError("stored numeric witness arithmetic")
        return [i,"geometry" if stored is None else "accepted",
                None if stored is None else digest(encode(stored))]

    def _flush_certification_page(self,s):
        active=s["cert_active"]
        if not active:return
        if self.factor_store is None:s["cert_pages"].append(active)
        else:s["cert_pages"].append([self.factor_store.put(active),len(active)])
        s["cert_active"]=[]

    def _certificate_page_rows(self,page,guard):
        guard()
        if self.factor_store is None:
            rows=page
        else:
            if not isinstance(page,list) or len(page)!=2 or not isinstance(page[0],str) or type(page[1]) is not int:
                raise ValueError("certificate page descriptor")
            rows=self.factor_store.get(page[0])
            if not isinstance(rows,list) or len(rows)!=page[1]:raise ValueError("certificate page count")
        if not isinstance(rows,list) or not 1<=len(rows)<=self.cert_page_entries:
            raise ValueError("certificate page shape")
        return rows

    def _verify_cert_prefix(self,s,guard,*,check_blocks=False):
        """Independently verify the certified prefix, including cold resumes.

        A prefix is not trusted because its envelope is sealed. Cache only
        complete mathematically verified pages and the bounded active page,
        bound to the exact accepted list and the ordinal. A new/changed page
        is verified independently. Warm validation never re-runs the oracle
        for unchanged completed pages; explicit terminal checks still read
        external blocks to detect storage corruption.
        """
        accepted=s["accepted"]
        identity=digest(encode([self.identity,accepted]))
        old=self._verified_cert_prefix
        old_pages,old_active=old[1:] if old is not None and old[0]==identity else ({},(0,[]))
        pages={};covered=0;counts=dict(divisibility=0,span=0,geometry=0)
        def verify(i,row):
            guard()
            if not isinstance(row,list) or len(row)!=3 or type(row[0]) is not int or row[0]!=i:
                raise ValueError("certificate prefix sequence")
            if row!=self._certify_pair(i,accepted,guard):
                raise ValueError("certificate prefix mathematical mismatch")
            return row[1]
        for page in s["cert_pages"]:
            guard();page_key=(covered,digest(encode(page)))
            cached=old_pages.get(page_key)
            if cached is None:
                rows=self._certificate_page_rows(page,guard)
                partial=dict(divisibility=0,span=0,geometry=0)
                for j,row in enumerate(rows):
                    category=verify(covered+j,row)
                    if category in partial:partial[category]+=1
                cached=(len(rows),partial)
            elif check_blocks and self.factor_store is not None:
                self._certificate_page_rows(page,guard)
            length,partial=cached
            pages[page_key]=cached;covered+=length
            for key in counts:counts[key]+=partial[key]
        active_start=covered
        old_start,old_rows=old_active
        active=[]
        for j,row in enumerate(s["cert_active"]):
            guard();row_hash=digest(encode(row))
            if old_start==active_start and j<len(old_rows) and old_rows[j][0]==row_hash:
                category=old_rows[j][1]
            else:category=verify(active_start+j,row)
            active.append((row_hash,category))
            if category in counts:counts[category]+=1
            covered+=1
        if covered!=s["cert_cursor"]:raise ValueError("certificate prefix coverage")
        self._verified_cert_prefix=(identity,pages,(active_start,active))
        return covered,counts

    def _read_certification_entries(self,s,guard):
        for page in s["cert_pages"]:
            rows=self._certificate_page_rows(page,guard)
            for row in rows:
                guard()
                yield row
        if not isinstance(s.get("cert_active"),list) or len(s["cert_active"])>=self.cert_page_entries:
            raise ValueError("certificate active page")
        for row in s["cert_active"]:
            guard()
            yield row

    def terminal_certificate(self,cp,guard=lambda:None):
        key=digest(encode(cp))
        if key in self._terminal_certified:
            # Warm mathematical certification does not excuse a missing or
            # corrupted external block. Read through the content-addressed store.
            if self.factor_store is not None:
                s=unseal(cp)
                for row in self._read_certification_entries(s,guard):pass
                if self.physical:
                    for _,w in s["accepted"]:self._materialize_factor_witness(w,guard)
            return True
        if key in self._terminal_verifying:raise ValueError("recursive terminal certificate")
        self._terminal_verifying.add(key)
        try:
            return self._terminal_certificate_check(cp,guard)
        finally:
            self._terminal_verifying.discard(key)

    def _terminal_certificate_check(self,cp,guard):
        key=digest(encode(cp))
        s=unseal(cp)
        if s.get("codec")!=3 or s.get("identity")!=self.identity or s.get("status") not in (
                "exhaustive_in_box","impossible_in_box","truncated"):
            raise ValueError("not a terminal MIX25l checkpoint")
        n=s.get("cursor");accepted=s.get("accepted")
        if type(n) is not int or not 0<=n<=min(self.total,self.limit) or not isinstance(accepted,list):
            raise ValueError("terminal search cursor")
        if any(type(s.get(k)) is not int or s[k]<0 for k in ("divisibility","span","geometry")):
            raise ValueError("terminal search counters")
        if n!=len(accepted)+sum(s[k] for k in ("divisibility","span","geometry")):
            raise ValueError("terminal search coverage")
        last=-1
        for item in accepted:
            if (not isinstance(item,list) or len(item)!=2 or type(item[0]) is not int or
                    not isinstance(item[1],dict) or not last<item[0]<n):
                raise ValueError("terminal accepted order")
            last=item[0]
        expected=("exhaustive_in_box" if accepted else "impossible_in_box") if n==self.total else "truncated" if n==self.limit else None
        if expected is None or s["status"]!=expected or s.get("final_status") is not None or s.get("pending") is not None:
            raise ValueError("terminal search status")
        if (type(s.get("cert_cursor")) is not int or s["cert_cursor"]!=n or
                not isinstance(s.get("cert_active"),list) or s["cert_active"] or
                not isinstance(s.get("cert_pages"),list)):
            raise ValueError("incomplete terminal certificate cursor")
        covered,counts=self._verify_cert_prefix(s,guard,check_blocks=True)
        if covered!=n:raise ValueError("terminal certificate coverage")
        if self.factor_store is not None and self.physical:
            for _,w in accepted:self._materialize_factor_witness(w,guard)
        if any(s.get(k)!=v for k,v in counts.items()):raise ValueError("terminal certificate counters")
        self._terminal_certified.add(key)
        return True

    def validate(self,cp,guard=lambda:None):
        s=unseal(cp)
        if s.get("codec")!=3 or s.get("identity")!=self.identity:
            raise ValueError("foreign enumeration checkpoint")
        n=s["cursor"];a=s["accepted"]
        if type(n) is not int or not 0<=n<=min(self.total,self.limit):
            raise ValueError("cursor")
        if any(type(s[k]) is not int or s[k]<0 for k in ("divisibility","span","geometry")):
            raise ValueError("counters")
        if not isinstance(a,list) or n!=len(a)+sum(s[k] for k in ("divisibility","span","geometry")):
            raise ValueError("coverage mismatch")
        last=-1
        for item in a:
            guard()
            if not isinstance(item,list) or len(item)!=2:raise ValueError("candidate record shape")
            i,w=item
            if type(i) is not int or not isinstance(w,dict) or not last<i<n:
                raise ValueError("candidate order or witness shape")
            last=i
            u,v=self.pair(i)
            if (type(w.get("U")) is not int or type(w.get("V")) is not int or
                    (w.get("U"),w.get("V"))!=(u,v)):
                raise ValueError("witness identity")
            if self.physical:
                if self.factor_store is not None and "messages_refs" in w:
                    if w.get("store_identity")!=self.identity or len(w["messages_refs"])!=len(self.groups):
                        raise ValueError("paged witness shape")
                elif not isinstance(w.get("messages"),list) or len(w["messages"])!=len(self.groups):
                    raise ValueError("witness shape")
                # Running checkpoints receive a bounded structural check.
                # The independent anchor-free oracle is reserved for the
                # terminal certificate below; replaying it for every already
                # accepted pair on every batch made validation cumulative.
                self._validate_physical_factors(u,v,w,guard)
                if self.shared and w.get("association")!="shared_retained_code":
                    raise ValueError("accepted candidate association mode")
                continue
            if len(w.get("messages",[]))!=len(self.groups):raise ValueError("witness shape")
            for g,m in zip(self.groups,w["messages"]):
                if sorted([x for x,q,r in m["coordinates"]]+m["omitted"])!=g or len(m["omitted"])>self.miss or any((q,r) not in self.rows or x!=m["C"]+u*q+v*r for x,q,r in m["coordinates"]):
                    raise ValueError("invalid witness")
        expected=("exhaustive_in_box" if a else "impossible_in_box") if n==self.total else "truncated" if n==self.limit else "running"
        pending=s.get("pending")
        cert_cursor=s.get("cert_cursor");cert_pages=s.get("cert_pages");cert_active=s.get("cert_active")
        if type(cert_cursor) is not int or not 0<=cert_cursor<=n or not isinstance(cert_pages,list) or not isinstance(cert_active,list):
            raise ValueError("certification cursor shape")
        cert_count=0
        for page in cert_pages:
            if self.factor_store is None:
                if not isinstance(page,list) or not 1<=len(page)<=self.cert_page_entries:
                    raise ValueError("inline certificate page shape")
                cert_count+=len(page)
            else:
                if (not isinstance(page,list) or len(page)!=2 or not isinstance(page[0],str) or
                        len(page[0])!=64 or type(page[1]) is not int or not 1<=page[1]<=self.cert_page_entries):
                    raise ValueError("external certificate page descriptor")
                cert_count+=page[1]
        cert_count+=len(cert_active)
        if cert_count!=cert_cursor or len(cert_active)>=self.cert_page_entries:
            raise ValueError("certification prefix cardinality")
        if s["status"]=="running":
            if expected!="running" or cert_cursor or cert_pages or cert_active or s.get("final_status") is not None:
                raise ValueError("running certification state")
        elif s["status"]=="certifying":
            if expected=="running" or s.get("final_status")!=expected or pending is not None:
                raise ValueError("certifying search state")
            self._verify_cert_prefix(s,guard)
        else:
            if s["status"]!=expected or cert_cursor!=n or cert_active or s.get("final_status") is not None:
                raise ValueError("terminal certification state")
            key=digest(encode(cp))
            if key not in self._terminal_verifying:
                self.terminal_certificate(cp,guard)
        if pending is not None:
            if not self.physical or expected!="running":raise ValueError("unexpected pending association")
            u,v=self.pair(n)
            if pending.get("phase")=="factors":
                if not isinstance(pending.get("state"),dict):raise ValueError("missing factor cursor")
                self._validate_factor_state(u,v,pending["state"],guard)
                return s
            w=pending.get("factors")
            self._validate_physical_factors(u,v,w,guard)
            if w.get("association")!="shared_retained_code":
                raise ValueError("pending association mode")
            if pending["page"] is not None:
                page=unseal(pending["page"])
                expected=digest(encode([self.identity,"shared_page_v1",w]))
                if page.get("identity")!=expected or type(page.get("cursor")) is not int or type(page.get("total")) is not int or not 0<=page["cursor"]<=page["total"]:
                    raise ValueError("pending association cursor mismatch")
                self.shared_page(w,pending["page"],guard,units=1,_validate_only=True)
        return s
    def batch(self,cp,guard,units=1):
        if type(units) is not int or units<1:raise ValueError("units")
        guard();s=deepcopy(self.validate(cp,guard))
        if s["status"]=="certifying":
            accepted=s["accepted"]
            for _ in range(units):
                if s["cert_cursor"]>=s["cursor"]:break
                guard();row=self._certify_pair(s["cert_cursor"],accepted,guard)
                s["cert_active"].append(row);s["cert_cursor"]+=1
                if len(s["cert_active"])>=self.cert_page_entries:
                    self._flush_certification_page(s)
            if s["cert_cursor"]==s["cursor"]:
                self._flush_certification_page(s)
                s["status"]=s["final_status"];s["final_status"]=None
                guard();out=seal(s)
                self.terminal_certificate(out,guard)
                guard();return out,True
            guard();return seal(s),False
        if s["status"]!="running":return cp,True
        for _ in range(units):
            if s["cursor"]>=min(self.total,self.limit):break
            guard();i=s["cursor"];u,v=self.pair(i)
            if gcd(abs(u),abs(v)) not in self.scales:s["divisibility"]+=1
            elif abs(u)*self.P+abs(v)*self.R<self.minspan:s["span"]+=1
            else:
                if self.physical:
                    p=s["pending"]
                    if p is None or p.get("phase")=="factors":
                        state,w,done=self.factor_page(u,v,None if p is None else p["state"],guard,units=1)
                        if not done:
                            s["pending"]=dict(phase="factors",state=state)
                            continue
                        s["pending"]=None
                        if w is not None and self.shared:
                            w["association"]="shared_retained_code"
                            s["pending"]=dict(factors=w,page=None)
                            continue
                    else:
                        w=p["factors"]
                        page,branches,done=self.shared_page(w,p["page"],guard,units=1)
                        if not branches and not done:
                            p["page"]=page
                            continue
                        s["pending"]=None
                        if not branches:w=None
                else:
                    w=self.physical_alternatives(u,v,guard) if self.physical else self.fit(u,v,guard)
                if w is None:s["geometry"]+=1
                else:s["accepted"].append([i,w])
            s["cursor"]+=1
        n=s["cursor"]
        if n==self.total:s["final_status"]="exhaustive_in_box" if s["accepted"] else "impossible_in_box";s["status"]="certifying"
        elif n==self.limit:s["final_status"]="truncated";s["status"]="certifying"
        guard();return seal(s),s["status"] not in ("running","certifying")

    def result(self,cp):
        s=deepcopy(self.validate(cp))
        if self.physical and self.factor_store is not None:
            for item in s["accepted"]:
                item[1]=self._materialize_factor_witness(item[1],lambda:None)
        return s
