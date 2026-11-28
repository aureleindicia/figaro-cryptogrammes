"""Frozen Y7 short-field candidate retrieval; OCR never establishes a plaintext."""
from pathlib import Path
import json,re,csv,hashlib
P=Path(__file__).parent;R=P.parents[2]
src=json.loads((P.parent/'campagne-026-y7-anbie/source-y7.json').read_text())
key=dict(zip(src['rows'][0][1:],src['rows'][1][1:]))
key={c.upper():v.upper() for k,v in key.items() for c in k.split('/')}
assert len(key)==26 and key['3']=='M' and 'W' not in key
meta={r['image']:r for r in map(json.loads,(R/'audit/donnees/annonces.jsonl').open())}
catalog={r['image']:r['cle'] for r in map(json.loads,(R/'dechiffrements/preuves/lectures.jsonl').open())}
# Build exclusions before accessing any OCR text. Exclude all Valentin records conservatively.
bad={im for im,r in meta.items() if 'VTA' in im.upper() or 'VALENTIN' in im.upper() or any(q in im for q in ('18781010','18790114','18781226-Valentin')) or 'VTA' in json.dumps(r.get('systemes_source',[])).upper().replace(' ','') or 'VTA' in json.dumps(r.get('identifiants_source',[])).upper().replace(' ','')}
bad.update(im for im,k in catalog.items() if 'VTA' in k.upper())
old={r['image'] for r in map(json.loads,(P/'corpus-1882-ocr.jsonl').open())}
LEX=set('AMOUR AIMEE AIMER AIMEZ AIME AMITIE ADIEU ADORER ADOR DOUCE DOUX CHERE CHERIE CHER BONHEUR BONJOUR BONNE BIENTOT BAISER BAISERS COEUR COMMENT DEMAIN ECRIRE ECRIR ECRIS ECRIT ECRIV ECRIVEZ ECRIRAI ENCORE ENVOIE ENVOYER ESPERE ESPERER HEURE HEURES IMPOSSIBLE INUT INUTILE JAMAIS JOUR JOURS LETTRE LETTRES LONGTEMPS LUNDI MARDI MERCI MERCREDI NOUVELLE NOUVELLES PARDON PARIS PENSE PENSEE PENSEES PENSER PITIE PLUTO PLUTOT POURQUOI REPOND REPONDRE REVOIR SAMEDI SEULE SEULEMENT SOUFFRE SOUFFRIR TENDRE TENDRES TOUJOURS TRISTE VENIR VIENDRAI VENDREDI VOULOIR AVAN AVANT NEC PLUS NECRI INQUIET ATTEND ATTENDRE ATTENDS ATTEN ATTENT'.split())
STRONG={x for x in LEX if len(x)>=7}
PAT=re.compile(r'(?<![A-Za-z0-9])(?:[A-VXYZ3]{3,})(?![A-Za-z0-9])',re.I)
def dec(s):return ''.join(key[c] for c in s.upper())
def classify(im):
    systems=[s['valeur'] for s in meta[im].get('systemes_source',[])]
    if 'Y7' in systems:return 'muller_y7_reproduction'
    if im in catalog:return 'catalogue_existing'
    if meta[im]['statut_source']!='non-resolus':return 'other_source_label'
    return 'unlabelled'
hits=[];eligible=collections=None;counts={};filtered=0;unknown=0
for r in map(json.loads,(R/'dechiffrements/ocr.jsonl').open()):
    im=r['image']
    if im in bad:filtered+=1;continue
    if im not in meta:unknown+=1;continue
    if im in old:continue
    cls=classify(im)
    if cls in ('catalogue_existing','other_source_label'):continue
    counts[cls]=counts.get(cls,0)+1
    s=r['ocr'];ms=list(PAT.finditer(s));out=[]
    for i,m in enumerate(ms):
        if not any(c.isalpha() for c in m.group()):continue
        d=dec(m.group())
        if 7<=len(d)<18 and d in STRONG:
            out.append(dict(kind='single_strong',cipher=m.group(),literal=d,span=m.span()))
        if i+1<len(ms):
            n=ms[i+1];gap=s[m.end():n.start()]
            if re.fullmatch(r"[\s.,;:'’\-]{1,6}",gap) and any(c.isalpha() for c in n.group()):
                d2=dec(n.group())
                if d in LEX and d2 in LEX and 8<=len(d)+len(d2)<18:
                    out.append(dict(kind='pair',cipher=m.group()+gap+n.group(),literal=d+' '+d2,span=(m.start(),n.end())))
    for m in re.finditer(r'(?<![A-Za-z0-9])JZ\s+\d{1,2}\s+LQ\s+\d{1,2}(?![A-Za-z0-9])',s,re.I):
        out.append(dict(kind='calendar_exact',cipher=m.group(),literal=re.sub(r'JZ|LQ',lambda x:dec(x.group()),m.group(),flags=re.I),span=m.span()))
    if out:hits.append(dict(image=im,classification=cls,candidates=out,ocr=s))
assert all(x['image'] not in bad and x['image'] not in old for x in hits)
print('SHORT_JSON='+json.dumps(dict(eligible=counts,excluded_ocr=filtered,unmatched_metadata=unknown,excluded_027=len(old),hits=hits,source_sha256=hashlib.sha256((P.parent/'campagne-026-y7-anbie/source-y7.json').read_bytes()).hexdigest(),limits='Predeclared short patterns; OCR only a locator. No score or confirmation. No conversion of standalone 3 or calendar numbers.'),ensure_ascii=False))
