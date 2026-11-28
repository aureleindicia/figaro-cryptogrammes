"""Conditional lexical CSP: independently chosen alternative cribs, exact rank order and capacity.
No claim of historical plaintext. All contextual cribs are retrospective.
"""
import csv,re,itertools,json,math,unicodedata,collections
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'campagne-026-affine-historique'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() and not unicodedata.combining(c))
def load(names,pair):
    out=[]
    for name in names:
        for r in csv.DictReader((P/name).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            ts=re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s)
            out.append((r['image'],[tuple(map(int,t.split(','))) if pair else divmod(int(t),100) for t in ts],s))
    return out
# Domains deliberately include alternatives and unknown. A score counts conditional anchors, not evidence.
A={(10,51):['aimer'],(33,27):['avec'],(74,21):['coeur'],(186,56):['heure','heures'],(271,12):['pensee'],(274,19):['pas','point'],(323,19):['resoudre'],(343,1):['silence'],(388,4):['voir'],(388,8):['voiture','ville','voyage'],(391,23):['votre'],(391,25):['vouloir']}
B={(10,26):['aimer'],(55,21):['attendre','attends'],(137,20):['coeur'],(405,28):['lundi','le'],(410,5):['lettre','lettres','message','mots'],(228,5):['ecrit','ecrite','explication','express'],(496,11):['penser'],(609,11):['samedi'],(624,24):['seul'],(648,14):['supplier'],(648,21):['supposer'],(648,35):['surannee','surprise','suffire'],(695,36):['venir','viendrai','vouloir'],(701,19):['vie'],(708,30):['vous']}
def solve(dom,orientation):
    # dynamic programming over ordered coordinates with optional skipped anchor
    order=sorted(dom,key=lambda c:(c[0],orientation*c[1]))
    states={'':(0,[],1)}
    for c in order:
        ns={}
        def add(last,score,path,count):
            old=ns.get(last)
            if old is None or score>old[0]:ns[last]=(score,path,count)
            elif score==old[0]:ns[last]=(score,old[1],old[2]+count)
        for last,(score,path,count) in states.items():
            add(last,score,path+[(c,None)],count)
            for w in dom[c]:
                w=norm(w)
                if w>last:add(w,score+1,path+[(c,w)],count)
        states=ns
    best=max(v[0] for v in states.values())
    return {'max_anchors':best,'n':len(dom),'optimal_paths':sum(v[2] for v in states.values() if v[0]==best),'example':next(v[1] for v in states.values() if v[0]==best)}
a=load(['livre-1892-1893.tsv'],True);b=load(['5225-444-transcriptions.tsv','77-90-transcriptions.tsv'],False)
out={}
for name,rows,dom in [('no1',a,A),('numeric',b,B)]:
    codes={c for _,cs,_ in rows for c in cs}
    dom={c:d for c,d in dom.items() if c in codes}
    result={str(k):solve(dom,k) for k in (1,-1)}
    # Leave-one-anchor-out exact feasibility, no score based on held context.
    held=[]
    for c in dom:
        train={k:v for k,v in dom.items() if k!=c}
        score=solve(train,1)['max_anchors']
        opts=[]
        for w in dom[c]:
            # force held value by filtering all domains to the correct side
            filtered={k:[x for x in v if (norm(x)<norm(w) if k<c else norm(x)>norm(w))] for k,v in train.items()}
            if solve(filtered,1)['max_anchors']==score:opts.append(w)
        held.append({'code':c,'alternatives':dom[c],'compatible_with_optimal_training':opts,'occurrences':[{'id':i,'text':s} for i,cs,s in rows if c in cs]})
    out[name]={'models':result,'held':held}
# Documentary structural filter, no attribution or ranking from volume length alone.
out['source_filter']=[
 {'source':'Brachet 1851','direct_printed_code':'excluded by zeros and range, campaign 011','repagination':'open conditional, rank-gap constraints'},
 {'source':'Brunswik','direct_printed_code':'four-digit system, incompatible with five-digit identity','repagination':'unverified; documented grammatical and numeric cross references'},
 {'source':'Landais 1860','direct_page_rank':'conditional mismatches with old anchors','repagination':'unverified'},
 {'source':'Beaujean 1875','status':'insufficient inspected entries'},
 {'source':'Hocquart 1824','status':'insufficient inspected entries'}]
print('CSP_JSON='+json.dumps(out,ensure_ascii=False))
