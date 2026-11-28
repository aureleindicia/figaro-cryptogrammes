"""Isolated synthetic oracle; do not run without the project's thermal gate."""
from itertools import combinations
from chatgpt_mix25j_physical import family_fit,screen_family
from chatgpt_mix25b_engine import StrictScope

def oracle(groups,rows,miss):
    # For these toy rows R<=1 and each retained triple has span>1.
    upper=max(max(g)-min(g)+1 for g in groups)
    for B in range(1,upper+1):
        vals={B*q+r for q,r in rows}
        if all(any(sum(x-C in vals for x in g)>=len(g)-miss
                   for C in {x-v for x in g for v in vals}) for g in groups):return True
    return False

def main():
    rows0=[(i//2,i%2) for i in range(6)]
    cases=0
    for mask in range(1,64):
        rows=[r for i,r in enumerate(rows0) if mask>>i&1]
        for x,y,z in combinations(range(1,6),3):
            a=[0,x,y,z];b=[10,11,13,16]
            for groups in ([a],[a,b]):
                got=family_fit(groups,rows,miss=1)
                assert (got["status"]=="compatible")==oracle(groups,rows,1),(groups,rows,got)
                assert got["status"] in ("compatible","impossible_full_index")
                if got["status"]=="compatible":
                    for g,m in zip(groups,got["messages"]):
                        assert sorted([x for x,q,r in m["coordinates"]]+m["omitted"])==g
                        assert len(m["omitted"])<=1
                        assert all((q,r) in rows and x==m["C"]+got["B"]*q+r for x,q,r in m["coordinates"])
                cases+=1
    rows=[(0,0),(1,0),(2,0),(3,0)]
    a=[7,17,27,37];b=[100,110,120,130]
    assert family_fit([a,b],rows)["status"]=="compatible"
    assert family_fit([a,b],rows,max_bases=0)["status"]=="truncated"
    assert family_fit([a,[100,111,122,133]],rows)["status"]=="impossible_full_index"
    assert family_fit([[1,2]],rows)["status"]=="unsupported"
    archive={"image_ids":[f"SYNTHETIC-SCOPE-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    valid={"image":"toy-38.jpg","cipher":"7 17 27 37","tokens":["7","17","27","37"]}
    assert screen_family(scope,[valid],rows)["status"]=="compatible"
    for image in ("18810101-VTA.jpg","18790114-Valentin.jpg"):
        try:screen_family(scope,[dict(valid,image=image)],rows)
        except ValueError:pass
        else:raise AssertionError("exclusion bypass")
    print("MIX25j: oracle",cases,"cases, independent offsets, cap, witnesses and scope OK")
if __name__=="__main__":main()
