"""Shared factor scoring for periodic and substitution keys.
All scores are additive log-potentials, not correctness probabilities.
Exact search bounded in table evaluations AND tree nodes. Local search has a
fixed move budget and retains the best visited keys, never claims exhaustion.
"""
from collections import defaultdict,Counter
from itertools import product
import math,random

class Factors:
    def __init__(self,domains,terms,injective=False):
        self.domains=tuple(tuple(d) for d in domains)
        if not self.domains or any(not d or len(set(d))!=len(d) for d in self.domains):
            raise ValueError("empty or duplicate domain")
        self.terms=list(terms); self.injective=injective
        self.incidence=[[] for _ in domains]
        for j,(scope,fn) in enumerate(self.terms):
            if tuple(sorted(set(scope)))!=scope or any(i<0 or i>=len(domains) for i in scope):
                raise ValueError("invalid scope")
            for i in scope: self.incidence[i].append(j)
    def value(self,j,key):
        scope,fn=self.terms[j]
        v=fn(tuple(key[i] for i in scope))
        if not math.isfinite(v): raise ValueError("nonfinite factor")
        return v
    def valid(self,key):
        return len(key)==len(self.domains) and all(x in d for x,d in zip(key,self.domains)) and (
            not self.injective or len(set(key))==len(key))
    def score(self,key):
        if not self.valid(key): raise ValueError("invalid key")
        return math.fsum(self.value(j,key) for j in range(len(self.terms)))
    def exact(self,top=5,table_limit=10000,node_limit=10000):
        if min(top,table_limit,node_limit)<1: raise ValueError("invalid limits")
        order=sorted(range(len(self.domains)),key=lambda i:(len(self.domains[i]),-len(self.incidence[i]),i))
        rank={v:i for i,v in enumerate(order)}
        prefixes=[]; tables=0
        # Max marginal of each factor for every assignment prefix. Admissible
        # even when different factors' maximizing extensions are inconsistent.
        for scope,fn in self.terms:
            positions=sorted(range(len(scope)),key=lambda j:rank[scope[j]])
            axes=[scope[j] for j in positions]; maxima={}
            for vals in product(*(self.domains[i] for i in scope)):
                if tables>=table_limit:
                    return {"status":"truncated","reason":"table_limit","keys":[],"table_evals":tables,"nodes":0}
                tables+=1;v=fn(vals)
                if not math.isfinite(v): raise ValueError("nonfinite factor")
                ordered=tuple(vals[j] for j in positions)
                for n in range(len(ordered)+1):
                    p=ordered[:n];maxima[p]=max(maxima.get(p,-math.inf),v)
            prefixes.append((axes,maxima))
        best=[];nodes=pruned=leaves=0;stopped=False;key=[None]*len(order)
        def walk(depth,used):
            nonlocal nodes,pruned,leaves,stopped
            if nodes>=node_limit: stopped=True;return
            nodes+=1
            ub=math.fsum(t[tuple(key[i] for i in axes if rank[i]<depth)] for axes,t in prefixes)
            # Strict bound preserves deterministic tie ordering.
            if len(best)>=top and ub<best[-1][0]-1e-10*max(1,abs(ub)):
                pruned+=1;return
            if depth==len(order):
                leaves+=1;best.append((ub,tuple(key)));best.sort(key=lambda t:(-t[0],t[1]));del best[top:];return
            i=order[depth]
            for v in self.domains[i]:
                if self.injective and v in used:continue
                key[i]=v
                walk(depth+1,used|{v} if self.injective else used)
                if stopped:return
        walk(0,set())
        return {"status":"truncated" if stopped else ("exhaustive" if best else "impossible"),
                "reason":"node_limit" if stopped else None,"keys":best,
                "table_evals":tables,"nodes":nodes,"pruned":pruned,"leaves":leaves}
    def local(self,initial,moves=1000,seed=25,start=3.,end=.1,top=5):
        if not self.valid(initial) or moves<1 or top<1 or min(start,end)<=0:
            raise ValueError("invalid local configuration")
        rng=random.Random(seed); key=list(initial)
        vals=[self.value(j,key) for j in range(len(self.terms))]
        best={tuple(key):math.fsum(vals)}; evaluations=len(vals);accepted=0;attempts=0
        for t in range(moves):
            i=rng.randrange(len(key));v=rng.choice(self.domains[i])
            if v==key[i]:continue
            changes={i:v}
            if self.injective and v in key:
                j=key.index(v)
                if key[i] not in self.domains[j]:continue
                changes[j]=key[i]
            attempts+=1
            affected=sorted(set(j for i in changes for j in self.incidence[i]))
            old={i:key[i] for i in changes}
            for i,v in changes.items():key[i]=v
            updates={j:self.value(j,key) for j in affected};evaluations+=len(updates)
            delta=math.fsum(updates[j]-vals[j] for j in affected)
            temp=start*(end/start)**(t/max(1,moves-1))
            if delta>=0 or rng.random()<math.exp(delta/temp):
                accepted+=1
                for j,v in updates.items():vals[j]=v
                s=math.fsum(vals);best[tuple(key)]=s
                if len(best)>top:
                    worst=min(best,key=lambda k:(best[k],tuple(-v for v in k)))
                    del best[worst]
            else:
                for i,v in old.items():key[i]=v
        return {"status":"heuristic","keys":sorted(((s,k) for k,s in best.items()),key=lambda t:(-t[0],t[1])),
                "attempts":attempts,"accepted":accepted,"factor_evals":evaluations,
                "full_rescore_evals":len(self.terms)*(attempts+1)}

    def beam(self,width=32,node_limit=10000,top=5):
        """Bounded prefix beam for nonpositive log-potentials.
        No dense factor table; evaluate a factor when its final variable is
        assigned. Any dropped prefix makes the result explicitly truncated.
        """
        if min(width,node_limit,top)<1:raise ValueError("invalid limits")
        order=sorted(range(len(self.domains)),key=lambda i:(len(self.domains[i]),-len(self.incidence[i]),i))
        rank={v:i for i,v in enumerate(order)}
        ending=[[] for _ in order];base=0.
        for j,(scope,fn) in enumerate(self.terms):
            if scope:ending[max(rank[i] for i in scope)].append(j)
            else:
                v=fn(())
                if not math.isfinite(v) or v>0:raise ValueError("beam needs nonpositive factors")
                base+=v
        states=[(base,())];nodes=evaluations=0;dropped=0
        for depth,i in enumerate(order):
            new=[]
            for value,prefix in states:
                for v in self.domains[i]:
                    if self.injective and v in prefix:continue
                    if nodes>=node_limit:
                        return {"status":"truncated","reason":"node_limit","keys":[],"nodes":nodes,"factor_evals":evaluations,"dropped":dropped}
                    nodes+=1;p=prefix+(v,);key=[None]*len(order)
                    for j,x in enumerate(p):key[order[j]]=x
                    vals=[self.value(j,key) for j in ending[depth]]
                    if any(x>0 for x in vals):raise ValueError("beam needs nonpositive factors")
                    evaluations+=len(vals);new.append((value+math.fsum(vals),p))
            new.sort(key=lambda t:(-t[0],t[1]))
            dropped+=max(0,len(new)-width);states=new[:width]
            if not states:break
        keys=[]
        for _,p in states:
            if len(p)!=len(order):continue
            k=tuple(p[rank[i]] for i in range(len(order)))
            keys.append((self.score(k),k));evaluations+=len(self.terms)
        keys.sort(key=lambda t:(-t[0],t[1]))
        return {"status":"truncated" if dropped else ("exhaustive" if keys else "impossible"),
                "reason":"beam_width" if dropped else None,"keys":keys[:top],
                "nodes":nodes,"factor_evals":evaluations,"dropped":dropped}

def language_factors(messages,domains,alphabet,step,mode="periodic",order=4,injective=False):
    """Compile repeated conditional windows once; reset at each message.
    messages: lists of cipher indices for periodic, variable IDs for substitution.
    step receives a tuple of decoded letters (up to order), including current.
    For substitutions, domains are indices into alphabet, not necessarily injective.
    """
    if mode not in ("periodic","substitution") or order<1 or not alphabet or len(set(alphabet))!=len(alphabet):
        raise ValueError("invalid model")
    n=len(domains);L=len(alphabet);windows=Counter()
    for seq in messages:
        seq=list(seq)
        if any(not isinstance(x,int) or not 0<=x<(L if mode=="periodic" else n) for x in seq):
            raise ValueError("symbol outside domain")
        for i in range(len(seq)):
            j=max(0,i-order+1)
            signature=tuple((p%n,seq[p]) if mode=="periodic" else (seq[p],0) for p in range(j,i+1))
            windows[signature]+=1
    terms=[]
    for signature,count in sorted(windows.items()):
        scope=tuple(sorted({i for i,x in signature})); offsets={v:j for j,v in enumerate(scope)}
        def score(vals,signature=signature,count=count,offsets=offsets):
            letters=tuple(alphabet[(x-vals[offsets[i]])%L] if mode=="periodic" else alphabet[vals[offsets[i]]] for i,x in signature)
            return count*step(letters)
        terms.append((scope,score))
    if any(not isinstance(v,int) or not 0<=v<L for d in domains for v in d):raise ValueError("invalid key value")
    return Factors(domains,terms,injective)

def minimal_period(key):
    return next(tuple(key[:p]) for p in range(1,len(key)+1) if len(key)%p==0 and all(x==key[i%p] for i,x in enumerate(key)))
