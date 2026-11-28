"""Corpus fingerprint and exact held-out tests; no plaintext is certified."""
import csv, re, json, hashlib, collections, itertools, math, random
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'campagne-026-affine-historique'
def read(names, pair):
    rows=[]
    for name in names:
        for r in csv.DictReader((P/name).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90': s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90': s=s.replace('64325','64835')
            tokens=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            coords=[tuple(map(int,t.split(','))) if pair else divmod(int(t),100) for t in tokens]
            rows.append(dict(id=r['image'],tokens=tokens,coords=coords,text=s,sha=r['sha256']))
    return rows
def stats(rows):
    c=collections.Counter(x for r in rows for x in r['coords'])
    pages=collections.defaultdict(set)
    for p,q in c: pages[p].add(q)
    return dict(ads=len(rows),occurrences=sum(c.values()),distinct=len(c),maxima=[max(p for p,q in c),max(q for p,q in c)],page_count=len(pages),min_slots=sum(max(pages.get(p,{1})) for p in range(1,max(pages)+1)),dense_pages=sorted([(p,max(qs),len(qs)) for p,qs in pages.items()],key=lambda x:-x[1])[:15])
def ngrams(rows,n):
    return collections.Counter(tuple(r['coords'][i:i+n]) for r in rows for i in range(len(r['coords'])-n+1))
def split_test(a,b):
    # frozen rule: predict next coordinate only for unique training continuation
    contexts=collections.defaultdict(set)
    for r in a:
        for x,y,z in zip(r['coords'],r['coords'][1:],r['coords'][2:]):contexts[x,y].add(z)
    predictions=[]
    for r in b:
        for x,y,z in zip(r['coords'],r['coords'][1:],r['coords'][2:]):
            if len(contexts[x,y])==1:
                pred=next(iter(contexts[x,y]))
                predictions.append(dict(id=r['id'],context=[x,y],pred=pred,actual=z,match=pred==z))
    return dict(train=len(a),test=len(b),predictions=predictions)
def fingerprint(a,b):
    # compare observed coordinate overlap with permutation null preserving marginals
    A=set(x for r in a for x in r['coords']);B=set(x for r in b for x in r['coords'])
    rng=random.Random(281126);xs=sorted(A);q=[y for x,y in xs];null=[]
    for _ in range(2000):
        rng.shuffle(q);null.append(len(set(zip([x for x,y in xs],q))&B))
    return dict(shared=len(A&B),null_mean=sum(null)/len(null),null_max=max(null),empirical_p=(1+sum(n>=len(A&B) for n in null))/(1+len(null)))
def anchors(rows):
    targets={5521,41005,22805,69536,60911,64814,64821,64835}
    return {str(k):[dict(id=r['id'],text=r['text'],printed=[t for t in r['tokens'] if int(t)==k]) for r in rows if any(int(t)==k for t in r['tokens'])] for k in sorted(targets)}
a=read(['5225-444-transcriptions.tsv'],False);b=read(['77-90-transcriptions.tsv'],False);c=read(['livre-1892-1893.tsv'],True)
assert len(a)==9 and len(b)==23 and len(c)==49
# physical source fingerprint: direct page/rank layouts must cover every observed coordinate.
# For repagination, exact minimum slot bound includes unobserved intervening pages.
# Brachet documented terminal code 51851, bijective base nine, observed zero-free enumeration.
rank=lambda n:sum((int(d)-1)*9**i for i,d in enumerate(str(n)[::-1]))
brachet={'supplier':47969,'supposer':47977,'surannee':47993}
assert rank(47977)-rank(47969)==7 and rank(47993)-rank(47969)==21
# deterministic prediction from frozen local order, not semantic proof
pred={64814+rank(n)-rank(47969):w for w,n in brachet.items()}
out={'numeric':stats(a+b),'no1':stats(c),'interdate':fingerprint(a,b),'held_1879_to_1886':split_test(a,b),'held_no1':split_test(c[:37],c[37:]),'contexts':anchors(a+b),'brachet_conditional':pred,'third_witness': [r['id'] for r in a+b if all((k//100,k%100) in r['coords'] for k in (5521,41005,22805))], 'sources':{n:hashlib.sha256((P/n).read_bytes()).hexdigest() for n in ['5225-444-transcriptions.tsv','77-90-transcriptions.tsv','livre-1892-1893.tsv']}}
print('FINGERPRINT_JSON='+json.dumps(out,ensure_ascii=False))
