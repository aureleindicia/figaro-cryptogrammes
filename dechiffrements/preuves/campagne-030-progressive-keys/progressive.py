"""Exact progressive offset search. See PREREGISTER.md before interpreting."""
import csv,re,json,hashlib,resource,time
from pathlib import Path
P=Path(__file__).parent
D=P.parent/'campagne-026-affine-historique'
M=100000
LABELS={n for n in range(12111,51852) if '0' not in str(n)}
assert len(LABELS)==26119
def mask_of(vals,m):
    raw=bytearray((m+7)//8)
    for v in vals:raw[v//8]|=1<<(v%8)
    return int.from_bytes(raw,'little')
def solve(seqs,m,labels,anchors=None,examples=8):
    # Constraints at each index, shared a,b across sequences; index resets.
    full=(1<<m)-1
    base=mask_of(((-s)%m for s in labels),m)
    fixed=full if anchors is None else mask_of(anchors,m)
    def rot(x,k):
        k%=m
        return ((x<<k)&full)|(x>>(m-k)) if k else x
    grouped={}
    for seq in seqs:
        for i,c in enumerate(seq):
            a=rot(base,c)
            grouped[i]=grouped.get(i,full)&a
    fixed &= grouped.pop(0,full)
    if not fixed or not all(grouped.values()):return dict(pairs=0,slopes=0,constant_pairs=0,examples=[])
    # Order by mask size only, preserving original index in each equation.
    constraints=sorted(grouped.items(),key=lambda z:(z[1].bit_count(),-z[0]))
    pairs=slopes=constant=0;samples=[]
    for b in range(m):
        a=fixed
        for i,mask in constraints:
            a &= rot(mask,-b*i)
            if not a:break
        n=a.bit_count()
        if b==0:constant=n
        if n:
            pairs+=n;slopes+=1
            if len(samples)<examples:
                z=a
                while z and len(samples)<examples:
                    v=z&-z
                    k=v.bit_length()-1
                    decoded=[[(c-k-i*b)%m for i,c in enumerate(seq)] for seq in seqs]
                    assert all(s in labels for seq in decoded for s in seq)
                    assert [[(s+k+i*b)%m for i,s in enumerate(seq)] for seq in decoded]==seqs
                    if anchors is not None:assert k in anchors
                    samples.append(dict(a=k,b=b,source=decoded))
                    z^=v
    return dict(pairs=pairs,slopes=slopes,constant_pairs=constant,examples=samples)
def oracle(seqs,m,labels,anchors=None):
    return [(a,b) for a in range(m) if anchors is None or a in anchors for b in range(m) if all((c-a-i*b)%m in labels for s in seqs for i,c in enumerate(s))]
for seqs,anc in [([[6,0,9],[7,1]],None),([[0,8,2]],{0,3,7}),([[]],None),([[7],[5]],None)]:
    o=oracle(seqs,10,{1,2,4,8},anc);s=solve(seqs,10,{1,2,4,8},anc,100)
    assert s['pairs']==len(o) and {(v['a'],v['b']) for v in s['examples']}==set(o)
    assert s['slopes']==len({b for a,b in o})
    assert s['constant_pairs']==sum(b==0 for a,b in o)
def load(fn,pair=False):
    out=[]
    for r in csv.DictReader((D/fn).open(encoding='utf-8'),delimiter='\t'):
        raw=r['chiffre'];s=raw
        if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
        printed=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
        if r['image']=='18860717-90':s=s.replace('64325','64835')
        tokens=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
        def pack(t):
            if not pair:return int(t)
            p,q=map(int,t.split(','));assert 0<q<100
            return 100*p+q
        vals=list(map(pack,tokens))
        assert all(0<=v<M for v in vals)
        out.append(dict(id=r['image'],tokens=tokens,printed_tokens=printed,values=vals,raw_sha256=r['sha256']))
    return out
A=load('5225-444-transcriptions.tsv')+load('77-90-transcriptions.tsv')
B=load('livre-1892-1893.tsv',True)
assert len(A)==32 and len(B)==49
assert all(not any(x in r['id'] for x in ('VTA','18781010','18790114','18781226-Valentin')) for r in A+B)
def sig(r):return [v for v in r['values'] if v>=10000]
def checked_result(r,which):
    vals=sig(r) if which=='A5' else r['values']
    s=solve([vals],M,LABELS)
    if which!='A5':
        for ex in s['examples']:
            cc=[(v+ex['a']+i*ex['b'])%M for i,v in enumerate(ex['source'][0])]
            fmt=[]
            for v,t in zip(cc,r['tokens']):
                if which=='B':
                    p,q=divmod(v,100);oldp,oldq=t.split(',')
                    z=str(p).zfill(len(oldp))+','+str(q).zfill(len(oldq))
                else:z=str(v).zfill(len(t))
                assert z==t,(r['id'],t,z)
                fmt.append(z)
            ex['reencoded_tokens']=fmt
    return dict(id=r['id'],model=which,token_count=len(vals),values=vals,**s)
start=time.monotonic(); results=[]
for which,rows in [('A',A),('B',B),('A5',A)]:
    for r in rows:
        results.append(checked_result(r,which))
    print('PROGRESS',which,len(rows),round(time.monotonic()-start,2),flush=True)
d={r['id']:r for r in A};pairs=[]
for ids in [('18790703-5225','18790724-5225'),('18860721-90','18860731-90')]:
    for which in ['A','A5']:
        seqs=[sig(d[id]) if which=='A5' else d[id]['values'] for id in ids]
        pairs.append(dict(ids=ids,model=which,values=seqs,**solve(seqs,M,LABELS)))
source=P.parent/'campagne-028-joint-fingerprint'/'numeric-segment-transfer-results-46160212338.json'
ks=json.loads(source.read_text())['surviving_offsets'];assert len(ks)==264
seqs=[sig(d['18860721-90'])[1:],sig(d['18860731-90'])]
assert len(seqs[0])==9 and len(seqs[1])==15
anchors=[dict(domain='264',**solve(seqs,M,LABELS,set(ks))),dict(domain='four',**solve(seqs,M,LABELS,{21543,21544,21547,21550}))]
out=dict(model='C_i=(S_i+a+i*b)%100000',label_capacity=len(LABELS),source_range=[12111,51851],counts=dict(A=sum(len(r['values']) for r in A),B=sum(len(r['values']) for r in B),A5=sum(len(sig(r)) for r in A)),input_sha256={f:hashlib.sha256((D/f).read_bytes()).hexdigest() for f in ['5225-444-transcriptions.tsv','77-90-transcriptions.tsv','livre-1892-1893.tsv']},erratum=[r for r in A if r['id'] in ['18860717-90','18860719-90']],results=results,shared_pairs=pairs,anchored_segment=anchors,oracle='4 exhaustive synthetic cases agree; examples scalar checked and full A/B tokens exactly reformatted',rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,limits='Source-label morphology is a permissive superset, not a fully transcribed register. Reblocking B is hypothetical. Numeric roundtrip does not establish a clear or expand incomplete stems. Independent source words required for historical validity.')
(P/'progressive-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('PROGRESSIVE_JSON='+json.dumps({k:v for k,v in out.items() if k!='results'}|{'summary':{w:{'ads':sum(r['model']==w for r in results),'surviving_ads':sum(r['model']==w and r['pairs']>0 for r in results),'unique':[(r['id'],r['examples']) for r in results if r['model']==w and r['pairs']==1],'few':[(r['id'],r['pairs'],r['examples'][:2]) for r in results if r['model']==w and 0<r['pairs']<=20],'counts_by_notice':[(r['id'],r['pairs'],r['slopes']) for r in results if r['model']==w]} for w in ['A','A5','B']}},ensure_ascii=False,sort_keys=True))
