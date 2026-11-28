"""Scope-checked generalist gateway, small deterministic jobs only by default.
Real large batches require a verified renewed battery measurement and separate
checkpoint orchestration; this module is a library, not an unattended launcher.
"""
import math
from chatgpt_mix25_scope import canon
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_factor import Factors,language_factors,minimal_period
from chatgpt_mix25_words import solve as solve_words

def require_case(scope,train,test,docs):
    rows=train+test
    if not train or any(not r.get("image") or scope.blocked(r) for r in rows):
        raise ValueError("missing or excluded case ID")
    ids={r["image"] for r in rows}
    if ids & {r["image"] for r in docs}:raise ValueError("target in language data")
    if {r["image"] for r in train}&{r["image"] for r in test}:
        raise ValueError("train/test image overlap")
    return ids

def fit_periodic(scope,train,test,docs,alphabet,domains,method="exact",top=5,**budget):
    ids=require_case(scope,train,test,docs)
    if len(set(alphabet))!=len(alphabet) or not alphabet:raise ValueError("bad alphabet")
    def sequence(r):
        s=canon(r["cipher"])
        if not s or any(c not in alphabet for c in s):raise ValueError("not a pure alphabetic cipher")
        return [alphabet.index(c) for c in s]
    tr=[sequence(r) for r in train];te=[sequence(r) for r in test]
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(tr,domains,alphabet,lm.step,order=3)
    if method=="exact":out=model.exact(top=top,**budget)
    elif method=="beam":out=model.beam(top=top,**budget)
    elif method=="local":out=model.local(top=top,**budget)
    else:raise ValueError("unknown search method")
    def decode(s,k):
        return "".join(alphabet[(x-k[i%len(k)])%len(alphabet)] for i,x in enumerate(s))
    classes={}
    keys=[]
    for score,k in out["keys"]:
        a=tuple(decode(s,k) for s in tr);b=tuple(decode(s,k) for s in te)
        keys.append({"key":k,"minimal_period":minimal_period(k),"score":score,
                     "train":a,"test":b})
        classes.setdefault(a,{}).setdefault(b,[]).append(k)
    return {"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,
        "train_equivalence":[{"train":a,"holdout_predictions":[{"test":b,"keys":ks} for b,ks in variants.items()]}
                             for a,variants in classes.items()],
        "training_ids":lm.ids,"test_ids":[r["image"] for r in test],
        "limits":"Top-k retained keys only; exhaustion means exact top-k in declared domains, not all equivalent keys. No holdout plaintext used."}

def rank_frozen(scope,target,docs_by_language,keys,unknown_penalty=8.):
    """Same fixed denominator across languages and keys. No fitting of keys.
    Raw conditional likelihood is diagnostic: different small corpora may
    have unequal calibration. Do not interpret as language posterior.
    """
    if scope.blocked(target) or not target.get("image"):raise ValueError("excluded target")
    raw=canon(target["cipher"])
    if not raw:raise ValueError("empty cipher")
    results=[]
    for lang,docs in sorted(docs_by_language.items()):
        model=HistoricalLM(docs,scope,excluded_ids=[target["image"]],order=3)
        for name,key in sorted(keys.items()):
            p="".join(key.get(c.lower(),"?").upper() for c in raw)
            if len(p)!=len(raw):raise ValueError("not a single-letter key")
            value=0.;ctx=""
            for c in p:
                if c=="?":value-=unknown_penalty;ctx=""
                else:
                    value+=model.step(ctx+c);ctx=(ctx+c)[-2:]
            results.append({"language":lang,"key":name,"mean_score":value/len(raw),
                            "covered":len(p)-p.count("?"),"n":len(raw),"literal":p})
    return sorted(results,key=lambda r:(-r["mean_score"],r["language"],r["key"]))

def fit_substitution(scope,train,test,docs,alphabet,anchors=None,injective=True,
                     method="exact",top=5,pair_penalty=0.,allowed=None,**budget):
    """Token-level substitution/homophony; unknown test tokens stay unknown.
    Explicit pre-segmentation. Domain restrictions and anchors apply to train
    only, and the same frozen mapping is projected onto heldout tokens.
    """
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet) or not math.isfinite(pair_penalty) or pair_penalty<0:
        raise ValueError("invalid alphabet/penalty")
    symbols=sorted({x for r in train for x in r["tokens"]})
    if not symbols or any(not isinstance(x,str) or not x for x in symbols):raise ValueError("invalid tokens")
    anchors=anchors or {};allowed=allowed or {}
    if not (set(anchors)|set(allowed))<=set(symbols):raise ValueError("anchor outside train")
    domains=[]
    for x in symbols:
        vals=set(allowed.get(x,alphabet))
        if x in anchors:vals&={anchors[x]}
        if not vals or not vals<=set(alphabet):raise ValueError("invalid symbol domain")
        domains.append([alphabet.index(c) for c in alphabet if c in vals])
    if injective and len(symbols)>len(alphabet):
        return {"search":{"status":"impossible","reason":"alphabet_capacity"},"keys":[]}
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    ix={x:i for i,x in enumerate(symbols)}
    model=language_factors([[ix[x] for x in r["tokens"]] for r in train],
                           domains,alphabet,lm.step,mode="substitution",order=3,injective=injective)
    if not injective and pair_penalty:
        terms=model.terms+[((i,j),lambda v:-pair_penalty*int(v[0]==v[1]))
                           for i in range(len(symbols)) for j in range(i+1,len(symbols))]
        model=Factors(domains,terms,False)
    if method=="exact":out=model.exact(top=top,**budget)
    elif method=="beam":out=model.beam(top=top,**budget)
    elif method=="local":out=model.local(top=top,**budget)
    else:raise ValueError("unknown search method")
    keys=[]
    for score,k in out["keys"]:
        mapping={x:alphabet[v] for x,v in zip(symbols,k)}
        def projections(rows):
            return [{"image":r["image"],"literal":"".join(mapping.get(x,"?") for x in r["tokens"]),
                     "n":len(r["tokens"]),"covered":sum(x in mapping for x in r["tokens"])} for r in rows]
        keys.append({"mapping":mapping,"score":score,"train":projections(train),"test":projections(test)})
    return {"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,"training_ids":lm.ids,
            "symbols":symbols,"limits":"Retained keys only; no holdout plaintext used. Unknowns not assigned."}
