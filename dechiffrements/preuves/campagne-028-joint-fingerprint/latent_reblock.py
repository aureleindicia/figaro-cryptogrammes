"""Latent page-boundary solver for Brachet's actual ordinal register.
All lexical anchors are conditional hypotheses; none are required.
Chronological training only; holdout capacities are checked without refitting.
"""
from pathlib import Path
import csv,re,json,random,collections,math,hashlib
P=Path(__file__).parent
D=P.parent/'campagne-026-affine-historique'
def load(names,pair):
    out=[]
    for f in names:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ts=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            out.append((r['image'],[tuple(map(int,t.split(','))) if pair else divmod(int(t),100) for t in ts]))
    return out
def rank(n):
    assert '0' not in str(n)
    return sum((int(c)-1)*9**j for j,c in enumerate(str(n)[::-1]))
def unrank(n):
    a=[]
    for _ in range(5):n,r=divmod(n,9);a.append(str(r+1))
    assert n==0
    return int(''.join(reversed(a)))
# Incomplete numbered stems are genuine source slots, not expanded words.
SOURCE={12984:'Aim-',12987:'Aimant',12989:'Aimatiser',12991:'Aimer',14623:'Attel-',14627:'Attend.',14628:'Attendr-',14629:'Attendre',14631:'Attendrir',14895:'Avec',19248:'Cœur',35846:'Lundi',39962:'Pens-',39965:'Pensée',39966:'Penser',46653:'Samedi',47274:'Seul',47275:'Seule',47276:'Seulement',47969:'Supplier',47977:'Supposer',47993:'Surannée',49883:'Vénerie',49899:'Venir',51255:'Vie',51266:'Viendrai',51514:'Voir',51518:'Voisin',51521:'Voisine',51524:'Voiture',51592:'Votre',51594:'Voué',51595:'Vouée',51598:'Vouloir',51612:'Vous'}
A={(10,51):[12991,12984],(28,11):[14629,14627,14628],(33,27):[14895],(74,21):[19248],(388,4):[51514],(391,23):[51592]}
B={(10,26):[12991,12984],(55,21):[14629,14627,14628],(137,20):[19248],(405,28):[35846],(496,11):[39966,39965,39962],(609,11):[46653],(624,24):[47274,47275],(648,14):[47969],(695,36):[49899,51266],(701,19):[51255],(708,30):[51612]}
def bounds(rows,pmax):
    m=[1]*(pmax+1);m[0]=0
    for _,cs in rows:
        for p,q in cs:
            assert 0<p<=pmax and q>0
            m[p]=max(m[p],q)
    b=[0]*(pmax+1)
    for p in range(1,pmax+1):b[p]=b[p-1]+m[p-1]
    return m,b
def base(c,m,b,orient):
    p,q=c
    return b[p]+q-1 if orient==1 else b[p]+m[p]-q
def feasible(path,m,b,N,orient,start):
    S=N-b[-1]-m[-1]
    last=-1;prev=None;fixed={}
    for c,n in path:
        p=c[0];d=rank(n)-rank(start)-base(c,m,b,orient)
        if not 0<=d<=S or d<last or (p==prev and d!=last):return None
        fixed[p]=d;last=d;prev=p
    return fixed
def check_physical(path,m,b,N,orient,start,rows):
    fixed=feasible(path,m,b,N,orient,start)
    if fixed is None:return False
    # Construct explicit ordered disjoint page intervals, independent of CSP iteration.
    slack=0;ends=[];starts=[]
    for p in range(1,len(m)):
        if p in fixed:slack=fixed[p]
        if orient==1:starts.append(b[p]+slack)
        else:ends.append(b[p]+m[p]-1+slack)
    if orient==1:ends=[x-1 for x in starts[1:]]+[N-1]
    else:starts=[0]+[x+1 for x in ends[:-1]]
    assert all(0<=l<=r<N and r-l+1>=m[i] for i,(l,r) in enumerate(zip(starts,ends),1))
    assert all(ends[i]<starts[i+1] for i in range(len(ends)-1))
    def enc(c):
        p,q=c
        return starts[p-1]+q-1 if orient==1 else ends[p-1]-q+1
    assert all(enc(c)==rank(n)-rank(start) for c,n in path)
    cs={c for _,v in rows for c in v}
    rr={enc(c):c for c in cs};assert len(rr)==len(cs)
    for r,(p,q) in rr.items():
        assert starts[p-1]<=r<=ends[p-1]
        assert q==(r-starts[p-1]+1 if orient==1 else ends[p-1]-r+1)
        assert rank(unrank(r+rank(start)))==r+rank(start)
    return True
def enumerate_paths(dom,m,b,N,o,start):
    anchors=sorted(dom.items());S=N-b[-1]-m[-1]
    def visit(i,path,last,prev,w):
        if i==len(anchors):yield tuple(path),w;return
        c,ns=anchors[i];p=c[0]
        yield from visit(i+1,path,last,prev,w)
        for n in ns:
            d=rank(n)-rank(start)-base(c,m,b,o)
            if 0<=d<=S and d>=last and (p!=prev or d==last):
                yield from visit(i+1,path+[(c,n)],d,p,w*3/len(ns))
    yield from visit(0,[],0,None,1.)
def best_dp(dom,m,b,N,o,start):
    # Independent optimization on pages: each feasible slack satisfies a subset
    # of anchors; an unanchored page can be skipped.
    S=N-b[-1]-m[-1];groups=collections.defaultdict(list)
    for c,ns in dom.items():groups[c[0]].append((c,ns))
    states={0:0}
    for p,items in sorted(groups.items()):
        opts=collections.Counter()
        for c,ns in items:
            for d in {rank(n)-rank(start)-base(c,m,b,o) for n in ns}:
                if 0<=d<=S:opts[d]+=1
        ns=dict(states)
        for d,k in opts.items():
            vals=[v for s,v in states.items() if s<=d]
            if vals:ns[d]=max(ns.get(d,0),max(vals)+k)
        states=ns
    return max(states.values())
def run(tr,te,dom,o,start):
    train_codes={c for _,cs in tr for c in cs};held_codes={c for _,cs in te for c in cs}
    Pmax=max(p for p,q in train_codes);assert all(p<=Pmax for p,q in held_codes)
    dom={c:v for c,v in dom.items() if c in train_codes}
    m,b=bounds(tr,Pmax);mf,bf=bounds(tr+te,Pmax)
    N=rank(51851)-rank(start)+1
    paths=list(enumerate_paths(dom,m,b,N,o,start))
    best=max(len(p) for p,w in paths);assert best==best_dp(dom,m,b,N,o,start)
    winners=[p for p,w in paths if len(p)==best]
    assert all(check_physical(p,m,b,N,o,start,tr) for p in winners)
    total=sum(w for p,w in paths)
    mass={str(c):sum(w for p,w in paths if any(k==c for k,n in p))/total for c in dom}
    # Freeze all maximum-support explanations and their conditional source-rank ranges.
    # Actual held code identities can be queried; no held lexical labels are used.
    frozen=[]
    for c in sorted(held_codes-set(dom)):
        p,q=c;lo=[];hi=[]
        for path in winners:
            fixed=feasible(path,m,b,N,o,start)
            left=max((d for k,d in fixed.items() if k<=p),default=0)
            right=min((d for k,d in fixed.items() if k>=p),default=N-b[-1]-m[-1])
            l=base(c,m,b,o)+left;h=base(c,m,b,o)+right
            lo.append(l);hi.append(h)
        # q exceeding the training rank bound means exact slot existence is not yet demonstrated.
        if q<=m[p] and min(lo)==max(hi):
            n=unrank(min(lo)+rank(start))
            frozen.append(dict(coord=c,source_code=n,entry=SOURCE.get(n),new_code=c not in train_codes))
    survivors=[p for p in winners if feasible(p,mf,bf,N,o,start) is not None]
    assert all(check_physical(p,mf,bf,N,o,start,tr+te) for p in survivors)
    rng=random.Random(28032);null=[]
    keys=list(dom);vals=list(dom.values())
    for _ in range(2000):
        v=vals.copy();rng.shuffle(v)
        null.append(best_dp(dict(zip(keys,v)),m,b,N,o,start))
    return dict(orientation=o,source_start=start,source_size=N,train_ads=len(tr),held_ads=len(te),train_slots=b[-1]+m[-1],full_slots=bf[-1]+mf[-1],anchors=len(dom),feasible_explanations=len(paths),maximum_anchors=best,optimal_explanations=len(winners),surviving_held_capacity=len(survivors),example=[(c,n,SOURCE[n]) for c,n in winners[0]],all_maximum_assignments=[[(c,n,SOURCE[n]) for c,n in p] for p in winners],conditional_anchor_mass=mass,forced_held=frozen,negative_permutation_mean=sum(null)/len(null),negative_max=max(null),negative_p=(1+sum(x>=best for x in null))/(len(null)+1))
a=load(['5225-444-transcriptions.tsv'],False);b=load(['77-90-transcriptions.tsv'],False);n=load(['livre-1892-1893.tsv'],True)
assert len(a+b)==32 and len(n)==49
assert all(not any(x in r[0] for x in ('VTA','18781010','18790114','18781226-Valentin')) for r in a+b+n)
# First page is cropped: 12111 inferred from continuity with 12134 and 12157;
# old 11111 lower limit retained as a deliberately permissive sensitivity case.
out={f:[run(tr,te,dom,o,start) for o in (1,-1) for start in (12111,11111)] for f,tr,te,dom in [('numeric',a,b,B),('no1',n[:37],n[37:],A)]}
out['limits']='All candidate lexical anchors are retrospective and optional. Weighted mass is a conditional mixture with arbitrary odds 3:1, not probability of truth. No held plaintext labels. Direct source identification not established. Permutations test only structural compatibility of selected hypotheses.'
print('LATENT_JSON='+json.dumps(out,ensure_ascii=False))
