"""Numeric width convention and capacity certificates for contiguous digit fields.
No dictionary matching, digit permutation search, or lexical anchors."""
from pathlib import Path
import csv,re,json,collections
P=Path(__file__).parent;D=P.parent/'campagne-026-affine-historique'
def read(files,pair):
    rows=[]
    for f in files:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ts=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            rows.append((r['image'],ts))
    return rows
a=read(['5225-444-transcriptions.tsv'],False);b=read(['77-90-transcriptions.tsv'],False);n=read(['livre-1892-1893.tsv'],True)
assert sum(len(v) for _,v in a+b+n)==890
def width(rows,epoch):
    low=[(im,t) for im,ts in rows for t in ts if int(t)<10000]
    return dict(ads=len(rows),tokens=sum(len(v) for _,v in rows),lengths=dict(collections.Counter(len(t) for _,ts in rows for t in ts)),
                low_count=len(low),padded=sum(t.startswith('0') for _,t in low),low_examples=low,
                exact_epoch_format=all(t==(f'{int(t):05d}' if epoch==1879 else str(int(t))) for _,ts in rows for t in ts))
def render(c,epoch):return f'{c:05d}' if epoch==1879 else str(c)
def capacity(rows,split,swap,pair,base):
    m={};invalid=[]
    for im,ts in rows:
        for raw in ts:
            if pair:u,v=map(int,raw.split(','))
            else:
                z=f'{int(raw):05d}';u,v=int(z[:split]),int(z[split:])
                assert int(z)==int(raw)
            p,q=(v,u) if swap else (u,v)
            if p<base or q<base:invalid.append((im,raw,p,q))
            m[p]=max(m.get(p,-1),q)
    # Pigeonhole bound for a one-to-one page/rank register with contiguous
    # page numbering, at least one entry on every intervening page.
    mn=sum(max(1,m.get(p,base)-base+1) for p in range(base,max(m)+1))
    # independent verification using explicit minimum page intervals
    slots=[];start=0
    for p in range(base,max(m)+1):
        length=max(1,m.get(p,base)-base+1)
        slots.append((start,start+length));start+=length
    assert start==mn
    return dict(minimum=mn,max_page=max(m),max_rank=max(m.values()),invalid_count=len(invalid),first_invalid=invalid[:4])
def compare(tr,te,pair):
    res=[]
    for k in ([None] if pair else range(1,5)):
        for swap in (False,True):
            for base in (1,0):
                train=capacity(tr,k,swap,pair,base);full=capacity(tr+te,k,swap,pair,base)
                assert full['minimum']>=train['minimum']
                # Physical capacities from prior source documentation; Brunswik
                # is only a decimal four-digit upper bound, not a counted index.
                tests={}
                for name,limit in [('Brachet_1851',26119),('Brunswik_4digit_upper_bound',10000)]:
                    tests[name]=dict(train_possible=not train['invalid_count'] and train['minimum']<=limit,
                                     full_possible=not full['invalid_count'] and full['minimum']<=limit)
                res.append(dict(split=k,swap=swap,base=base,train=train,full=full,source_capacity_tests=tests))
    return res
A={int(t) for _,ts in a for t in ts};B={int(t) for _,ts in b for t in ts}
out=dict(width_1879=width(a,1879),width_1886=width(b,1886),shared=[dict(value=x,form_1879=render(x,1879),form_1886=render(x,1886)) for x in sorted(A&B)],
         numeric=compare(a,b,False),no1=compare(n[:37],n[37:],True),
         limits='Conditional on contiguous page numbers, one distinct slot per rank, nonempty pages and no page numbering gaps. Capacity fit is necessary not sufficient. Formatting does not identify a key or prove same semantics.')
print('WIDTH_JSON='+json.dumps(out,ensure_ascii=False))
