"""Scheduler/codec-3 end-to-end integration on synthetic data; no live sensor."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"thermal-scheduler-v5"))
from scheduler import Scheduler,Paused,read_json,atomic_json
from chatgpt_mix25l_uv import EnumeratedUV
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25d_store import Blocks,unseal
from test_mix25l_uv import global_oracle

def main():
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],
             "metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    points=[(0,0),(1,0),(0,1),(3,0),(2,1)]
    total_batches=total_solutions=0
    for groups,miss,budget in [
        ([[10,12,13,10],[10,12,13]],0,100),
        ([[10,12,13],[10,14,15]],0,100),
        ([[10,12,13,16],[10,12,13,19]],1,100),
        ([[10,12,13],[10,12,13]],0,3),
    ]:
        rows=[{"image":f"synthetic-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
        with TemporaryDirectory() as d:
            root=Path(d);store=root/"blocks";store.mkdir()
            now=[100.];temp=[37.5];samples=[0];hot_after=[None]
            def clock():return now[0]
            def sensor():
                samples[0]+=1;now[0]+=1e-8
                t=40.0 if hot_after[0] is not None and samples[0]>=hot_after[0] else temp[0]
                return {"temperature":t,"monotonic":now[0],"percentage":72}
            def new():
                return EnumeratedUV(scope,rows,points,bound=3,miss=miss,pair_limit=budget,
                                    physical=True,shared=True,factor_store=Blocks(store,max_bytes=1024))
            def run():
                return new().scheduled_batch(Scheduler(root,sensor,clock=clock),"codec3",units=32)
            def blocked(f):
                try:f()
                except Paused:return
                raise AssertionError("unexpected batch authorization")
            cp=root/"codec3.checkpoint.json";state=root/"scheduler-state.json"
            (root/"PAUSE").touch();blocked(run);assert not cp.exists()
            (root/"PAUSE").unlink()
            first=run();assert first["state"]=="pending"
            prior=cp.read_bytes();assert read_json(state,None)["job_state"]=="pending"
            blocked(run);assert cp.read_bytes()==prior
            now[0]+=21
            hot_after[0]=samples[0]+2
            blocked(run);assert cp.read_bytes()==prior
            assert read_json(state,None)["job_state"]=="error"
            hot_after[0]=None;now[0]+=21
            # A false scheduler terminal flag must fail solver certification.
            false=read_json(cp,None);false["finished"]=True;atomic_json(cp,false)
            try:run()
            except ValueError:pass
            else:raise AssertionError("forged scheduler terminal accepted")
            cp.write_bytes(prior)
            now[0]+=21
            for _ in range(2000):
                result=run()
                assert read_json(state,None)["job_state"]==result["state"]
                now[0]+=21
                if result["state"]=="finished":break
            else:raise AssertionError("scheduler completion limit")
            final=read_json(cp,None)
            cold=new();assert cold.terminal_certificate(final["checkpoint"])
            body=cold.result(final["checkpoint"])
            expected=global_oracle(groups,points,3,miss)
            expected={p:s for p,s in expected.items() if p in {cold.pair(i) for i in range(min(cold.total,budget))}}
            actual={}
            for _,w in body["accepted"]:
                found=set()
                for branch in cold.shared_branches(w,lambda:None):
                    xs=[x for x,p in branch["fibers"]]
                    for coords in product(*(p for x,p in branch["fibers"])):
                        v=(tuple(branch["C"]),tuple(map(tuple,branch["omitted"])),tuple(zip(xs,map(tuple,coords))))
                        assert v not in found;found.add(v)
                actual[w["U"],w["V"]]=found
            assert actual==expected
            assert body["status"]==("truncated" if budget<cold.total else "exhaustive_in_box" if expected else "impossible_in_box")
            before=cp.read_bytes();again=run()
            assert again["state"]=="finished" and cp.read_bytes()==before
            total_batches+=final["batches"];total_solutions+=sum(map(len,expected.values()))
            print("case",miss,budget,body["status"],"batches",final["batches"],"solutions",sum(map(len,expected.values())),flush=True)
    print("SCHEDULER_CODEC3_OK",total_batches,total_solutions,flush=True)
if __name__=="__main__":main()
