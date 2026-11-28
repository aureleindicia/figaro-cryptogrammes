"""Order-preserving thinning of a physical historical register.
Unlike latent_reblock.py this model can omit arbitrary source entries, not add
entries or reorder them. Exact inequalities are necessary and sufficient on
the declared finite minimum-page layout. Independent constructive verifier.
"""
from pathlib import Path
import ast,csv,re,itertools,json,random,collections,hashlib
P=Path(__file__).parent;D=P.parent/'campagne-026-affine-historique'
# Reuse only immutable data declarations, not the previous experiment.
tree=ast.parse((P/'latent_reblock.py').read_text())
data={}
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('SOURCE','A','B'):
        data[node.targets[0].id]=ast.literal_eval(node.value)
SOURCE,A,B=(data[k] for k in ('SOURCE','A','B'))
def rank(n):
    assert '0' not in str(n)
    v=0
    for ch in str(n):v=v*9+int(ch)-1
    return v
def unrank(v):
    a=[]
    for _ in range(5):v,r=divmod(v,9);a.append(str(r+1))
    assert v==0
    return int(''.join(reversed(a)))
START=rank(12111);END=rank(51851);N=END-START+1
def load(files,pair):
    out=[]
    for f in files:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ts=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            out.append((r['image'],[tuple(map(int,t.split(','))) if pair else divmod(int(t),100) for t in ts]))
    return out
def layout(rows,pmax,ori):
    m=[1]*(pmax+1);m[0]=0
    for _,cs in rows:
        for p,q in cs:m[p]=max(m[p],q)
    base=[0]*(pmax+1)
    for p in range(1,pmax+1):base[p]=base[p-1]+m[p-1]
    def pos(c):
        p,q=c
        assert 1<=q<=m[p]
        return base[p]+(q-1 if ori==1 else m[p]-q)
    return m,base[-1]+m[-1],pos
def feasible(path,size,pos):
    slack=-1
    for c,n in sorted(path,key=lambda z:pos(z[0])):
        x=rank(n)-START-pos(c)
        if not 0<=x<=N-size or x<slack:return False
        slack=x
    return True
def constructive(path,m,size,pos,rows,ori):
    # Independent verifier: explicitly construct a retained source list using
    # every anchor and one slot per required rank. No equality oracle reused.
    anchors={pos(c):rank(n)-START for c,n in path}
    seq=[];last=-1
    for i in range(size):
        x=anchors.get(i,last+1)
        if x<=last or x>=N:return False
        seq.append(x);last=x
    lookup={}
    off=0
    for p,L in enumerate(m[1:],1):
        for q in range(1,L+1):
            idx=off+(q-1 if ori==1 else L-q)
            lookup[(p,q)]=seq[idx]
        off+=L
    assert off==size and len(set(lookup.values()))==size
    back={v:k for k,v in lookup.items()}
    for _,cs in rows:
        for c in cs:
            assert back[lookup[c]]==c and rank(unrank(lookup[c]+START))==lookup[c]+START
    assert all(lookup[c]==rank(n)-START for c,n in path)
    return True
def all_paths(dom,size,pos):
    keys=sorted(dom,key=pos)
    for vals in itertools.product(*([None]+dom[c] for c in keys)):
        path=tuple((c,n) for c,n in zip(keys,vals) if n is not None)
        if feasible(path,size,pos):yield path
def bounds_for(c,path,size,pos):
    i=pos(c);z=[(pos(k),rank(n)-START) for k,n in path]
    if any(k==i for k,n in z):
        x=next(n for k,n in z if k==i);return x,x
    lo=max([i]+[n+i-k for k,n in z if k<i])
    hi=min([N-size+i]+[n-(k-i) for k,n in z if k>i])
    return lo,hi
def merged(intervals):
    out=[]
    for a,b in sorted(intervals):
        if a>b:continue
        if not out or a>out[-1][1]+1:out.append([a,b])
        else:out[-1][1]=max(out[-1][1],b)
    return out
def run(tr,te,dom,ori):
    train_codes={c for _,cs in tr for c in cs};held_codes={c for _,cs in te for c in cs}
    pmax=max(p for p,q in train_codes)
    assert all(p<=pmax for p,q in held_codes)
    m,size,pos=layout(tr,pmax,ori);mf,sizef,posf=layout(tr+te,pmax,ori)
    dom={c:d for c,d in dom.items() if c in train_codes}
    paths=list(all_paths(dom,size,pos));best=max(map(len,paths))
    winners=[p for p in paths if len(p)==best]
    assert all(constructive(p,m,size,pos,tr,ori) for p in winners)
    survivors=[p for p in winners if feasible(p,sizef,posf)]
    assert all(constructive(p,mf,sizef,posf,tr+te,ori) for p in survivors)
    # Freeze conditional predicted domains before using held capacities: all
    # possible source ranks in the minimal training layout, union over winners.
    # For q beyond observed training rank, do not call it a prediction.
    pred=[]
    for c in sorted(held_codes-set(dom)):
        if c[1]>m[c[0]]:continue
        iv=merged([bounds_for(c,p,size,pos) for p in winners])
        count=sum(b-a+1 for a,b in iv)
        if any(c[0]==k[0] for k in dom) or count<=100:
            pred.append(dict(coord=c,new_code=c not in train_codes,count=count,
              source_intervals=[[unrank(a+START),unrank(b+START)] for a,b in iv],
              documented_entries=[(n,w) for n,w in SOURCE.items() if any(a<=rank(n)-START<=b for a,b in iv)]))
    # Exact feasibility of previously proposed lexical alternatives, not labels.
    conditional={(648,21):[47977],(648,35):[47993],(695,21):[49883,49926],(624,25):[47275],(388,8):[51524],(391,25):[51598],(271,12):[39965]}
    extra=[]
    for c,ns in conditional.items():
        if c not in held_codes:continue
        for n in ns:
            extra.append(dict(coord=c,source_code=n,
                 compatible=sum(feasible(p+((c,n),),sizef,posf) for p in survivors),
                 witnesses=[im for im,cs in te if c in cs]))
    # Conditional lower bound on omitted entries between same-page anchors,
    # for explicit prior pairs. A negative result refutes deletion-only
    # conditional on both anchors and orientation.
    local=[]
    for c1,n1,c2,n2 in [((648,14),47969,(648,21),47977),((648,14),47969,(648,35),47993),
                         ((388,4),51514,(388,8),51524),((391,23),51592,(391,25),51598),
                         ((695,36),49899,(695,21),49926),((624,24),47274,(624,25),47275)]:
        if c1 not in train_codes or c2 not in held_codes:continue
        ds=(rank(n2)-rank(n1))* (1 if posf(c2)>posf(c1) else -1)
        dc=abs(posf(c2)-posf(c1))
        local.append(dict(a=c1,b=c2,source_gap=ds,cipher_gap=dc,minimum_omissions=ds-dc,possible=ds>=dc))
    return dict(orientation=ori,train_ads=len(tr),held_ads=len(te),min_slots_training=size,min_slots_full=sizef,
        anchor_count=len(dom),feasible_partial_assignments=len(paths),best=best,winners=len(winners),survive_held_capacity=len(survivors),
        conditional_predictions=pred,conditional_extra=extra,local_gap_certificates=local)
a=load(['5225-444-transcriptions.tsv'],False);b=load(['77-90-transcriptions.tsv'],False);n=load(['livre-1892-1893.tsv'],True)
assert len(a+b)==32 and len(n)==49 and sum(len(cs) for _,cs in a+b+n)==890
assert all(not any(x in r[0] for x in ('VTA','18781010','18790114','18781226-Valentin')) for r in a+b+n)
result={f:[run(tr,te,dom,o) for o in (1,-1)] for f,tr,te,dom in [('numeric',a,b,B),('no1',n[:37],n[37:],A)]}
result['limits']='Deletion-only subsequence on minimum-size page layout. Unknown lexical labels; all anchors and extra glosses retrospective and conditional. Predicted rank domains from training layout, not unique full page layout. No source attribution.'
print('THIN_JSON='+json.dumps(result,ensure_ascii=False))
