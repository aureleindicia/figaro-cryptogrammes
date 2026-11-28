"""Remote CPU only. Exact rank-constrained optimization on two frozen cribs.
All plaintext assumptions explicit; no lexical discovery p-values."""
import collections as C, functools as F, itertools as I, json, string, time
from pathlib import Path
ABC=string.ascii_uppercase
PREFIX="ALICEESTBIENMONGENTIL"
A25=ABC.replace("W","")
REF=dict(zip(A25,PREFIX+"CHOU"))
FIRST="TEONB IC IABMENAB INLINLNT EI IE TENAB EBCENE IE GNELNE IE OAB GAT NE TNL MACAME LNACI EO CEMAOCE NEGNOCT MNB CE TLBIE ANBIE".split()
P1="HENRI ? TAIMERAI TOUJOURS ET JE SERAI FIDELE JE PLEURE JE NAI PAS LE SOU MADAME ? EN DEMANDE REPONDS MOI DE SUITE ALICE".split()
SECOND="GAT MNOEV EINBNE INLIE TLBI CNAOIT NBSOE ANBIE".split()
MARKS=[[0,0,2],[0,2,2,0,0],[0,0,3,0,3,0],[0,2,2,3,0],[0,0,2,3],[2,3,0,0,0,2],[0]*5,[0]*5]
P2="PAS MOYEN ECRIRE TOUTE SUIT FRANCS LIGNE ALICE".split()
def observations(francs, first_ic=None):
    rows=[]
    for i,(w,p) in enumerate(zip(FIRST,P1)):
        if p=="?" and i==1 and first_ic:p=first_ic
        if p=="?":continue
        assert len(w)==len(p)
        rows.extend((q,c,0,1,i,j) for j,(q,c) in enumerate(zip(p,w)))
    pp=P2.copy()
    if not francs:pp[5]="VRANCS"
    for i,(w,p,ms) in enumerate(zip(SECOND,pp,MARKS)):
        assert len(w)==len(p)==len(ms)
        rows.extend((q,c,m,2,i,j) for j,(q,c,m) in enumerate(zip(p,w,ms)))
    return rows
def solve(alpha, francs, order, ic=None):
    rows=observations(francs,ic)
    by=C.defaultdict(list)
    for p,c,m,*_ in rows:by[p].append((c,m))
    marked=tuple(sorted({c for p,c,m,*_ in rows if m}))
    idx={c:i for i,c in enumerate(marked)}
    caps=tuple(max(m for p,x,m,*_ in rows if x==c) for c in marked)
    # optimize lexicographically: glyph mismatches, then ordinal mismatches.
    # Restrict to individually minimal glyph errors; this is exact for primary objective.
    # Rank order chosen globally. Unmarked glyph choices are distinct but equivalent for rank.
    seq=alpha if order=="asc" else alpha[::-1]
    opts={}
    min_g=0
    for p in seq:
        v=C.Counter(c for c,m in by[p])
        top=max(v.values(),default=0)
        min_g+=len(by[p])-top
        opts[p]=tuple(c for c in ABC if v[c]==top)
    assert all(p in alpha for p,c,m,*_ in rows)
    @F.lru_cache(None)
    def dp(i,state):
        if i==len(seq):return (0,1,0,"")
        p=seq[i];best=10**9;count=0;distance=10**9;key=""
        for c in opts[p]:
            t=list(state)
            r=0
            if c in idx:
                j=idx[c];r=t[j]+1;t[j]=min(r,caps[j])
            cost=sum(m>0 and (x!=c or m!=r) for x,m in by[p])
            suffix,n,d,k=dp(i+1,tuple(t))
            score=cost+suffix
            dist=d+(REF.get(p,"?")!=c)
            if score<best:
                best,count,distance,key=score,n,dist,c+k
            elif score==best:
                count+=n
                if (dist,c+k)<(distance,key):distance,key=dist,c+k
        return best,count,distance,key
    t=time.monotonic()
    rank,count,distance,key=dp(0,(0,)*len(marked))
    f=dict(zip(seq,key))
    inv={c:[p for p in seq if f[p]==c] for c in ABC}
    err=[{"ad":a,"word":i,"pos":j+1,"plain":p,"printed":c,"encoded":f[p],"mark":m,"rank":inv[f[p]].index(p)+1} for p,c,m,a,i,j in rows if f[p]!=c or m and (m!=inv[f[p]].index(p)+1)]
    assert sum(f[p]!=c for p,c,m,*_ in rows)==min_g
    assert sum(bool(m) and (f[p]!=c or inv[f[p]].index(p)+1!=m) for p,c,m,*_ in rows)==rank
    return dict(alphabet=alpha,francs=francs,order=order,ic=ic,glyph_errors=min_g,rank_errors=rank,optimal_key_count=count,nearest_ref_distance=distance,nearest_key="".join(f[p] for p in alpha),changes={p:[REF.get(p),f[p]] for p in alpha if REF.get(p)!=f[p]},errors=err,states=dp.cache_info().currsize,seconds=time.monotonic()-t)
def context_rules():
    # Does one simple positional feature explain both conflicting mappings, on ALL observed occurrences?
    rows=observations(True)
    out={}
    for name,fn in {
        "ad":lambda p,c,m,a,i,j:(a,),
        "word_position_mod2":lambda p,c,m,a,i,j:(j%2,),
        "word_position_mod3":lambda p,c,m,a,i,j:(j%3,),
        "word_final":lambda p,c,m,a,i,j:(j==len((FIRST if a==1 else SECOND)[i])-1,),
        "marked":lambda p,c,m,a,i,j:(bool(m),),
        "ordinal":lambda p,c,m,a,i,j:(m,),
        "previous_plain":lambda p,c,m,a,i,j:((P1 if a==1 else P2)[i][j-1] if j else "^",),
        "next_plain":lambda p,c,m,a,i,j:((P1 if a==1 else P2)[i][j+1] if j+1<len((P1 if a==1 else P2)[i]) else "$",),
    }.items():
        groups=C.defaultdict(C.Counter)
        for row in rows:groups[(row[0],)+fn(*row)][row[1]]+=1
        errors=sum(sum(v.values())-max(v.values()) for v in groups.values())
        # Leave-one-occurrence-out exact prediction if other rows agree uniquely.
        tested=correct=wrong=0
        for row in rows:
            v=groups[(row[0],)+fn(*row)].copy();v[row[1]]-=1
            q=[x for x,n in v.items() if n>0]
            if len(q)==1:
                tested+=1;correct+=q[0]==row[1];wrong+=q[0]!=row[1]
        out[name]=dict(errors=errors,groups=len(groups),loo_tested=tested,loo_correct=correct,loo_wrong=wrong)
    return out
def main():
    # small synthetic oracle: DP includes all unconstrained letter assignments.
    results=[solve(a,f,o,ic) for a in (A25,ABC) for f in (True,False) for o in ("asc","desc") for ic in (None,"JE")]
    out=dict(assumption="all known proposed words conditional; JE is a separate sensitivity case; rank objective counts mismatches on printed glyph and ordinal",results=results,context_rules=context_rules())
    path=Path("/kaggle/working/anbie_rank_results.json")
    path.write_text(json.dumps(out,indent=2))
    print(json.dumps(out))
if __name__=="__main__":main()
