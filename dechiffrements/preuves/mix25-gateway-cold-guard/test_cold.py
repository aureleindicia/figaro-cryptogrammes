import json,sys,tempfile
from pathlib import Path
from thermal.scheduler import Scheduler,Paused,read_json
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25d_lm import Compiler
from chatgpt_mix25d_store import Blocks,CompactExact,unseal,seal,encode,digest
from chatgpt_mix25e_fusion import Fusion
from chatgpt_mix25f_pages import Pages,PagedFusion
from chatgpt_mix25e_gateway import GuardedExact
from chatgpt_mix25f_gateway import PagedExact
from chatgpt_mix25i_gateway import PagedExact3
from chatgpt_mix25c_resume import ResumableExact
from chatgpt_mix25_factor import language_factors
from chatgpt_mix25_lm import HistoricalLM
from itertools import permutations
mode=sys.argv[1]
# Entirely invented exclusion IDs; no historical VTA texts or codes.
scope=StrictScope(dict(image_ids=["synthetic-exclusion-"+str(i) for i in range(19)],metadata=[{} for _ in range(19)],catalogue=[{} for _ in range(19)]))
docs=[dict(image="synthetic-doc-a",texte_clair="ABABAC"),dict(image="synthetic-doc-b",texte_clair="ACBA")]
mid="a"*64
noop=lambda:None
def solver(lm):
    return ResumableExact(language_factors([[0,1,0,2]],[[0],[1,2],[1,2]],"ABC",lm.step,mode="substitution",order=3,injective=True),top=2,table_limit=100,node_limit=100)
def run(root,job,make,call):
    clock=[max(100.,read_json(root/'scheduler-state.json',{}).get('last_end') or 0.)]
    def sensor():
        clock[0]+=.000001
        return dict(temperature=33.,percentage=80,monotonic=clock[0])
    sched=Scheduler(root,sensor,clock=lambda:clock[0])
    for j in range(500):
        clock[0]+=21
        w=make()
        try:r=call(w,sched,job)
        except RuntimeError as e:
            if mode=="original" and "no batch guard" in str(e):
                return {"failure":"no batch guard","batch":j+1},None
            raise
        if r["status"]=="finished":
            cp=read_json(root/(job+".checkpoint.json"),None)["checkpoint"]
            clock[0]+=21
            assert call(make(),sched,job)["status"]=="finished"
            return {"batches":r["batches"]},cp
    raise AssertionError("batch cap")
with tempfile.TemporaryDirectory() as td:
    root=Path(td);store=Blocks(root)
    def compiler():return Compiler(scope,docs,store,alphabet="ABC",order=3)
    cr,cp=run(root,"compiler",compiler,lambda w,s,j:w.scheduled_batch(s,j,mid,2))
    assert cp is not None
    c=compiler()
    fr,fp=run(root,"fusion",lambda:Fusion(c,cp),lambda w,s,j:w.scheduled_batch(s,j,mid))
    assert fp is not None
    pages=Pages(store,page_bytes=128,page_entries=3)
    pr,pp=run(root,"pagedfusion",lambda:PagedFusion(c,cp,pages),lambda w,s,j:w.scheduled_batch(s,j,mid))
    assert pp is not None
    ref=HistoricalLM(docs,scope,alphabet="ABC",order=3)
    def cbuild():return solver(ref)
    def dbuild():return CompactExact(solver(c.materialize(cp,noop)),store)
    def ebuild():
        lm=Fusion(c,cp).model(fp,noop,4)
        return GuardedExact(CompactExact(solver(lm),store),lm)
    def fbuild():
        lm=PagedFusion(c,cp,pages).model(pp,noop,256)
        return PagedExact(solver(lm),pages,lm,256)
    def ibuild():
        lm=PagedFusion(c,cp,pages).model(pp,noop,256)
        return PagedExact3(solver(lm),pages,lm,256,mid,"legacy")
    result={"compiler":cr,"fusion":fr,"pagedfusion":pr}
    # Independent exhaustive enumeration of the two allowed injective keys.
    import math
    oracle=[]
    for a,b in permutations((1,2)):
        key=(0,a,b);m=solver(ref).model
        score=math.fsum(fn(tuple(key[i] for i in axes)) for axes,fn in m.terms)
        oracle.append([score,list(key)])
    oracle.sort(key=lambda t:(-t[0],t[1]))
    for job,make in (("c",cbuild),("d",dbuild),("e",ebuild),("f",fbuild),("i",ibuild)):
        r,x=run(root,job,make,lambda w,s,j:w.scheduled_batch(s,j,mid,2))
        result[job]=r
        if x is None:
            if mode=="corrected":raise AssertionError(job)
            continue
        w=make();rr=w.result(x);assert rr["status"]=="exhaustive"
        assert json.loads(encode(rr["keys"]))==oracle,(job,rr["keys"],oracle)
        # Re-sealed false terminal, not merely broken JSON.
        if job=="c":
            bad=dict(x);bad["nodes"]+=1
        else:
            body=unseal(x);body["state"]["nodes"]+=1;bad=seal(body)
        try:w.terminal_certificate(bad,noop)
        except (ValueError,RuntimeError):pass
        else:raise AssertionError("false terminal accepted "+job)
    # Cached final Fusion proof cannot conceal later corruption.
    f=Fusion(c,cp);assert f.terminal_certificate(fp,noop)
    h=next(iter(unseal(fp)["final"].values()));path=store.path(h);raw=path.read_bytes()
    path.write_bytes(raw+b" ")
    try:f.terminal_certificate(fp,noop)
    except ValueError:result["warm_fusion_corruption"]="rejected"
    else:result["warm_fusion_corruption"]="accepted"
    finally:path.write_bytes(raw)
    if mode=="corrected":
        assert all("batches" in result[j] for j in ("c","d","e","f","i"))
        assert result["warm_fusion_corruption"]=="rejected"
    print("GATEWAY_RESULT",json.dumps(result,sort_keys=True),flush=True)
