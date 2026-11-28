"""MIX25 follow-up: bounded cache, incremental count penalties, periodic
equivalence classes. Historical MIX25 files remain immutable.
"""
from collections import Counter, OrderedDict
from itertools import product
import math, random
from chatgpt_mix25_factor import Factors, language_factors, minimal_period
from chatgpt_mix25_scope import Scope, canon
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_engine import require_case
from chatgpt_mix25b_exact import exact as sparse_exact

class StrictScope(Scope):
    """Also quarantine exact copies of archived ciphertext under other IDs.
    Does not identify paraphrases or prove family identity."""
    def __init__(self,archive):
        super().__init__(archive)
        self.ciphers=frozenset(canon(r[f]) for r in archive["catalogue"]+archive["metadata"]
                              for f in ("chiffre","cipher") if isinstance(r.get(f),str) and canon(r[f]))
    def blocked(self,row):
        if super().blocked(row):return True
        c=[row.get("cipher"),row.get("chiffre")]
        if isinstance(row.get("tokens"),(tuple,list)) and all(isinstance(t,str) for t in row["tokens"]):
            c.append("".join(row["tokens"]))
        return any(isinstance(v,str) and canon(v) in self.ciphers for v in c)

class CachedFactors(Factors):
    """Same objective and move generator as MIX25. Only actual underlying
    function evaluations are reduced; bounded cache, no persistent state."""
    def __init__(self,base,capacity=1024):
        if not isinstance(capacity,int) or capacity<0:raise ValueError("invalid capacity")
        super().__init__(base.domains,base.terms,base.injective)
        self.capacity=capacity;self.cache=OrderedDict();self.calls=0;self.misses=0;self.evictions=0
    def value(self,j,key):
        scope,fn=self.terms[j];k=(j,tuple(key[i] for i in scope));self.calls+=1
        if k in self.cache:
            self.cache.move_to_end(k);return self.cache[k]
        v=super().value(j,key);self.misses+=1
        if self.capacity:
            self.cache[k]=v
            if len(self.cache)>self.capacity:self.cache.popitem(last=False);self.evictions+=1
        return v
    def stats(self):
        return {"requests":self.calls,"actual_factor_calls":self.misses,"hits":self.calls-self.misses,
                "evictions":self.evictions,"cache_entries":len(self.cache),"capacity":self.capacity}

class Counts:
    """Incremental N*KL and key collision penalty. Changes are reversible.
    Cipher-symbol frequencies are fixed on train; no holdout used."""
    def __init__(self,key,frequencies,prior,kl=1.25,pair=.65):
        if len(key)!=len(frequencies) or not key or not prior or any(
            not isinstance(n,int) or n<0 for n in frequencies):
            raise ValueError("bad frequency vector")
        if not all(math.isfinite(x) and x>0 for x in prior) or not math.isclose(sum(prior),1,abs_tol=1e-10):
            raise ValueError("invalid prior")
        if not all(math.isfinite(x) and x>=0 for x in (kl,pair)):raise ValueError("bad weights")
        if any(not isinstance(x,int) or not 0<=x<len(prior) for x in key):raise ValueError("bad key")
        self.key=list(key);self.freq=tuple(frequencies);self.prior=tuple(prior);self.n=sum(frequencies)
        if not self.n:raise ValueError("empty train")
        self.kl=kl;self.pair=pair;self.hist=Counter();self.mult=Counter();self.cells=0
        for x,n in zip(key,frequencies):self.hist[x]+=n;self.mult[x]+=1
    def cell(self,x,h,m):
        self.cells+=1
        return -(self.kl*h*math.log(h/(self.n*self.prior[x])) if h else 0.)-self.pair*m*(m-1)/2
    def full(self):
        return math.fsum(self.cell(x,self.hist[x],self.mult[x]) for x in range(len(self.prior)))
    def propose(self,changes):
        if any(not isinstance(i,int) or not 0<=i<len(self.key) or not isinstance(v,int) or not 0<=v<len(self.prior) for i,v in changes.items()):
            raise ValueError("bad move")
        dh=Counter();dm=Counter()
        for i,v in changes.items():
            old=self.key[i];dh[old]-=self.freq[i];dh[v]+=self.freq[i];dm[old]-=1;dm[v]+=1
        touched=sorted(x for x in dh.keys()|dm.keys() if dh[x] or dm[x])
        delta=math.fsum(self.cell(x,self.hist[x]+dh[x],self.mult[x]+dm[x])-self.cell(x,self.hist[x],self.mult[x]) for x in touched)
        return delta,dh,dm
    def commit(self,changes,dh,dm):
        self.hist.update(dh);self.mult.update(dm)
        for i,v in changes.items():self.key[i]=v

def anneal(base,initial,frequencies,prior,*,moves=120,seed=2502,start=3.,end=.1,top=5,kl=1.25,pair=.65,capacity=1024):
    """Bounded local optimizer with optional count penalties and cache.
    Exact full score for retained candidates; heuristic, not exhaustive.
    Uses same proposal and acceptance sequence as MIX25 when penalties zero
    (up to floating point near-ties)."""
    if not base.valid(initial) or min(moves,top)<1 or not all(math.isfinite(x) and x>0 for x in (start,end)):
        raise ValueError("invalid configuration")
    model=CachedFactors(base,capacity);rng=random.Random(seed);key=list(initial)
    cnt=Counts(key,frequencies,prior,kl,pair);pen=cnt.full()
    vals=[model.value(j,key) for j in range(len(model.terms))]
    best={tuple(key):math.fsum(vals)+pen};attempts=accepted=0
    for t in range(moves):
        i=rng.randrange(len(key));v=rng.choice(model.domains[i])
        if v==key[i]:continue
        changes={i:v}
        if model.injective and v in key:
            j=key.index(v)
            if key[i] not in model.domains[j]:continue
            changes[j]=key[i]
        attempts+=1
        delta_p,dh,dm=cnt.propose(changes)
        affected=sorted({j for i in changes for j in model.incidence[i]})
        old={i:key[i] for i in changes}
        for i,v in changes.items():key[i]=v
        new={j:model.value(j,key) for j in affected}
        delta=math.fsum(new[j]-vals[j] for j in affected)+delta_p
        temp=start*(end/start)**(t/max(1,moves-1))
        if delta>=0 or rng.random()<math.exp(delta/temp):
            accepted+=1;cnt.commit(changes,dh,dm)
            for j,v in new.items():vals[j]=v
            # Re-anchor penalties exactly on acceptance to avoid cumulative drift.
            pen=cnt.full();score=math.fsum(vals)+pen;best[tuple(key)]=score
            if len(best)>top:
                worst=min(best,key=lambda k:(best[k],tuple(-v for v in k)));del best[worst]
        else:
            for i,v in old.items():key[i]=v
    return {"status":"heuristic","keys":sorted(((s,k) for k,s in best.items()),key=lambda z:(-z[0],z[1])),
            "attempts":attempts,"accepted":accepted,"count_cell_calls":cnt.cells,
            "cache":model.stats(),"final_key":tuple(key)}

def periodic_classes(scope,train,test,docs,alphabet,domains,*,top=5,table_limit=3000,node_limit=500,prediction_limit=32):
    """Exact top-k *training projection classes*, not arbitrary completions.
    With reset-at-message periodic shifts, only a prefix of key slots is
    observed if all training messages are shorter than the period.
    Unobserved slots are left symbolic; holdout projections never select keys.
    """
    if not isinstance(scope,StrictScope):raise ValueError("strict generalist scope required")
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet) or not domains or prediction_limit<1:
        raise ValueError("invalid periodic model")
    domains=tuple(tuple(d) for d in domains)
    if any(not d or len(set(d))!=len(d) or any(not isinstance(x,int) or not 0<=x<len(alphabet) for x in d) for d in domains):
        raise ValueError("invalid domains")
    def seq(row):
        s=canon(row["cipher"])
        if not s or any(c not in alphabet for c in s):raise ValueError("mixed or empty cipher")
        return [alphabet.index(c) for c in s]
    tr=[seq(r) for r in train];te=[seq(r) for r in test];p=len(domains)
    active=min(p,max(map(len,tr)))
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(tr,domains[:active],alphabet,lm.step,order=3)
    out=sparse_exact(model,top=top,table_limit=table_limit,node_limit=node_limit)
    # Different active keys always produce distinct train projections.
    def decode(s,k):
        return "".join(alphabet[(v-k[i%p])%len(alphabet)] if k[i%p] is not None else "?" for i,v in enumerate(s))
    classes=[]
    visible=min(p,max(map(len,te),default=0))
    unknown=range(active,max(active,visible))
    n_predictions=math.prod(len(domains[i]) for i in unknown)
    for score,active_key in out["keys"]:
        symbolic=active_key+(None,)*(p-active)
        predictions=[]
        if n_predictions<=prediction_limit:
            for vals in product(*(domains[i] for i in unknown)):
                k=list(symbolic)
                for i,v in zip(unknown,vals):k[i]=v
                predictions.append({"test": [decode(s,k) for s in te],
                                    "visible_extension":list(vals)})
        classes.append({"score":score,"active_key":list(active_key),
                        "key_domains":[list(d) for d in domains[active:]],
                        "full_key_count":math.prod(map(len,domains[active:])),
                        "train":[decode(s,symbolic) for s in tr],
                        "test_symbolic":[decode(s,symbolic) for s in te],
                        "distinct_test_count":n_predictions,"test_predictions":predictions,
                        "test_predictions_status":"exhaustive" if n_predictions<=prediction_limit else "symbolic_only"})
    return {"search":{k:v for k,v in out.items() if k!="keys"},"classes":classes,"active_slots":active,"period":p,
            "limits":"Exact top-k classes only if search exhaustive. Symbolic slots are not inferred. No plaintext test used."}

def fit_tokens(scope,train,test,docs,alphabet,*,allowed=None,anchors=None,injective=True,
               method="exact",initial=None,top=5,**budget):
    """Scope-checked entry point for prespecified tokenization and domains.
    Exact objective = conditional LM; count-penalty objective uses annealing,
    not comparable to the exact unpenalized score. Unknown test tokens remain ?.
    """
    if not isinstance(scope,StrictScope):raise ValueError("strict generalist scope required")
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet):raise ValueError("invalid alphabet")
    if any(not isinstance(r.get("tokens"),(list,tuple)) or not r["tokens"] or
           any(not isinstance(x,str) or not x for x in r["tokens"]) for r in train+test):
        raise ValueError("invalid tokens")
    symbols=sorted({x for r in train for x in r["tokens"]});ix={x:i for i,x in enumerate(symbols)}
    allowed=allowed or {};anchors=anchors or {}
    if not (set(allowed)|set(anchors))<=set(symbols):raise ValueError("domain outside train")
    domains=[]
    for x in symbols:
        values=set(allowed.get(x,alphabet))
        if x in anchors:values&={anchors[x]}
        if not values or not values<=set(alphabet):raise ValueError("empty or invalid domain")
        domains.append([alphabet.index(c) for c in alphabet if c in values])
    seqs=[[ix[x] for x in r["tokens"]] for r in train]
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(seqs,domains,alphabet,lm.step,mode="substitution",order=3,injective=injective)
    if method=="exact":
        out=sparse_exact(model,top=top,**budget);objective="conditional LM"
    elif method=="beam":
        out=model.beam(top=top,**budget);objective="conditional LM"
    elif method=="anneal":
        if initial is None or set(initial)!=set(symbols):raise ValueError("initial key required")
        counts=Counter(x for s in seqs for x in s)
        out=anneal(model,[alphabet.index(initial[x]) for x in symbols],
                   [counts[i] for i in range(len(symbols))],[lm.probability(c) for c in alphabet],
                   top=top,**budget);objective="conditional LM minus configured KL/collision penalties"
    else:raise ValueError("invalid search method")
    keys=[]
    for score,k in out["keys"]:
        mapping={x:alphabet[v] for x,v in zip(symbols,k)}
        def decode(rows):
            return [{"image":r["image"],"literal":"".join(mapping.get(x,"?") for x in r["tokens"]),
                     "n":len(r["tokens"]),"covered":sum(x in mapping for x in r["tokens"])} for r in rows]
        keys.append({"mapping":mapping,"score":score,"train":decode(train),"test":decode(test)})
    return {"objective":objective,"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,
            "training_ids":lm.ids,"limits":"No heldout plaintext used; exact top-k only for declared domains; no automatic mechanism selection."}
