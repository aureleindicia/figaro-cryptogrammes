"""Classe les substitutions candidates par trigrammes français. Aucun classement automatique ne vaut validation."""
import collections, json, math, re, string, unicodedata
from pathlib import Path
root=Path(__file__).resolve().parent.parent
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFKD',s.lower().replace('œ','oe')) if not unicodedata.combining(c))
def words(s):return ''.join(re.findall('[a-z0-9]+',norm(s)))
def keys():
    result={}
    for t in json.loads((root/'audit/donnees/systemes.json').read_text()):
        for table in t['tables'][:1]:
            if len(table)!=2:continue
            m={k:y['texte'].strip().lower() for x,y in zip(*table) for k in x['texte'].lower().split('/') if len(k)==1 and len(y['texte'].strip())==1}
            if len(m)>=4:result[t['nom']]=m
    for abc in [string.ascii_lowercase,string.ascii_lowercase.replace('w',''),string.ascii_lowercase.replace('j','')]:
        for sign in [1,-1]:
            for k in range(len(abc)):
                m={c:abc[(sign*i+k)%len(abc)] for i,c in enumerate(abc)}
                result[f'{len(abc)}-{abc[9]}-{abc[22]}-{sign}-{k}']=m
    return result
def model():
    a=[json.loads(s) for s in (root/'audit/donnees/annonces.jsonl').read_text().splitlines()]
    counts=collections.Counter()
    for r in a:
        if r['texte_clair']:
            for s in [r['texte_clair'],re.sub(r'\[[^]]*\]','',r['texte_clair'])]:
                s=words(s)
                counts.update(s[i:i+3] for i in range(len(s)-2))
    return {k:math.log1p(v) for k,v in counts.items()}
if __name__=='__main__':
    sc=model(); keys0=keys(); seen=set();maps=[]
    for k,m in keys0.items():
        mm=tuple(sorted(m.items()))
        if mm not in seen:maps.append((k,str.maketrans(m)));seen.add(mm)
    def score(s):return sum(sc.get(s[i:i+3],0) for i in range(len(s)-2))/max(1,len(s)-2)
    output=[]
    for r in map(json.loads,(root/'dechiffrements/ocr.jsonl').read_text().splitlines()):
        src=norm(r['ocr']);src=re.sub(r'^\s*\S+\s+','',src);base=words(src)
        if len(base)<8:continue
        candidates=[]
        for k,m in maps:
            x=base.translate(m)
            if x==base:continue
            gain=score(x)-score(base)
            candidates.append((round(score(x)+min(2,gain)*0.5,3),k,src.translate(m)))
        if candidates:
            val,k,res=max(candidates)
            output.append((val,r['image'],k,res.replace('\n',' ')))
    for val,img,k,res in sorted(output,reverse=True):print(f'{val}\t{img}\t{k}\t{res}')
