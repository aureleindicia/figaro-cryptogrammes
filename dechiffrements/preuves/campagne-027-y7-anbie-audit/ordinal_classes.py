"""Anbie: exact conditional ordinal-class model, not plaintext discovery by score.
Reserve CNAOIT/NBSOE. Never use ALICE or HENRI. No correction of printed V.
"""
from pathlib import Path
import ast,json,itertools,functools,collections,string,hashlib
P=Path(__file__).parent
src=P.parent/'campagne-026-y7-anbie/verify.py'
# Copy only the frozen 026 literal assignments, never rerun its test.
data={}
for node in ast.parse(src.read_text()).body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('k','words','marks','hyp'):
        try:data[node.targets[0].id]=ast.literal_eval(node.value)
        except (ValueError,TypeError):pass
k=data['k'];words=data['words'];marks=data['marks'];hyp=data['hyp']
assert words[5:7]==['CNAOIT','NBSOE'] and words[1][-1]=='V'
training=[(c,m,p,i,j) for i in range(5) for j,(c,m,p) in enumerate(zip(words[i],marks[i],hyp[i]))]
held=[list(zip(words[i],marks[i])) for i in (5,6)]
assert all(len(w)==len(m) for w,m in zip(words,marks))
def build(orientation,default_first,mode):
    # Frozen forward map itself is conditional historical crib evidence.
    fixed=collections.defaultdict(set)
    for p,c in k.items():fixed[c].add(p)
    req=collections.defaultdict(list);conflicts=[]
    for c,m,p,i,j in training:
        if p in k and k[p]!=c:
            conflicts.append(dict(word=i,pos=j,cipher=c,plain=p,expected=k[p]))
            if mode=='leave_conflict_unlabelled':continue
            if mode!='single_N_alias' or (p,c)!=('N','V'):
                return {'feasible':False,'conflicts':conflicts}
        fixed[c].add(p);req[c].append((m or (1 if default_first else 0),p))
    assert conflicts==[dict(word=1,pos=4,cipher='V',plain='N',expected='O')]
    # All printed symbols in reserved groups are required to have an inverse.
    classes=sorted(set(fixed)|{c for w in held for c,m in w}|{c for c,m,p,i,j in training})
    unknown=sorted(set(string.ascii_uppercase)-set().union(*fixed.values()))
    bits={p:1<<i for i,p in enumerate(unknown)};U=1<<len(unknown)
    def ordered(c,mask):
        s=fixed[c]|{p for p,v in bits.items() if mask&v}
        return tuple(sorted(s,reverse=orientation==-1))
    def allowed(c,mask,extra=()):
        z=ordered(c,mask)
        return bool(z) and all(p in z and (m==0 or len(z)>=m and z[m-1]==p) for m,p in (*req[c],*extra))
    opts={c:[m for m in range(U) if allowed(c,m)] for c in classes}
    if any(not opts[c] for c in classes):
        return dict(feasible=False,orientation=orientation,default_first=default_first,mode=mode,empty_classes=[c for c in classes if not opts[c]],conflicts=conflicts,unknown=unknown)
    @functools.lru_cache(None)
    def count(extra):
        ex=collections.defaultdict(list)
        for c,m,p in extra:ex[c].append((m,p))
        choices={c:[m for m in opts[c] if allowed(c,m,ex[c])] for c in classes}
        order=sorted(classes,key=lambda c:len(choices[c]))
        @functools.lru_cache(None)
        def rec(i,used):
            if i==len(order):return 1
            return sum(rec(i+1,used|m) for m in choices[order[i]] if not used&m)
        return rec(0,0)
    total=count(())
    if not total:return dict(feasible=False,orientation=orientation,default_first=default_first,mode=mode,conflicts=conflicts,unknown=unknown)
    def constraint(c,m,p):return (c,m or (1 if default_first else 0),p)
    def domains(w):
        return [''.join(p for p in string.ascii_uppercase if count((constraint(c,m,p),))) for c,m in w]
    def candidates(w):
        dom=domains(w);valid=[]
        for chars in itertools.product(*dom):
            extra=tuple(sorted(set(constraint(c,m,p) for (c,m),p in zip(w,chars))))
            if count(extra):valid.append(''.join(chars))
        return dom,valid
    def witness(w,plain):
        extra=tuple(sorted(set(constraint(c,m,p) for (c,m),p in zip(w,plain))))
        if not count(extra):return None
        ex=collections.defaultdict(list)
        for c,m,p in extra:ex[c].append((m,p))
        choices={c:[m for m in opts[c] if allowed(c,m,ex[c])] for c in classes}
        order=sorted(classes,key=lambda c:len(choices[c]))
        def rec(i,used,ans):
            if i==len(order):return ans.copy()
            c=order[i]
            for m in choices[c]:
                if used&m:continue
                ans[c]=ordered(c,m);r=rec(i+1,used|m,ans)
                if r is not None:return r
            return None
        ans=rec(0,0,{})
        assert ans is not None
        # Independently check all class memberships, ordinals and exact printed
        # ciphertext including superscript. Unmarked optional permits ambiguity.
        reverse=collections.defaultdict(set)
        for c,ps in ans.items():
            for p in ps:reverse[p].add(c)
        assert all(cs=={'O','V'} and p=='N' and mode=='single_N_alias' or len(cs)==1 for p,cs in reverse.items())
        assert all(c in reverse[p] and (m==0 and not default_first or ans[c][(m or 1)-1]==p) for (c,m),p in zip(w,plain))
        return {c:''.join(ps) for c,ps in sorted(ans.items())}
    result=[]
    tests=[['CRAINS','FRANCS','GRANDS','CRANTS','GRANCS'],['LIGNE','SIGNE','DIGNÉ','RIENS']]
    for w,words_to_test in zip(held,tests):
        dom,vs=candidates(w)
        result.append(dict(cipher=''.join(c for c,m in w),marks=[m for c,m in w],domains=dom,count=len(vs),strings=vs,
                           candidate_checks={p:witness(w,p) for p in words_to_test if len(p)==len(w)}))
    return dict(feasible=True,orientation=orientation,default_first=default_first,mode=mode,partial_class_completions=total,unknown=unknown,conflicts=conflicts,reserved=result)
out=[]
for mode in ('strict_all','leave_conflict_unlabelled','single_N_alias'):
    for orient in (1,-1):
        for default in (False,True):
            z=build(orient,default,mode)
            z.update(mode=mode,orientation=orient,default_first=default)
            out.append(z)
print('ANBIE_JSON='+json.dumps(dict(models=out,source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
    limits='Every training plaintext is conditional, not a confirmed label. Unmarked V remains literal; omission of its proposed plaintext label is not correction. Class completion counts leave unobserved letters unassigned. Reserved ciphertext groups are not independent labelled plaintext. Exact re-encryption is conditional; no catalogue promotion.'),ensure_ascii=False))
