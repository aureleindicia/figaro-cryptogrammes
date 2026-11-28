"""Frozen exact numeric locator, outside 81 training/control ads. OCR only discovery.
No edit distance, digit substitutions, or search over unfiltered VTA rows."""
import json,re,csv,hashlib,collections
from pathlib import Path
P=Path(__file__).parent;R=P.parents[2];D=P.parent/'campagne-026-affine-historique'
known=set()
for name in ('livre-1892-1893.tsv','5225-444-transcriptions.tsv','77-90-transcriptions.tsv'):
    known.update(r['image'] for r in csv.DictReader((D/name).open(),delimiter='\t'))
assert len(known)==81
meta={r['image']:r for r in map(json.loads,(R/'audit/donnees/annonces.jsonl').open())}
catalog={r['image']:r['cle'] for r in map(json.loads,(R/'dechiffrements/preuves/lectures.jsonl').open())}
bad={im for im,r in meta.items() if 'VTA' in im.upper() or 'VALENTIN' in im.upper() or any(q in im for q in ('18781010','18790114','18781226-Valentin')) or 'VTA' in json.dumps(r.get('systemes_source',[])).upper().replace(' ','') or 'VTA' in json.dumps(r.get('identifiants_source',[])).upper().replace(' ','')}
bad.update(im for im,k in catalog.items() if 'VTA' in k.upper())
# Exact target codes fixed by the user's requested parallels, not fitted to OCR.
targets={'41005','22805','69536','05521','5521','64814','64821','64835','62424','62425','60911'}
pairs={(388,8),(391,25),(28,11),(74,21),(271,12),(391,23)}
num=re.compile(r'(?<!\d)\d{4,5}(?!\d)')
coord=re.compile(r'(?<!\d)(\d{1,3})\s*[,.;:]\s*(\d{1,2})(?!\d)')
hits=[];outside=0;filtered=0;unmatched=0;controls=[]
for r in map(json.loads,(R/'dechiffrements/ocr.jsonl').open()):
    im=r['image']
    if im in bad:filtered+=1;continue
    if im not in meta:unmatched+=1;continue
    s=r['ocr']
    stem=Path(im).stem
    raw=[m.group() for m in num.finditer(s)]
    found=sorted(set(raw)&targets)
    cs=[tuple(map(int,m.groups())) for m in coord.finditer(s)]
    common=sorted(set(cs)&pairs)
    # Exact two separately printed tokens, no joining distant runs.
    parallel=bool(re.search(r'(?<!\d)41005\s+22805(?!\d)',s))
    row=dict(image=im,targets=found,coords=common,parallel=parallel,ocr=s,
             systems=meta[im].get('systemes_source',[]),known_catalogue=im in catalog)
    if stem in known:
        if found or common:controls.append(row)
        continue
    outside+=1
    if found or common:hits.append(row)
assert all(Path(x['image']).stem not in known and x['image'] not in bad for x in hits)
print('WITNESS_JSON='+json.dumps(dict(outside=outside,filtered=filtered,unmatched=unmatched,controls=controls,hits=hits,limits='OCR discovery only; negative results do not imply absence. Exact patterns frozen; possible punctuation variants for comma coordinates not diplomatic evidence.'),ensure_ascii=False))
