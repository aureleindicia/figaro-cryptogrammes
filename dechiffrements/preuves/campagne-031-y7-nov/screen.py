"""Frozen 25-letter Caesar variant of Y7-nov. OCR locates only; no catalogue writes."""
from pathlib import Path
import collections as C, hashlib, json, re, string, resource
P=Path(__file__).parent
R=P.parents[2]
A=string.ascii_uppercase.replace('W','')
A26=string.ascii_uppercase
def key(abc,k):
    return dict(zip(abc,abc[k:]+abc[:k]))|{'3':'M'}
def dec(s,k):
    return ''.join(k[c] for c in s.upper())
def clean(s):
    return re.sub(r'[^A-Z3]','',s.upper())
K=key(A,14); K26=key(A26,14)
assert {c:K[c] for c in 'IKRV'}==dict(I='X',K='Z',R='G',V='K')
catalog_path=R/'dechiffrements/preuves/lectures.jsonl'
meta_path=R/'audit/donnees/annonces.jsonl'
ocr_path=R/'dechiffrements/ocr.jsonl'
catalog={r['image']:r for r in map(json.loads,catalog_path.open())}
meta={r['image']:r for r in map(json.loads,meta_path.open())}
bad={im for im,r in meta.items() if 'VTA' in im.upper() or 'VALENTIN' in im.upper() or any(q in im for q in ('18781010','18790114','18781226-Valentin')) or 'VTA' in json.dumps(r.get('systemes_source',[])).upper().replace(' ','') or 'VTA' in json.dumps(r.get('identifiants_source',[])).upper().replace(' ','')}
bad.update(im for im,r in catalog.items() if 'VTA' in r['cle'].upper())
targets=[r for r in catalog.values() if r['cle']=='Y7-nov']
assert len(targets)==3 and not any(r['image'] in bad for r in targets)
checks=[]
for r in targets:
    a,b=clean(r['chiffre']),clean(r['clair_litteral'])
    assert len(a)==len(b)
    c=dec(a,K)
    inv={v:k for k,v in K.items() if k!='3'}
    alias=[i for i,t in enumerate(a) if t=='3']
    reconstructed=''.join('3' if i in alias else inv[v] for i,v in enumerate(c))
    assert reconstructed==a
    checks.append(dict(image=r['image'],cipher=a,previous_literal=b,decoded=c,mismatches=[(i,x,y) for i,(x,y) in enumerate(zip(c,b)) if x!=y],aliases=alias,sha256=r['sha256']))
scores={}
for abc in [A,A26]:
    scores[str(len(abc))]=[dict(shift=k,matches=sum(sum(x==y for x,y in zip(dec(clean(r['chiffre']),key(abc,k)),clean(r['clair_litteral']))) for r in targets)) for k in range(len(abc))]
LEX=set('AMOUR AIMEE AIMER AIMEZ AIME AMITIE ADIEU ADORER ADOR DOUCE DOUX CHERE CHERIE CHER BONHEUR BONJOUR BONNE BIENTOT BAISER BAISERS COEUR COMMENT DEMAIN ECRIRE ECRIR ECRIS ECRIT ECRIV ECRIVEZ ECRIRAI ENCORE ENVOIE ENVOYER ESPERE ESPERER HEURE HEURES IMPOSSIBLE INUT INUTILE JAMAIS JOUR JOURS LETTRE LETTRES LONGTEMPS LUNDI MARDI MERCI MERCREDI NOUVELLE NOUVELLES PARDON PARIS PENSE PENSEE PENSEES PENSER PITIE PLUTO PLUTOT POURQUOI REPOND REPONDRE REVOIR SAMEDI SEULE SEULEMENT SOUFFRE SOUFFRIR TENDRE TENDRES TOUJOURS TRISTE VENIR VIENDRAI VENDREDI VOULOIR AVAN AVANT NEC PLUS NECRI INQUIET ATTEND ATTENDRE ATTENDS ATTEN ATTENT'.split())
STRONG={x for x in LEX if len(x)>=7}
PAT=re.compile(r'(?<![A-Za-z0-9])(?:[A-VXYZ3]{3,})(?![A-Za-z0-9])',re.I)
def find(s,k):
    ms=list(PAT.finditer(s));out=[]
    for i,m in enumerate(ms):
        if not any(c.isalpha() for c in m.group()):continue
        d=dec(m.group(),k)
        if 7<=len(d)<18 and d in STRONG:
            out.append(dict(kind='single_strong',cipher=m.group(),literal=d,span=m.span()))
        if i+1<len(ms):
            n=ms[i+1];gap=s[m.end():n.start()]
            if re.fullmatch(r"[\s.,;:'’\-]{1,6}",gap) and any(c.isalpha() for c in n.group()):
                d2=dec(n.group(),k)
                if d in LEX and d2 in LEX and 8<=len(d)+len(d2)<18:
                    out.append(dict(kind='pair',cipher=m.group()+gap+n.group(),literal=d+' '+d2,span=(m.start(),n.end())))
    return out
hits=[];counts=C.Counter()
for r in map(json.loads,ocr_path.open()):
    im=r['image']
    if im in bad:counts['excluded']+=1;continue
    if im not in meta:counts['no_meta']+=1;continue
    if im in catalog or meta[im]['statut_source']!='non-resolus':counts['old_or_labelled']+=1;continue
    counts['unlabelled']+=1
    a,b=find(r['ocr'],K),find(r['ocr'],K26)
    if a or b:hits.append(dict(image=im,variant25=a,control26=b,ocr=r['ocr']))
assert all(x['image'] not in bad and x['image'] not in catalog for x in hits)
out=dict(key=K,checks=checks,rotation_scores=scores,counts=dict(counts),hits=hits,positive_controls=[dict(image=r['image'],screen25=find(r['chiffre'],K),screen26=find(r['chiffre'],K26)) for r in targets],input_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (catalog_path,meta_path,ocr_path)},rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,limits='Known readings not blind validation. Common domain excludes W from both OCR screens. No OCR confirmation, no new catalogue record.')
print('Y7NOV_JSON='+json.dumps(out,ensure_ascii=False,sort_keys=True))
