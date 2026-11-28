"""Independent finite-box oracle: no historical readings or live sensor."""
from itertools import product
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25l_uv import EnumeratedUV,ResumableUV
from chatgpt_mix25d_store import Blocks,seal,unseal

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
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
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
                    whole,whole_done=solver.batch(cp,guard,100)
                    while not whole_done:
                        whole,whole_done=solver.batch(whole,guard,100)
                    while True:
                        cp,done=solver.batch(cp,guard,1)
                        if done:break
                    assert cp==whole
                    s=solver.result(cp)
                    solver.oracle_fit=lambda *args:(_ for _ in ()).throw(AssertionError("terminal prefix replayed"))
                    solver.validate(cp)
                    cold=EnumeratedUV(scope,rows,points,bound=3,miss=miss)
                    terminal_base=deepcopy(unseal(cp))
                    if s["accepted"]:
                        forged=deepcopy(terminal_base)
                        forged["accepted"][0][1]["messages"][0]["coordinates"][0][0]=float(
                            forged["accepted"][0][1]["messages"][0]["coordinates"][0][0])
                        try:cold.validate(seal(forged),guard)
                        except ValueError:pass
                        else:raise AssertionError("re-sealed non-integral witness accepted")
                        forged=deepcopy(terminal_base);forged["accepted"][0][1]=None
                        try:cold.validate(seal(forged),guard)
                        except ValueError:pass
                        else:raise AssertionError("re-sealed empty accepted witness accepted")
                    forged=deepcopy(terminal_base);forged["cert_cursor"]=float(forged["cursor"])
                    try:cold.validate(seal(forged),guard)
                    except ValueError:pass
                    else:raise AssertionError("re-sealed non-integer certificate cursor accepted")
                    actual={(w["U"],w["V"]) for i,w in s["accepted"]}
                    assert actual==set(expected),(points,groups,miss,actual,expected)
                    for i,w in s["accepted"]:
                        for m,t in zip(w["messages"],expected[w["U"],w["V"]]):
                            assert m["C"] in t
                            assert all((q,r) in t[m["C"]][x] for x,q,r in m["coordinates"])
                    old=ResumableUV(scope,rows,points,bound=3,miss=miss)
                    legacy,_=old.batch(old.initial(),guard,100)
                    assert (old.result(legacy)["status"]=="compatible")==bool(expected)
                    old.oracle_fit=lambda *args:(_ for _ in ()).throw(AssertionError("legacy terminal prefix replayed"))
                    old.validate(legacy)
                    short=EnumeratedUV(scope,rows,points,bound=3,miss=miss,pair_limit=3)
                    partial,partial_done=short.batch(short.initial(),guard,100)
                    while not partial_done:
                        partial,partial_done=short.batch(partial,guard,100)
                    p=short.result(partial)
                    assert p["status"]=="truncated" and p["cursor"]==3
                    assert {(w["U"],w["V"]) for i,w in p["accepted"]}==set(expected)&{short.pair(i) for i in range(3)}
                    try:short.result(cp)
                    except ValueError:pass
                    else:raise AssertionError("foreign checkpoint")
                    cases+=1
    print("MIX25l independent coefficient oracle and witness membership:",cases,"cases")
def physical_main():
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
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
                    cp=solver.initial()
                    while True:
                        cp,done=solver.batch(cp,lambda:None,100)
                        if done:break
                    actual={}
                    final_state=solver.result(cp)
                    for i,w in final_state["accepted"]:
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
                    solver.oracle_physical=lambda *args:(_ for _ in ()).throw(AssertionError("terminal physical prefix replayed"))
                    solver.validate(cp)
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
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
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
                    cp=solver.initial()
                    while True:
                        cp,done=solver.batch(cp,guard,100)
                        if done:break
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
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive)
    guard=lambda:None
    cases=solutions=intermediate=cold_restarts=0
    def rows_for(groups):
        return [{"image":f"page-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
    def check(points,groups,known=None):
        nonlocal cases,solutions,intermediate,cold_restarts
        # The congruence preflight explicitly requires 3+miss distinct codes.
        # This is checked separately from a mathematical negative inside the box.
        assert all(len(set(g))>=4 for g in groups)
        rows=rows_for(groups)
        def new():
            return EnumeratedUV(scope,rows,points,bound=3,miss=1,physical=True,shared=True)
        expected=global_oracle(groups,points,3,1)
        if known is not None:assert known in expected
        solver=new();whole=solver.initial()
        while True:
            whole,done=solver.batch(whole,guard,100000)
            if done:break
        cp=solver.initial();resumed=False
        for step in range(100000):
            cp,done=solver.batch(cp,guard,1)
            cp=json.loads(json.dumps(cp))
            pending=solver.validate(cp)["pending"] is not None
            intermediate+=pending
            if pending and not resumed:
                frozen=deepcopy(cp)
                def interrupted():
                    raise RuntimeError("intentional paging interruption")
                try:solver.batch(cp,interrupted,1)
                except RuntimeError:pass
                else:raise AssertionError("guard ignored during paging")
                assert cp==frozen
                solver=new();solver.validate(cp,guard)
                resumed=True;cold_restarts+=1
            if done:break
        assert done and cp==whole
        forged=deepcopy(unseal(cp))
        first=forged["cert_pages"][0][0]
        first[1]="span" if first[1]!="span" else "geometry"
        try:new().validate(seal(forged),guard)
        except ValueError:pass
        else:raise AssertionError("re-sealed false incremental certificate accepted")
        def collect(branches,found):
            for branch in branches:
                xs=[x for x,p in branch["fibers"]]
                for coords in product(*(p for x,p in branch["fibers"])):
                    value=(tuple(branch["C"]),tuple(map(tuple,branch["omitted"])),tuple(zip(xs,map(tuple,coords))))
                    assert value not in found
                    found.add(value)
        actual={};continuous={}
        for i,w in new().result(whole)["accepted"]:
            found=set();collect(solver.shared_branches(w,guard),found)
            continuous[w["U"],w["V"]]=found
        for i,w in solver.result(cp)["accepted"]:
            page=None;found=set();pager=new();restarted=False
            while True:
                page,branches,finished=pager.shared_page(w,page,guard,units=1)
                page=json.loads(json.dumps(page));collect(branches,found)
                if not finished and not restarted:
                    pager=new();restarted=True
                if finished:break
            actual[w["U"],w["V"]]=found
        assert actual==continuous==expected,(groups,actual.keys(),expected.keys())
        cases+=1;solutions+=sum(map(len,expected.values()))
    for points in ([(0,0),(1,0),(0,1),(3,-2),(2,1),(4,1)],[(0,0),(0,2),(0,4),(0,6),(0,8)]):
        for u,v in ((2,3),(-3,2)):
            long=sorted(set(70+u*q+v*r for q,r in points))[:5]
            assert len(long)==5
            a=long[:4]
            for b in (a,[x+1 for x in a],a[:-1]+[a[-1]+7],a+[a[-1]],a[::-1]):
                check(points,[a+[a[0]],b],(u,v) if b==a or set(b)==set(a) else None)
            # A deletion must begin with five distinct codes, not four.
            check(points,[a+[a[0]],long],(u,v))
            check(points,[a+[a[0]],long[1:]],(u,v))
    # Split the same eight-code stream at a boundary, and then reassociate
    # codes across two groups. Each group remains in the supported domain.
    points=[(0,0),(1,0),(0,1),(2,1)]
    for u,v in ((2,3),(-2,3)):
        a=sorted(set(70+u*q+v*r for q,r in points));b=[x+11 for x in a]
        assert len(a)==4 and len(set(a+b))==8
        check(points,[a,b,a],(u,v))
        check(points,[a[:2]+b[2:],b[:2]+a[2:],a])
        check(points,[a[::2]+b[::2],a[1::2]+b[1::2],a])
        for bad in ([a[:3],b],[a[:2],a[2:],b]):
            try:EnumeratedUV(scope,rows_for(bad),points,bound=3,miss=1,physical=True,shared=True)
            except ValueError as exc:assert str(exc)=="unsupported code counts"
            else:raise AssertionError("unsupported segmentation treated as finite negative")
    assert intermediate>0 and cold_restarts>0
    print("MIX25l codec3 JSON paging:",cases,"cases;",solutions,"solutions;",intermediate,"pending checkpoints;",cold_restarts,"cold restarts")

def anchor_guard_main():
    """Miss+1 theorem, repeated occurrences and global association negatives."""
    archive={"image_ids":[f"SYNTHETIC-MIX25L-{i:04d}.jpg" for i in range(19)],"metadata":[{} for _ in range(19)],"catalogue":[{} for _ in range(19)]}
    scope=StrictScope(archive);guard=lambda:None
    def row(g,i):return {"image":f"anchor-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))}
    points=[(0,0),(1,0),(0,1),(3,0),(2,1)]
    # U=2,V=3 gives projections 0,2,3,6,7.  The two messages have
    # individually valid, unique offsets (10 and 8), but code 10 maps to
    # different coordinates, so a global shared-coordinate join is empty.
    groups=[[10,12,13,10,12],[10,14,15,10]]
    rows=[{"image":f"anchor-{i}.jpg","cipher":" ".join(map(str,g)),"tokens":list(map(str,g))} for i,g in enumerate(groups)]
    local=EnumeratedUV(scope,rows,points,bound=3,miss=0,physical=True)
    assert local.groups==[[10,12,13],[10,14,15]]
    w=local.physical_alternatives(2,3,guard)
    assert w is not None
    assert [m[0]["C"] for m in w["messages"]]==[10,8]
    shared=EnumeratedUV(scope,rows,points,bound=3,miss=0,physical=True,shared=True)
    assert shared.physical_alternatives(2,3,guard) is None
    # A pending shared-join checkpoint validates its completed local factors
    # structurally; it must not rebuild the full physical oracle each batch.
    join_rows=[row([10,12,13],0),row([10,14,15],1)]
    join=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,shared=True)
    factors=join.oracle_physical(2,3,guard)
    assert factors is not None
    factors["association"]="shared_retained_code"
    join_ordinal=join.axis.index(2)*len(join.axis)+join.axis.index(3)
    pending=unseal(join.initial())
    pending.update(cursor=join_ordinal,geometry=join_ordinal,
                   pending={"factors":factors,"page":None})
    join.oracle_physical=lambda *args:(_ for _ in ()).throw(AssertionError("pending factors rebuilt"))
    join.validate(seal(pending),guard)
    # Previously accepted physical candidates are also structurally checked
    # while a search is running; the full independent oracle belongs to the
    # one terminal certification, not every subsequent checkpoint.
    accepted_solver=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True)
    accepted=accepted_solver.oracle_physical(2,3,guard)
    malformed=deepcopy(accepted);malformed["U"]=2.0
    try:accepted_solver._validate_physical_factors(2,3,malformed,guard)
    except ValueError:pass
    else:raise AssertionError("non-integral physical coefficient accepted")
    malformed=deepcopy(accepted);malformed["messages"][0][0]["fibers"][0][1][0][0]=float(
        malformed["messages"][0][0]["fibers"][0][1][0][0])
    try:accepted_solver._validate_physical_factors(2,3,malformed,guard)
    except ValueError:pass
    else:raise AssertionError("non-integral physical coordinate accepted")
    axis=accepted_solver.axis
    ordinal=axis.index(2)*len(axis)+axis.index(3)
    running=unseal(accepted_solver.initial())
    running.update(cursor=ordinal+1,geometry=ordinal,accepted=[[ordinal,accepted]])
    accepted_solver.oracle_physical=lambda *args:(_ for _ in ()).throw(AssertionError("accepted prefix replayed"))
    accepted_solver.validate(seal(running),guard)
    # Projection buckets can be committed as immutable content-addressed
    # blocks and resumed by a fresh solver/store object, rather than copying
    # every coordinate into the checkpoint body.
    with TemporaryDirectory() as directory:
        store=Blocks(Path(directory),max_bytes=1024)
        persistent=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,factor_store=store)
        cp=persistent.initial();found_pending=False
        for _ in range(1000):
            cp,done=persistent.batch(cp,guard,1)
            body=unseal(cp)
            if body["pending"] and body["pending"].get("phase")=="factors":
                factor=body["pending"]["state"]
                assert factor["index"] is None and factor["index_pages"]
                cold=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                  factor_store=Blocks(Path(directory),max_bytes=1024))
                cold.validate(cp,guard)
                forged=deepcopy(body);forged["pending"]["state"]["row"]+=1
                try:cold.validate(seal(forged),guard)
                except ValueError:pass
                else:raise AssertionError("re-sealed paged factor prefix accepted")
                found_pending=True
                cert_resumed=False;cert_page_attack=False
                while not done:
                    cp,done=cold.batch(cp,guard,1)
                    progress=unseal(cp)
                    if progress["status"]=="certifying" and progress["cert_cursor"]==1 and not cert_resumed:
                        cold=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                          factor_store=Blocks(Path(directory),max_bytes=1024))
                        cold.validate(cp,guard)
                        forged_cert=deepcopy(progress)
                        first=forged_cert["cert_active"][0]
                        first[1]="span" if first[1]!="span" else "geometry"
                        fresh=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                           factor_store=Blocks(Path(directory),max_bytes=1024))
                        try:fresh.batch(seal(forged_cert),guard,1)
                        except ValueError:pass
                        else:raise AssertionError("re-sealed active certificate promoted")
                        # A warm validator must not trust a modified active page.
                        try:cold.validate(seal(forged_cert),guard)
                        except ValueError:pass
                        else:raise AssertionError("warm forged certificate prefix accepted")
                        frozen=deepcopy(cp);interrupt_count=[0]
                        def interrupt_certificate():
                            interrupt_count[0]+=1
                            if interrupt_count[0]==3:raise RuntimeError("certificate guard interruption")
                        try:cold.batch(cp,interrupt_certificate,1)
                        except RuntimeError:pass
                        else:raise AssertionError("certificate guard did not interrupt")
                        assert cp==frozen
                        cert_resumed=True
                    if progress["status"]=="certifying" and progress["cert_pages"] and not cert_page_attack:
                        forged_cert=deepcopy(progress)
                        h,n=forged_cert["cert_pages"][0]
                        fake_page=store.get(h)
                        fake_page[0][1]="span" if fake_page[0][1]!="span" else "geometry"
                        forged_cert["cert_pages"][0]=[store.put(fake_page),n]
                        fresh=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                           factor_store=Blocks(Path(directory),max_bytes=1024))
                        try:fresh.batch(seal(forged_cert),guard,1)
                        except ValueError:pass
                        else:raise AssertionError("re-sealed completed certificate page promoted")
                        cert_page_attack=True
                assert cert_resumed and cert_page_attack and unseal(cp)["cert_pages"]
                accepted_body=unseal(cp)["accepted"]
                assert accepted_body and all("messages_refs" in w and "messages" not in w for i,w in accepted_body)
                cold_terminal=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                            factor_store=Blocks(Path(directory),max_bytes=1024))
                public=cold_terminal.result(cp)
                assert public["accepted"] and all(w["messages"] for i,w in public["accepted"])
                break
            if done:break
        assert found_pending
        shared_rows=[row([10,12,13],0),row([10,12,13],1)]
        shared_store=EnumeratedUV(scope,shared_rows,points,bound=3,miss=0,physical=True,
                                   shared=True,factor_store=Blocks(Path(directory),max_bytes=1024))
        shared_cp=shared_store.initial()
        for _ in range(1000):
            shared_cp,shared_done=shared_store.batch(shared_cp,guard,1)
            if shared_done:break
        else:raise AssertionError("shared paged factor resume failed")
        shared_result=shared_store.result(shared_cp)
        assert shared_result["accepted"] and all(w["association"]=="shared_retained_code" for i,w in shared_result["accepted"])
        stored_w=unseal(shared_cp)["accepted"][0][1]
        inline_shared=EnumeratedUV(scope,shared_rows,points,bound=3,miss=0,physical=True,shared=True)
        toy_fibers=[[10,[[0,0]]],[12,[[1,0]]],[13,[[0,1]]]]
        toy_alt=lambda c:dict(C=c,optional_omissions=0,fibers=deepcopy(toy_fibers))
        toy_w=dict(messages=[[toy_alt(0),toy_alt(1)],[toy_alt(2),toy_alt(3)]])
        radix_cp,_,_=inline_shared.shared_page(toy_w,None,guard,units=1)
        cursor_state=unseal(radix_cp)
        assert cursor_state["cursor"]==1 and cursor_state["total"]==4
        forged_cursor=deepcopy(cursor_state);forged_cursor["cursor"]+=1
        try:inline_shared.shared_page(toy_w,seal(forged_cursor),guard,units=1)
        except ValueError:pass
        else:raise AssertionError("re-sealed inline association cursor accepted")
        cold_cursor=EnumeratedUV(scope,shared_rows,points,bound=3,miss=0,physical=True,shared=True)
        try:cold_cursor.shared_page(toy_w,seal(forged_cursor),guard,units=1)
        except ValueError:pass
        else:raise AssertionError("cold inline association cursor accepted")
        radix_cp,_,_=shared_store.shared_page(stored_w,None,guard,units=1)
        forged_radix=unseal(radix_cp);forged_radix["prefixes"][0][-1]+=1
        forged_radix["total"]*=forged_radix["prefixes"][0][-1]//(forged_radix["prefixes"][0][-1]-1)
        try:shared_store.shared_page(stored_w,seal(forged_radix),guard,units=1)
        except ValueError:pass
        else:raise AssertionError("re-sealed association radix accepted")
        cold_radix=EnumeratedUV(scope,shared_rows,points,bound=3,miss=0,physical=True,shared=True,
                                factor_store=Blocks(Path(directory),max_bytes=1024))
        try:cold_radix.shared_page(stored_w,seal(forged_radix),guard,units=1)
        except ValueError:pass
        else:raise AssertionError("cold association radix accepted")
        # Cached terminal identity must not hide a damaged certificate block.
        shared_store.terminal_certificate(shared_cp,guard)
        certificate_block=unseal(shared_cp)["cert_pages"][0][0]
        certificate_path=shared_store.factor_store.path(certificate_block)
        raw_certificate=certificate_path.read_bytes()
        certificate_path.write_bytes(b"[]")
        try:shared_store.terminal_certificate(shared_cp,guard)
        except ValueError:pass
        else:raise AssertionError("warm certificate cache hid block corruption")
        certificate_path.write_bytes(raw_certificate)
        block=stored_w["messages_refs"][0][0]
        shared_store.factor_store.path(block).write_bytes(b"[]")
        try:shared_store.result(shared_cp)
        except ValueError:pass
        else:raise AssertionError("certified factor cache hid translation block corruption")
        # A longer basis and coprime non-unit coefficients exercise the
        # content-addressed translation/fiber representation beyond toy 5-point bases.
        long_points=[(q,q*q) for q in range(96)]
        for sign_no,(long_u,long_v) in enumerate(((7,11),(7,-11),(-7,11),(-7,-11))):
            projections=sorted({long_u*q+long_v*r for q,r in long_points})
            assert len(projections)==96
            long_codes=[200000-projections[0]+x for x in projections[:8]]
            long_rows=[row(long_codes,0),row(long_codes,1)]
            long_directory=Path(directory)/f"long-{sign_no}";long_directory.mkdir()
            long_store=Blocks(long_directory,max_bytes=1024)
            long_solver=EnumeratedUV(scope,long_rows,long_points,bound=11,miss=0,physical=True,
                                     factor_store=long_store)
            state,long_w,done=long_solver.factor_page(long_u,long_v,None,guard,units=48)
            assert not done and long_w is None and state["row"]==48 and len(state["index_pages"])>1
            mid,_,mid_done=long_solver.factor_page(long_u,long_v,state,guard,units=96)
            assert not mid_done and mid["row"]==96 and mid["anchor"]>0 and mid["seen"]
            interrupted_solver=EnumeratedUV(scope,long_rows,long_points,bound=11,miss=0,physical=True,
                                             factor_store=Blocks(long_directory,max_bytes=1024))
            interrupted_solver._validate_factor_state(long_u,long_v,mid,guard)
            frozen_mid=deepcopy(mid);interrupt_count=[0]
            def interrupt_factor():
                interrupt_count[0]+=1
                if interrupt_count[0]==8:raise RuntimeError("factor guard interruption")
            try:interrupted_solver.factor_page(long_u,long_v,mid,interrupt_factor,units=20)
            except RuntimeError:pass
            else:raise AssertionError("factor guard did not interrupt")
            assert mid==frozen_mid
            cold_mid=EnumeratedUV(scope,long_rows,long_points,bound=11,miss=0,physical=True,
                                  factor_store=Blocks(long_directory,max_bytes=1024))
            cold_mid._validate_factor_state(long_u,long_v,mid,guard)
            forged=deepcopy(mid);forged["seen"][0]+=1234567
            try:cold_mid._validate_factor_state(long_u,long_v,forged,guard)
            except ValueError:pass
            else:raise AssertionError("re-sealed factor anchor prefix accepted")
            cold_forged=EnumeratedUV(scope,long_rows,long_points,bound=11,miss=0,physical=True,
                                     factor_store=Blocks(long_directory,max_bytes=1024))
            try:cold_forged.factor_page(long_u,long_v,forged,guard,units=1)
            except ValueError:pass
            else:raise AssertionError("factor_page resumed a forged anchor prefix")
            long_cold=EnumeratedUV(scope,long_rows,long_points,bound=11,miss=0,physical=True,
                                   factor_store=Blocks(long_directory,max_bytes=1024))
            long_witness,long_w,done=long_cold.factor_page(long_u,long_v,mid,guard,units=10000)
            assert done and long_w is not None
            assert long_cold._materialize_factor_witness(long_w,guard)==long_cold.oracle_physical(long_u,long_v,guard)
    # Re-sealed same-cardinality projection substitution: the expected
    # prefix digest alone cannot detect a substituted physical coordinate.
    for use_store in (False,True):
        with TemporaryDirectory() as directory:
            store=Blocks(Path(directory),max_bytes=1024) if use_store else None
            def new_prefix():
                return EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True,
                                    factor_store=Blocks(Path(directory),max_bytes=1024) if use_store else None)
            prefix=new_prefix()
            state,_,done=prefix.factor_page(2,3,None,guard,units=1)
            assert not done and state["row"]==1
            forged=deepcopy(state)
            q,r=prefix.rows[1];key=str(2*q+3*r)
            if use_store:
                h=store.put([[q,r]])
                page=store.put([[key,h,1]])
                forged["index_pages"]=[[key,key,page,1,1]]
            else:forged["index"]={key:[[q,r]]}
            # Digest, row count and descriptor counts are all unchanged/valid.
            assert forged["index_hash"]==state["index_hash"]
            try:new_prefix().factor_page(2,3,forged,guard,units=1)
            except ValueError:pass
            else:raise AssertionError("re-sealed foreign coordinate prefix accepted")
    # A projection collision larger than the block cap and a translation
    # whose fiber descriptors cannot fit in one block must both resume.
    for geometry,codes,first_units in (
            ([(3*q,-2*q) for q in range(160)]+[(0,1),(0,2),(0,3)],
             [100,103,106,109],81),
            ([(q,0) for q in range(40)],list(range(100,180,2)),51)):
        with TemporaryDirectory() as directory:
            long_rows=[row(codes,0)]
            def new_vector():
                return EnumeratedUV(scope,long_rows,geometry,bound=3,miss=0,physical=True,
                                    factor_store=Blocks(Path(directory),max_bytes=512))
            vector=new_vector()
            state,w,done=vector.factor_page(2,3,None,guard,units=first_units)
            assert not done and w is None
            if len(codes)==40:
                assert state["current"]["fibers_ref"][1]==10
            cold_vector=new_vector()
            cold_vector._validate_factor_state(2,3,state,guard)
            frozen=deepcopy(state)
            try:cold_vector.factor_page(2,3,state,lambda:(_ for _ in ()).throw(RuntimeError("vector guard")),units=1)
            except RuntimeError:pass
            else:raise AssertionError("vector guard not honored")
            assert state==frozen
            final,w,done=cold_vector.factor_page(2,3,state,guard,units=10000)
            assert done and final is None and w is not None
            expected=cold_vector.oracle_physical(2,3,guard)
            assert cold_vector._materialize_factor_witness(w,guard)==expected
            assert max(p.stat().st_size for p in Path(directory).glob("*.json"))<=512
            if len(codes)==4:
                assert max(len(pts) for m in expected["messages"][0] for _,pts in m["fibers"])>=160
            else:
                stored=cold_vector.factor_store.get(w["messages_refs"][0][0])
                assert stored["fibers_ref"][1]==40 and "fibers" not in stored
            page,branches,finished=cold_vector.shared_page(w,None,guard,units=1)
            assert branches and finished
    # Many translations, not just many coordinate fibers, must fit a bounded
    # external store. Resume across the inline/vector boundary.
    with TemporaryDirectory() as directory:
        geometry=[(q,0) for q in range(90)]
        long_rows=[row([100,102,104],0)]
        def new_translations():
            return EnumeratedUV(scope,long_rows,geometry,bound=3,miss=0,physical=True,
                                factor_store=Blocks(Path(directory),max_bytes=512))
        warm=new_translations()
        state,w,done=warm.factor_page(2,3,None,guard,units=365)
        assert not done and w is None
        refs=state["alternatives_refs"]
        assert isinstance(refs,dict) and refs["vector"][1]>64
        cold=new_translations()
        frozen=deepcopy(state)
        cold._validate_factor_state(2,3,state,guard)
        try:cold.factor_page(2,3,state,lambda:(_ for _ in ()).throw(RuntimeError("translation guard")),units=1)
        except RuntimeError:pass
        else:raise AssertionError("translation guard not honored")
        assert state==frozen
        final,w,done=cold.factor_page(2,3,state,guard,units=10000)
        assert done and final is None and w is not None
        assert w["messages_refs"][0]["vector"][1]==88
        expected=cold.oracle_physical(2,3,guard)
        assert cold._materialize_factor_witness(w,guard)==expected
        legacy=deepcopy(w)
        legacy["messages_refs"][0]=list(cold._translation_items(w["messages_refs"][0],guard))
        assert cold._materialize_factor_witness(legacy,guard)==expected
        assert max(p.stat().st_size for p in Path(directory).glob("*.json"))<=512
        cp,branches,finished=cold.shared_page(w,None,guard,units=31)
        assert len(branches)==31 and not finished
        radix_state=unseal(cp)
        assert "prefix_refs" in radix_state and "prefixes" not in radix_state
        assert len(radix_state["prefix_refs"])==1 and radix_state["prefix_refs"][0][1]==88
        assert max(p.stat().st_size for p in Path(directory).glob("*.json"))<=512
        forged_radix=deepcopy(radix_state)
        forged_radix["prefix_refs"][0][1]+=1
        try:new_translations().shared_page(w,seal(forged_radix),guard,units=1)
        except ValueError:pass
        else:raise AssertionError("re-sealed association radix reference accepted")
        # A previous inline-prefix checkpoint is still accepted and migrated
        # after its full materialized prefix is checked against the vector.
        legacy_cursor=deepcopy(radix_state)
        legacy_cursor["prefixes"]=[list(cold._vector_items(root,guard)) for root in radix_state["prefix_refs"]]
        del legacy_cursor["prefix_refs"]
        legacy_cursor=seal(legacy_cursor)
        resumed=new_translations()
        migrated,tail,finished=resumed.shared_page(w,legacy_cursor,guard,units=100)
        assert finished and "prefix_refs" in unseal(migrated) and "prefixes" not in unseal(migrated)
        assert len(branches+tail)==88
        assert branches+tail==list(resumed.shared_branches(legacy,guard))
        damaged=deepcopy(w);damaged["messages_refs"][0]["vector"][1]+=1
        try:new_translations()._validate_physical_factors(2,3,damaged,guard)
        except ValueError:pass
        else:raise AssertionError("false vector cardinality accepted")
    # A single warm solver may check each certificate row at generation,
    # active-prefix validation, and page flush, but never repeatedly replay
    # every completed pair on every subsequent batch.
    counted=EnumeratedUV(scope,join_rows,points,bound=3,miss=0,physical=True)
    counts={}
    original=counted._certify_pair
    def track(i,accepted,guard):
        counts[i]=counts.get(i,0)+1
        return original(i,accepted,guard)
    counted._certify_pair=track
    cp_counted=counted.initial()
    while True:
        cp_counted,done=counted.batch(cp_counted,guard,1)
        if done:break
    assert set(counts)==set(range(counted.total)) and max(counts.values())<=3,counts
    counted.terminal_certificate(cp_counted,guard)
    assert max(counts.values())<=3
    # Directly enumerate every valid offset and verify one of the first
    # miss+1 distinct codes must be retained.
    for miss in (0,1):
        g=[10,12,13,14,15][:3+miss]
        for c in range(-10,30):
            kept=[x for x in g if x-c in {2*q+3*r for q,r in points}]
            if len(g)-len(kept)<=miss:
                assert any(x in kept for x in g[:miss+1])
    # A fully re-sealed but mathematically false legacy terminal state must fail.
    legacy=ResumableUV(scope,rows,points,bound=3,miss=0)
    body=unseal(legacy.initial())
    body.update(cursor=legacy.total,divisibility=0,span=0,geometry=legacy.total,checked=0,
                status="impossible_in_box",witness=None)
    try:legacy.validate(seal(body),guard)
    except ValueError:pass
    else:raise AssertionError("re-sealed false legacy finished state accepted")
    # Same adversarial shape for codec 3, including global-association mode.
    codec3=EnumeratedUV(scope,rows,points,bound=3,miss=0,physical=True,shared=False)
    body=unseal(codec3.initial())
    body.update(cursor=codec3.total,divisibility=0,span=0,geometry=codec3.total,
                accepted=[],pending=None,status="impossible_in_box")
    try:codec3.validate(seal(body),guard)
    except ValueError:pass
    else:raise AssertionError("re-sealed false codec3 finished state accepted")
    # A re-sealed factor cursor cannot claim rows it never indexed.
    paged=EnumeratedUV(scope,rows,points,bound=3,miss=0,physical=True)
    cp=paged.initial();pending=False
    for _ in range(10000):
        cp,done=paged.batch(cp,guard,1)
        state=deepcopy(unseal(cp))
        if state["pending"] and state["pending"].get("phase")=="factors":
            state["pending"]["state"]["row"]+=1
            try:paged.validate(seal(state),guard)
            except ValueError:pending=True
            else:raise AssertionError("re-sealed incomplete factor prefix accepted")
            break
        if done:break
    assert pending
    changed=EnumeratedUV(scope,rows,points,bound=2,miss=0,physical=True)
    try:changed.validate(cp,guard)
    except ValueError:pass
    else:raise AssertionError("checkpoint accepted after coefficient-domain change")
    print("MIX25l miss+1, repeated-code budget, global-join negative and re-sealed terminal rejection: OK")

if __name__=="__main__":paging_main()