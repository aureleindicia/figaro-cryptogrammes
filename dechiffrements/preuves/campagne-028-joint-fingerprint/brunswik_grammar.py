"""Brunswik conjugation suffix, an alternative to ordinal rank.
Test conditional person compatibility at explicit printed subject boundaries.
The table is transcribed from Brunswik, pp.4–5 (TzpWAAAAcAAJ).
This is a hypothetical composite code, not Brunswik's documented use.
"""
import csv,re,json,collections,random,math
from pathlib import Path
P=Path(__file__).parent;D=P.parent/'campagne-026-affine-historique'
# Numbered grammar table 0100–0179; non-finite rows have no subject-person.
person={}
for a in (0,3,6,9,14,17,20,23,28,31,34,37,42,45,48,51,56,59,62,65,68,71,74,77):
    for i in range(3):person[a+i]=i+1
for a in (12,26,40,54):person[a]=2
assert set(range(80))-set(person)=={13,27,41,55}
STRICT={'je':1,'j\'':1,'j’':1,'tu':2,'vous':2,'nous':1,'il':3,'elle':3,'ils':3,'elles':3}
RELAX={**STRICT,'j.':1,'j':1,'v.':2,'v':2,'n.':1}
def load(files,pair):
    out=[]
    for f in files:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ms=re.finditer(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            for m in ms:
                c=tuple(map(int,m.group().split(','))) if pair else divmod(int(m.group()),100)
                pre=s[:m.start()]
                word=re.search(r"(?<![\w])([a-zéèêàùâîôûç]+[.'’]?)\s*$",pre,re.I)
                left=word.group(1).lower() if word else ''
                out.append(dict(id=r['image'],coord=c,raw=m.group(),left=left,context=s[max(0,m.start()-22):m.end()+22]))
    return out
def evaluate(tr,te,pron):
    train=[r for r in tr if r['left'] in pron];held=[r for r in te if r['left'] in pron]
    def match(r,offset):
        return person.get((r['coord'][1]+offset)%100)==pron[r['left']]
    # The historical table offset zero is fixed; a shift sensitivity model is
    # calibrated on training alone and frozen, with all ties retained.
    counts=[sum(match(r,k) for r in train) for k in range(100)]
    best=max(counts);offsets=[k for k,v in enumerate(counts) if v==best]
    rows=[dict(**r,subject=pron[r['left']],brunswik_person=person.get(r['coord'][1]),direct_match=match(r,0)) for r in held]
    rng=random.Random(28033);null=[]
    # Shuffle suffixes only, preserving held-out subject sequence and all margins.
    suffix=[r['coord'][1] for r in held]
    direct=sum(match(r,0) for r in held)
    for _ in range(2000):
        v=suffix.copy();rng.shuffle(v)
        null.append(sum(person.get(x)==pron[r['left']] for x,r in zip(v,held)))
    return dict(training=len(train),held=len(held),direct_training=counts[0],direct_held=direct,
                training_best=best,trained_offsets=offsets,held_offset_hits={str(k):sum(match(r,k) for r in held) for k in offsets},
                null_mean=sum(null)/len(null),null_p=(1+sum(x>=direct for x in null))/(len(null)+1),
                rows=rows,training_rows=[dict(**r,subject=pron[r['left']],brunswik_person=person.get(r['coord'][1])) for r in train])
a=load(['5225-444-transcriptions.tsv'],False);b=load(['77-90-transcriptions.tsv'],False);n=load(['livre-1892-1893.tsv'],True)
assert len(a+b)==316 and len(n)==574
ids=list(dict.fromkeys(r['id'] for r in n));cut=set(ids[:37])
x=[r for r in n if r['id'] in cut];y=[r for r in n if r['id'] not in cut]
out={f:{mode:evaluate(tr,te,p) for mode,p in [('strict',STRICT),('relaxed',RELAX)]} for f,tr,te in [('numeric',a,b),('no1',x,y)]}
out['limits']='Immediate pronoun is only a possible grammatical subject: code may be a particle/adverb or multiword phrase. Abbreviations j/v/n are ambiguous. Conditional compatibility, not a literal plaintext or unconditional refutation. Offset model is a sensitivity test, not historical rule.'
print('GRAMMAR_JSON='+json.dumps(out,ensure_ascii=False))
