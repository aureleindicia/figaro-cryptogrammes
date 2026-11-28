"""Independent finite-box oracle: no historical readings or live sensor."""
from itertools import product
from copy import deepcopy
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25l_uv import EnumeratedUV,ResumableUV

def oracle(groups,points,bound,miss):
    result={}
    for u,v in product(range(-bound,bound+1),repeat=2):
        if abs(u)<2 or abs(v)<2:continue
        per=[]
        for g in groups:
            g=set(g)
            lo=min(g)-max(u*q+v*r for q,r in points)
            hi=max(g)-min(u*q+v*r for q,r in points)
            translations={}
            for c in range(lo,hi+1):
                matches={x:tuple(sorted(set((q,r) for q,r in points if x==c+u*q+v*r))) for x in g}
                if sum(not a for a in matches.values())<=miss:
                    translations[c]=matches
            per.append(translations)
        if all(per):result[u,v]=per
    return result

def main():
    archive={"image_ids":[f"1880{i:04d}-VTA.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    def row(g,i):return {"image":f"toy-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))}
    guard=lambda:None
    cases=0
    for points in ([(0,0),(1,0),(0,1),(2,1),(1,2)],[(0,0),(1,1),(2,2),(3,3)],[(0,0),(0,1),(0,2),(0,3)]):
        for u,v in ((2,3),(-2,3),(3,-2),(-3,-2)):
            a=sorted(set(40+u*q+v*r for q,r in points))
            for miss in (0,1):
                if len(a)<3+miss:continue
                for b in ([x+60 for x in a],[x+60 for x in a[:-1]]+[a[-1]+61],[100,111,125,147]):
                    groups=[a+[a[0]],b]
                    rows=[row(g,i) for i,g in enumerate(groups)]
                    expected=oracle(groups,points,3,miss)
                    solver=EnumeratedUV(scope,rows,points,bound=3,miss=miss)
                    cp=solver.initial();original=deepcopy(cp)
                    count=[0]
                    def interrupt():
                        count[0]+=1
                        if count[0]==8:raise RuntimeError("interrupt")
                    try:solver.batch(cp,interrupt,16)
                    except RuntimeError:pass
                    assert cp==original
                    whole,_=solver.batch(cp,guard,100)
                    while True:
                        cp,done=solver.batch(cp,guard,1)
                        if done:break
                    assert cp==whole
                    s=solver.result(cp)
                    actual={(w["U"],w["V"]) for i,w in s["accepted"]}
                    assert actual==set(expected),(points,groups,miss,actual,expected)
                    for i,w in s["accepted"]:
                        for m,t in zip(w["messages"],expected[w["U"],w["V"]]):
                            assert m["C"] in t
                            assert all((q,r) in t[m["C"]][x] for x,q,r in m["coordinates"])
                    old=ResumableUV(scope,rows,points,bound=3,miss=miss)
                    legacy,_=old.batch(old.initial(),guard,100)
                    assert (old.result(legacy)["status"]=="compatible")==bool(expected)
                    short=EnumeratedUV(scope,rows,points,bound=3,miss=miss,pair_limit=3)
                    partial,_=short.batch(short.initial(),guard,100)
                    p=short.result(partial)
                    assert p["status"]=="truncated" and p["cursor"]==3
                    assert {(w["U"],w["V"]) for i,w in p["accepted"]}==set(expected)&{short.pair(i) for i in range(3)}
                    try:short.result(cp)
                    except ValueError:pass
                    else:raise AssertionError("foreign checkpoint")
                    cases+=1
    print("MIX25l independent coefficient oracle and witness membership:",cases,"cases")
def physical_main():
    archive={"image_ids":[f"1880{i:04d}-VTA.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    count=0
    for points in ([(0,0),(1,0),(0,1),(2,1),(1,2)],[(0,0),(1,1),(2,2),(3,3)],[(0,0),(0,1),(0,2),(0,3)],[(0,0),(3,-2),(1,0),(2,0),(3,0)]):
        for u,v in ((2,3),(-2,3),(3,-2),(-3,-2)):
            a=sorted(set(40+u*q+v*r for q,r in points))
            for miss in (0,1):
                if len(a)<3+miss:continue
                for b in ([x+60 for x in a],[x+60 for x in a[:-1]]+[a[-1]+61],[100,111,125,147]):
                    groups=[a+[a[0]],b]
                    rows=[{"image":f"toy-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
                    expected=oracle(groups,points,3,miss)
                    solver=EnumeratedUV(scope,rows,points,bound=3,miss=miss,physical=True)
                    cp,done=solver.batch(solver.initial(),lambda:None,100)
                    assert done
                    actual={}
                    for i,w in solver.result(cp)["accepted"]:
                        per=[]
                        for g,ms in zip(groups,w["messages"]):
                            translations={}
                            for m in ms:
                                fibers={x:tuple(map(tuple,p)) for x,p in m["fibers"]}
                                assert m["optional_omissions"]==miss-sum(not f for f in fibers.values())
                                assert m["C"] not in translations
                                translations[m["C"]]=fibers
                            per.append(translations)
                        actual[w["U"],w["V"]]=per
                    assert actual==expected,(groups,points,miss)
                    other=solver.initial()
                    while True:
                        other,done=solver.batch(other,lambda:None,1)
                        if done:break
                    assert other==cp
                    count+=1
    print("MIX25l exact translation and fiber equality:",count,"cases")

def global_oracle(groups,points,bound,miss):
    # Enumerate coordinates directly, including None (omission), before
    # determining translations. No projection index, anchors or fiber joins.
    codes=sorted(set().union(*map(set,groups)))
    result={}
    for u,v in product(range(-bound,bound+1),repeat=2):
        if abs(u)<2 or abs(v)<2:continue
        local=[]
        for g in groups:
            g=sorted(set(g))
            choices=[]
            for assignment in product([None]+list(points),repeat=len(g)):
                omitted=tuple(x for x,p in zip(g,assignment) if p is None)
                if len(omitted)>miss:continue
                mapping={x:p for x,p in zip(g,assignment) if p is not None}
                offsets={x-u*p[0]-v*p[1] for x,p in mapping.items()}
                if len(offsets)==1:choices.append((next(iter(offsets)),omitted,mapping))
            local.append(choices)
        solutions=set()
        for branch in product(*local):
            mapping={}
            consistent=True
            for c,omit,m in branch:
                for x,p in m.items():
                    if x in mapping and mapping[x]!=p:consistent=False
                    mapping[x]=p
            if consistent:
                solutions.add((tuple(b[0] for b in branch),tuple(b[1] for b in branch),tuple(sorted(mapping.items()))))
        if solutions:result[u,v]=solutions
    return result

def global_main():
    archive={"image_ids":[f"1880{i:04d}-VTA.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    count=0;solutions=0;guard=lambda:None
    for points in ([(0,0),(1,0),(0,1),(2,1)],[(0,0),(3,-2),(1,0),(2,0),(0,1)],[(0,0),(1,1),(2,2),(3,3)]):
        for u,v in ((2,3),(-2,3),(3,-2),(-3,-2)):
            a=sorted(set(40+u*q+v*r for q,r in points))[:4]
            for miss in (0,1):
                if len(a)<3+miss:continue
                for b in (a,[x+2 for x in a],a[:-1]+[a[-1]+1]):
                    groups=[a+[a[0]],b]
                    rows=[{"image":f"toy-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
                    expected=global_oracle(groups,points,3,miss)
                    solver=EnumeratedUV(scope,rows,points,bound=3,miss=miss,physical=True,shared=True)
                    cp,done=solver.batch(solver.initial(),guard,100)
                    assert done
                    actual={}
                    for i,w in solver.result(cp)["accepted"]:
                        found=set()
                        for branch in solver.shared_branches(w,guard):
                            xs=[x for x,p in branch["fibers"]]
                            for coords in product(*(p for x,p in branch["fibers"])):
                                value=(tuple(branch["C"]),tuple(map(tuple,branch["omitted"])),tuple(zip(xs,map(tuple,coords))))
                                assert value not in found
                                found.add(value)
                        actual[w["U"],w["V"]]=found
                    assert actual==expected,(points,groups,miss,actual.keys(),expected.keys())
                    other=solver.initial()
                    while True:
                        other,done=solver.batch(other,guard,1)
                        if done:break
                    assert other==cp
                    count+=1;solutions+=sum(map(len,expected.values()))
    print("MIX25l shared physical assignments:",count,"cases;",solutions,"solutions")

def paging_main():
    import json
    archive={"image_ids":[f"1880{i:04d}-VTA.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    guard=lambda:None
    cases=solutions=intermediate=0
    for points in ([(0,0),(1,0),(0,1),(3,-2),(2,1)],[(0,0),(0,2),(0,4),(0,6)]):
        for u,v in ((2,3),(-3,2)):
            a=sorted(set(70+u*q+v*r for q,r in points))[:4]
            for b in (a,[x+1 for x in a],a[:-1]+[a[-1]+7]):
                groups=[a+[a[0]],b]
                rows=[{"image":f"page-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
                solver=EnumeratedUV(scope,rows,points,bound=3,miss=1,physical=True,shared=True)
                expected=global_oracle(groups,points,3,1)
                whole,done=solver.batch(solver.initial(),guard,100000)
                assert done
                cp=solver.initial()
                for step in range(100000):
                    cp,done=solver.batch(cp,guard,1)
                    cp=json.loads(json.dumps(cp))
                    intermediate+=solver.validate(cp)["pending"] is not None
                    if done:break
                assert done and cp==whole
                actual={}
                for i,w in solver.result(cp)["accepted"]:
                    page=None;found=set()
                    while True:
                        page,branches,finished=solver.shared_page(w,page,guard,units=1)
                        page=json.loads(json.dumps(page))
                        for branch in branches:
                            xs=[x for x,p in branch["fibers"]]
                            for coords in product(*(p for x,p in branch["fibers"])):
                                value=(tuple(branch["C"]),tuple(map(tuple,branch["omitted"])),tuple(zip(xs,map(tuple,coords))))
                                assert value not in found
                                found.add(value)
                        if finished:break
                    actual[w["U"],w["V"]]=found
                assert actual==expected
                cases+=1;solutions+=sum(map(len,expected.values()))
    assert intermediate>0
    print("MIX25l codec3 JSON paging:",cases,"cases;",solutions,"solutions;",intermediate,"pending checkpoints")

if __name__=="__main__":paging_main()
