"""Frozen chronological predictive models; structure, not plaintext."""
import csv,re,math,json,collections,random,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'campagne-026-affine-historique'
def load(name,pair=False):
    out=[]
    for r in csv.DictReader((P/name).open(),delimiter='\t'):
        s=r['chiffre']
        if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
        if r['image']=='18860717-90':s=s.replace('64325','64835')
        pat=r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b'
        ms=list(re.finditer(pat,s))
        codes=[tuple(map(int,m.group().split(','))) if pair else divmod(int(m.group()),100) for m in ms]
        out.append((r['image'],codes))
    return out
def fit(train):
    counts=collections.Counter(c for _,cs in train for c in cs)
    pages=collections.Counter(c[0] for _,cs in train for c in cs)
    ranks=collections.Counter(c[1] for _,cs in train for c in cs)
    transitions=collections.defaultdict(collections.Counter)
    for _,cs in train:
        for a,b in zip(cs,cs[1:]):transitions[a][b]+=1
    return counts,pages,ranks,transitions
def test(train,held,Pmax,Qmax):
    counts,pages,ranks,trans=fit(train)
    n=sum(counts.values());V=Pmax*Qmax
    metrics={k:[] for k in ('uniform','independent','joint','transition')}
    predictions=[]
    for id,cs in held:
        for i,c in enumerate(cs):
            if not (1<=c[0]<=Pmax and 1<=c[1]<=Qmax):continue
            base=(pages[c[0]]+1)/(n+Pmax)*(ranks[c[1]]+1)/(n+Qmax)
            joint=(counts[c]+5*base)/(n+5)
            t=trans.get(cs[i-1],{}) if i else {}
            probs=[1/V,base,joint,(t.get(c,0)+5*joint)/(sum(t.values())+5)]
            for k,p in zip(metrics,probs):metrics[k].append(-math.log2(p))
            if t:
                pred=max(t,key=t.get)
                predictions.append({'id':id,'previous':cs[i-1],'prediction':pred,'actual':c,'support':t[pred],'match':pred==c})
    return {'train':[id for id,_ in train],'held':[id for id,_ in held],'bits_per_code':{k:sum(v)/len(v) for k,v in metrics.items()},'predictions':predictions}
a=load('5225-444-transcriptions.tsv');b=load('77-90-transcriptions.tsv');c=load('livre-1892-1893.tsv',True)
# Fixed chronological split; dimensions are full-corpus descriptive bounds, not blind inference.
result={'1879_1886':test(a,b,708,42),'no1':test(c[:37],c[37:],391,61)}
# Calendar constraint: if 40528 is MONDAY, 22 September 1879 agrees;
# both conjectural endpoints of 3 July (Thursday) refer to upcoming Saturday/Monday.
import datetime
result['calendar']={d:datetime.date.fromisoformat(d).strftime('%A') for d in ['1879-07-03','1879-07-05','1879-07-07','1879-07-24','1879-07-26','1879-09-22']}
print('JOINT_JSON='+json.dumps(result))
