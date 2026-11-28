"""Anbie phrase-key, preregistered 5ce4ee5c. No VTA, no catalog inputs.
Frozen table and printed marks extracted from 026 without running it.
"""
import ast,collections as C,itertools as I,string,json,hashlib,random,time,resource
from pathlib import Path
P=Path(__file__).parent
src=P.parent/'campagne-026-y7-anbie/verify.py'
d={}
for node in ast.parse(src.read_text()).body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('k','words','marks','hyp'):
        try:d[node.targets[0].id]=ast.literal_eval(node.value)
        except (ValueError,TypeError):pass
k,words,marks,hyp=(d[x] for x in ('k','words','marks','hyp'))
alpha=string.ascii_uppercase
prefix='ALICEESTBIENMONGENTIL'
assert len(prefix)==21 and len(k)==15
assert all(prefix[alpha.index(p)]==c for p,c in k.items())
pred={p:c for p,c in zip(alpha,prefix) if p not in k}
assert pred==dict(B='L',C='I',G='S',H='T',K='E',Q='E')
# Material symbols including the V, excluding the signature from constraints.
need=C.Counter()
for w,mm in zip(words[:7],marks[:7]):
    for c,m in zip(w,mm):need[c]=max(need[c],m or 1)
have=C.Counter(prefix)
missing=sorted((need-have).elements())
def key_for(abc,suffix):return dict(zip(abc,prefix+suffix))
def inv(f):
    b=C.defaultdict(list)
    for p,c in f.items():b[c].append(p)
    return b
def masked(b,w):
    return ''.join(x[0] if len(x)==1 else '['+''.join(x)+']' if x else '?' for c in w for x in [b.get(c,[])])
def crib_constraints(f,b,order,omit_conflict):
    labels=C.defaultdict(dict)
    for i in range(5):
        for j,(c,m,p) in enumerate(zip(words[i],marks[i],hyp[i])):
            if omit_conflict and (i,j)==(1,4):continue
            if f.get(p)!=c:return False
            if m:
                if order=='ascending' and (len(b[c])<m or b[c][m-1]!=p):return False
                if order=='descending' and (len(b[c])<m or b[c][-m]!=p):return False
                if order=='arbitrary':
                    if (m in labels[c] and labels[c][m]!=p) or any(t!=m and q==p for t,q in labels[c].items()):return False
                    labels[c][m]=p
    return True
def domains_for(b,w,mm,labels=None):
    labels=labels or {}
    return [b[c] if not m else ([labels[c][m]] if m in labels.get(c,{}) else [p for p in b[c] if p not in labels.get(c,{}).values()]) for c,m in zip(w,mm)]
def verify_roundtrip(f,b):
    # Every candidate inverse character must re-encrypt to original glyph.
    for w in words:
        for c in w:
            assert b.get(c)
            assert all(f[p]==c for p in b[c])
def stats_for(abc):
    n=len(abc)-len(prefix)
    assert n in (4,5)
    assert len(missing)==4,missing
    tails=set()
    for extra in I.product(alpha,repeat=n-len(missing)):
        tails.update(''.join(p) for p in I.permutations(missing+list(extra)))
    counts=C.Counter()
    unions={w:[set() for _ in w] for w in ['TEONB','ANBIE','IC','LNACI','MNOEV','CNAOIT','NBSOE']}
    by_word=C.defaultdict(set)
    examples=[]
    for tail in sorted(tails):
        f=key_for(abc,tail);b=inv(f)
        assert all(len(b[c])>=m for c,m in need.items())
        verify_roundtrip(f,b)
        counts['material_compatible']+=1
        for order in ['ascending','descending','arbitrary']:
            if crib_constraints(f,b,order,False):counts[order+'_all']+=1
            if crib_constraints(f,b,order,True):
                counts[order+'_leave_V_unlabelled']+=1
                if order=='arbitrary':
                    if len(examples)<8:examples.append(tail)
                    # Stable labels from the non-conflicting conditional cribs.
                    labels=C.defaultdict(dict)
                    for i in range(5):
                        for j,(c,m,p) in enumerate(zip(words[i],marks[i],hyp[i])):
                            if (i,j)==(1,4):continue
                            if m:labels[c][m]=p
                    for w in unions:
                        mm=marks[words.index(w)] if w in words and w!='ANBIE' else [0]*len(w)
                        dom=domains_for(b,w,mm,labels)
                        for pos,ps in enumerate(dom):unions[w][pos].update(ps)
                        if w in ['CNAOIT','NBSOE','MNOEV','IC','LNACI']:
                            for s in I.product(*dom):
                                by_word[w].add(''.join(s))
    return {'alphabet':abc,'material_tail_count':len(tails),'counts':dict(counts),'examples':examples,
            'conditional_arbitrary_domains':{w:[''.join(sorted(x)) for x in ds] for w,ds in unions.items()},
            'conditional_arbitrary_candidate_counts':{w:len(s) for w,s in by_word.items()},
            'conditional_arbitrary_candidates':{w:sorted(s) for w,s in by_word.items()}}
def natural_tail(abc,tail):
    f=key_for(abc,tail);b=inv(f)
    return {'tail':tail,'missing_material':{c:m-len(b[c]) for c,m in need.items() if len(b[c])<m},
            'unmarked_projections':{w:masked(b,w) for w in ['TEONB','ANBIE','IC','LNACI','MNOEV','CNAOIT','NBSOE']}}
def fit(s):return sum(s[alpha.index(p)]==c for p,c in k.items())
random.seed(18820402)
controls=[]
for _ in range(20000):
    s=list(prefix);random.shuffle(s);controls.append(fit(s))
out={'prefix':prefix,'mask':''.join(k.get(p,'?') for p in alpha),'known_matches':fit(prefix),'new_predictions':pred,
     'material_required_counts':dict(sorted(need.items())),'prefix_missing_symbols':missing,
     'tails':[stats_for(alpha),stats_for(alpha.replace('W',''))],
     'natural_tails':[natural_tail(alpha,t) for t in ['COEUR','BIJOU','AMOUR']]+[natural_tail(alpha.replace('W',''),'ANGE')],
     'controls':{'rotation_matches':[fit(prefix[i:]+prefix[:i]) for i in range(1,len(prefix))],
                 'reversed_matches':fit(prefix[::-1]),'shuffle_match_histogram':dict(sorted(C.Counter(controls).items())),'not_a_discovery_p_value':True},
     'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'source_bytes':src.stat().st_size,
     'limitations':'Prefix chosen by reading known conditional table, not a blind test. All plaintext cribs remain conditional. No full phrase, ordinal convention, or independently confirmed plaintext yet.'}
out['rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
print('ANBIE_PHRASE_JSON='+json.dumps(out,ensure_ascii=False,sort_keys=True))
