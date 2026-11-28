"""Remote CPU. Exact marginal counts for the existing optimal-key class; alternate alphabets and independent prediction ledger."""
import collections as C, functools as F, math, string, json
from pathlib import Path
ABC=string.ascii_uppercase
PREFIX="ALICEESTBIENMONGENTIL"
A25=ABC.replace("W","")
FIRST="TEONB IC IABMENAB INLINLNT EI IE TENAB EBCENE IE GNELNE IE OAB GAT NE TNL MACAME LNACI EO CEMAOCE NEGNOCT MNB CE TLBIE ANBIE".split()
P1="HENRI ? TAIMERAI TOUJOURS ET JE SERAI FIDELE JE PLEURE JE NAI PAS LE SOU MADAME ? EN DEMANDE REPONDS MOI DE SUITE ALICE".split()
SECOND="GAT MNOEV EINBNE INLIE TLBI CNAOIT NBSOE ANBIE".split()
MARKS=[[0,0,2],[0,2,2,0,0],[0,0,3,0,3,0],[0,2,2,3,0],[0,0,2,3],[2,3,0,0,0,2],[0]*5,[0]*5]
P2="PAS MOYEN ECRIRE TOUTE SUIT FRANCS LIGNE ALICE".split()
def obs(name=None,je=False,financial=False):
    a=P1.copy()
    if name:a[16]=name
    if je:a[1]="JE"
    b=P2.copy()
    if financial:b[3:5]=["COUTE","HUIT"]
    return [(p,c,m) for ws,ps,ms in ((FIRST,a,[[0]*len(w) for w in FIRST]),(SECOND,b,MARKS)) for w,q,marks in zip(ws,ps,ms) if q!="?" for p,c,m in zip(q,w,marks)]
def marginals(alpha, rows):
    by=C.defaultdict(list)
    for p,c,m in rows:by[p].append((c,m))
    assert set(by)<=set(alpha)
    unseen=sorted(set(alpha)-set(by))
    marked=tuple(sorted({c for p,c,m in rows if m}))
    idx={c:i for i,c in enumerate(marked)}
    caps=tuple(max(m for p,x,m in rows if x==c) for c in marked)
    opts={};g=0
    for p in alpha:
        v=C.Counter(c for c,m in by[p])
        top=max(v.values(),default=0);g+=len(by[p])-top
        opts[p]=[c for c in ABC if v[c]==top]
    def step(p,state,c):
        t=list(state);rank=1
        if c in idx:
            j=idx[c];rank=t[j]+1;t[j]=min(rank,caps[j])
        cost=sum(bool(m) and (c!=x or m!=rank) for x,m in by[p])
        return tuple(t),cost,rank
    @F.lru_cache(None)
    def dp(i,state):
        if i==len(alpha):return 0,1
        p=alpha[i];best=10**9;count=0
        for c in opts[p]:
            t,cost,_=step(p,state,c);d,n=dp(i+1,t);d+=cost
            if d<best:best,count=d,n
            elif d==best:count+=n
        return best,count
    init=(0,)*len(marked);r,total=dp(0,init)
    frontier={init:1};marg={};rank_marg={}
    for i,p in enumerate(alpha):
        nxt=C.Counter();marg[p]=C.Counter();rank_marg[p]=C.Counter()
        for state,n0 in frontier.items():
            optimum,_=dp(i,state)
            for c in opts[p]:
                t,cost,rank=step(p,state,c);d,n=dp(i+1,t)
                if d+cost==optimum:
                    nxt[t]+=n0;marg[p][c]+=n0*n
                    if c in idx:rank_marg[p][f"{c}:{min(rank,caps[idx[c]]+1)}"]+=n0*n
        assert sum(marg[p].values())==total
        frontier=nxt
    assert sum(frontier.values())==total
    return dict(glyph_errors=g,rank_errors=r,count=total,marginals=marg,rank_marginals=rank_marg,unseen=unseen,entropy={p:round(-sum(n/total*math.log2(n/total) for n in v.values()),6) for p,v in marg.items()})
def mapkey(alpha,tail):
    f=dict(zip(alpha,PREFIX+tail));inv=C.defaultdict(list)
    for p,c in f.items():inv[c].append(p)
    return f,inv
def projection(alpha,tail):
    f,b=mapkey(alpha,tail)
    known=obs("BLADT",True)
    errors=[(p,c,m,f[p],b[f[p]].index(p)+1) for p,c,m in known if f[p]!=c or m and b[f[p]].index(p)+1!=m]
    words=["VOUS","VITE","VIENS","VIE","VOIR","AVRIL","VIVRE","VRAI","EXCUSE","EXACT","DEUX","DIX","PRIX","HEUREUX","ADIEUX","SIX","BLADT","BRADT","BLANC","JE","FRANCS","MOYEN","SUITE"]
    return dict(alphabet=alpha,tail=tail,mapping=f,inverse=b,errors=errors,observed_plain=sorted({p for p,c,m in known}),predictions={w:{"glyphs":"".join(f[p] for p in w),"ranks":[b[f[p]].index(p)+1 for p in w]} for w in words if set(w)<=set(alpha)})
def main():
    a=marginals(A25,obs())
    assert a["count"]==682500 and (a["glyph_errors"],a["rank_errors"])==(2,0)
    # Synthetic small oracle enumerates independently.
    small=[("A","X",1),("B","X",2)]
    tiny=marginals("ABC",small)
    assert tiny["count"]==26 and tiny["marginals"]["C"]["X"]==1
    results={"base25":a,"base26":marginals(ABC,obs()),"names":{n:marginals(A25,obs(n,True)) for n in ("BLADT","BRADT","BLANC")}}
    # Omit any unobserved letter; these are distinct 25-letter historical-alphabet possibilities.
    models={x:projection(ABC.replace(x,""),"CHOU") for x in ABC if x not in {p for p,c,m in obs("BLADT",True)}}
    models["full26"]=projection(ABC,"BIJOU")
    c=models["W"];b=models["full26"]
    diff={w:[c["predictions"][w],b["predictions"][w]] for w in c["predictions"] if c["predictions"][w]!=b["predictions"][w]}
    alternatives={}
    for label,alpha,tail in [("CHOU",A25,"CHOU"),("BIJOU",ABC,"BIJOU")]:
        f,inv=mapkey(alpha,tail)
        rows=obs("BLADT",True,True)
        def assess(rows):
            errors=[(p,c,m,f[p],inv[f[p]].index(p)+1) for p,c,m in rows if f[p]!=c or m and inv[f[p]].index(p)+1!=m]
            return dict(glyph_errors=sum(f[p]!=c for p,c,m in rows),rank_errors=sum(bool(m) and (f[p]!=c or inv[f[p]].index(p)+1!=m) for p,c,m in rows),errors=errors)
        alternatives[label]=dict(old=assess(obs("BLADT",True)),financial=assess(rows),optimal_financial=marginals(alpha,obs(financial=True)),optimal_financial_with_name=marginals(alpha,rows),word_encodings={w:{"glyphs":"".join(f[p] for p in w),"ranks":[inv[f[p]].index(p)+1 for p in w]} for w in ["COUTE","HUIT","TOUTE","SUIT","SIX","FRANCS"]})
        assert alternatives[label]["old"]==alternatives[label]["financial"]
    out=dict(conditional="Frozen proposed words, no independent plaintext claim; ranks only when printed. Rank marginal counts capped after last observed ordinal.",results=results,phrase_models=models,discriminants=diff,financial_alternatives=alternatives)
    Path("/kaggle/working/anbie_discriminants.json").write_text(json.dumps(out,indent=2))
    print(json.dumps({"count":a["count"],"entropy":a["entropy"],"discriminants":diff,"omissions":list(models)}))
if __name__=="__main__":main()
