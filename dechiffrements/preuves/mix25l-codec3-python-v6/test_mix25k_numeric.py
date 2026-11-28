"""Small deterministic tests. No real battery, no live job."""
from itertools import combinations
from copy import deepcopy
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25j_physical import family_fit
from chatgpt_mix25k_numeric import candidate_scales,ResumablePhysical
from chatgpt_mix25d_store import unseal,seal

def main():
    guard=lambda:None
    cases=0
    for a,b,c,d in combinations(range(1,9),4):
        groups=[[0,a,b,c],[1,a+1,b+1,d+1]]
        for miss in (0,1):
            expected=[A for A in range(1,10) if all(any(sum((x-v)%A==0 for x in g)>=len(g)-miss for v in g) for g in groups)]
            assert candidate_scales(groups,miss)["scales"]==expected
            cases+=1
    # Signed model witnesses, checked in original coordinate system.
    coordinates=[(0,0),(1,2),(2,0),(3,1),(4,2)]
    archive={"image_ids":[f"SYNTHETIC-SCOPE-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    def row(a,i=0):return {"image":f"toy-{i}.jpg","cipher":" ".join(map(str,a)),"tokens":list(map(str,a))}
    for sq,sr in ((1,1),(-1,1),(1,-1),(-1,-1)):
        a=sorted(100+11*sq*q+sr*r for q,r in coordinates)
        b=[x+200 for x in a]
        direct=family_fit([a,b],coordinates,signs=(sq,sr))
        solver=ResumablePhysical(scope,[row(a),row(b,1)],coordinates,signs=(sq,sr))
        cp=solver.initial();old=deepcopy(cp)
        def fail():raise RuntimeError("interrupt")
        try:solver.batch(cp,fail,1)
        except RuntimeError:pass
        else:raise AssertionError("guard")
        assert cp==old
        for _ in range(100):
            cp,done=solver.batch(cp,guard,1)
            if done:break
        else:raise AssertionError("resume failed")
        s=solver.result(cp);out=s["result"]
        assert s["status"]==direct["status"]=="compatible"
        assert out["B"]==direct["B"] and out["messages"]==direct["messages"]
        for m in out["messages"]:
            assert all(x==m["C"]+out["B"]*sq*q+sr*r for x,q,r in m["coordinates"])
        corrupt=deepcopy(cp);corrupt["body"]["tested"]+=1
        try:solver.result(corrupt)
        except ValueError:pass
        else:raise AssertionError("corrupt checkpoint")
        # Coherent counters and a recomputed SHA-256 do not certify a false
        # terminal impossibility when an independent offset oracle finds B.
        fake=deepcopy(unseal(cp))
        total=solver.probe["upper"]-solver.probe["lower"]+1
        fake.update(status="impossible_full_index",next_base=None,tested=total,
                    result=dict(status="impossible_full_index",tested=total,anchors=0))
        try:solver.validate(seal(fake))
        except ValueError:pass
        else:raise AssertionError("re-sealed false finished radix checkpoint accepted")
        solver.oracle_base=lambda *args:(_ for _ in ()).throw(AssertionError("terminal radix prefix replayed"))
        solver.validate(cp)
    # Negative case with more than one candidate radix; resume and compare
    # exact terminal status with the non-resumed search.
    a=[0,5,11,17];b=[2,10,19,30]
    solver=ResumablePhysical(scope,[row(a),row(b,1)],coordinates)
    cp=solver.initial()
    for _ in range(100):
        cp,done=solver.batch(cp,guard,1)
        if done:break
    else:raise AssertionError("resume negative")
    assert solver.result(cp)["status"]==family_fit([a,b],coordinates)["status"]
    try:ResumablePhysical(scope,[dict(row(a),cipher="1 2")],coordinates)
    except ValueError:pass
    else:raise AssertionError("wrong payload accepted")
    print("MIX25k: scale oracles",cases,"signed/resumed witnesses, guard, scope and integrity")
if __name__=="__main__":main()
