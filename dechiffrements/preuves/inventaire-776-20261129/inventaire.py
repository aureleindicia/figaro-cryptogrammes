"""Administrative evidence inventory, no new cryptanalysis, remote CPU only.
Conservative categories: positive evidence, not proof of absence of study.
"""
import collections as C, csv, hashlib, io, json, re, tarfile, unicodedata as U, time
from pathlib import Path
T=time.monotonic();OUT=Path('/kaggle/working')
root=next(Path("/kaggle/input").rglob("ETAT.md")).parent
archive_digest=hashlib.sha256()
data={}
for p in sorted(root.rglob("*")):
    if p.is_file() and p.suffix in (".md",".tsv",".json",".jsonl",".txt",".py",".mjs"):
        name=p.relative_to(root).as_posix();raw=p.read_bytes();data[name]=raw.decode("utf-8-sig",errors="replace");archive_digest.update(name.encode()+b"\0"+hashlib.sha256(raw).digest())

def jsonl(p):return [json.loads(l) for l in data[p].splitlines() if l.strip()]
def norm(x):return ''.join(c for c in U.normalize('NFKD',str(x).lower()) if not U.combining(c))
def stem(x):return Path(str(x).strip()).stem if str(x).lower().endswith(('.jpg','.jpeg','.png')) else str(x).strip().split('/')[-1]
allmeta=jsonl('Figaro/Audit/donnees/annonces.jsonl');meta={r['image']:r for r in allmeta if r['statut_source']=='non-resolus'}
cat={r['image']:r for r in jsonl('Figaro/07_Decouvertes/preuves/lectures.jsonl')}
assert len(meta)==1253 and len(cat)==477 and set(cat)<=set(meta),(len(meta),len(cat))
base=set(meta)-set(cat);assert len(base)==776
by_stem=C.defaultdict(list);by_date=C.defaultdict(list)
for i in meta:
    by_stem[stem(i).casefold()].append(i);by_date[stem(i)[:8]].append(i)
# Avoid matching the base date inside a suffixed ID. Longest first.
pat=re.compile(r'(?<![A-Za-z0-9])(?:'+ '|'.join(re.escape(s) for s in sorted(by_stem,key=lambda x:(-len(x),x)))+r')(?:\.jpe?g)?(?![A-Za-z0-9_-])',re.I)

def resolve(x, date_ok=False):
    s=stem(x).casefold();v=by_stem.get(s,[])
    if len(v)==1 and (date_ok or not re.fullmatch(r'\d{8}',s) or len(by_date[s])==1 or '/' in str(x) or str(x).lower().endswith('.jpg')):return v[0]
    if date_ok and len(by_date.get(s,[]))==1:return by_date[s][0]
    return None

def intext(line,allow_date=False):
    seen=set()
    for m in pat.finditer(line):
        x=resolve(m.group(),date_ok=allow_date)
        if x and x not in seen:seen.add(x);yield x

E={i:{'serious':set(),'visual':set(),'auto':set(),'mention':set(),'families':set(),'details':{},'auto_best':None,'reserve':None} for i in meta}

def ev(i,kind,p,detail='',fam=None):
    if i not in E:return
    z=E[i];z[kind].add(p)
    if detail and p not in z['details']:z['details'][p]=' '.join(str(detail).split())[:440]
    if fam:z['families'].add(fam)

# All 13 recent entries, resolved by exact ID or explicit family suffix.
for p,s in data.items():
    if not p.startswith('reports/chatgpt-lectures-avec-reserves-') or not p.endswith('.tsv'):continue
    for r in csv.DictReader(io.StringIO(s),delimiter='\t'):
        ident=r['id'];family=r['famille'];i=resolve(ident,date_ok=True)
        if family=='Jane':i=resolve(ident+'-Jane',True)
        if not i and family=='Anbie':i=resolve(ident,True)
        if not i:raise AssertionError(('unmatched reserve',p,ident,family))
        assert E[i]['reserve'] is None,(i,p)
        E[i]['reserve']=dict(r,source=p)
        ev(i,'serious',p,r['lecture_resumee'],family)
assert sum(x['reserve'] is not None for x in E.values())==13

# Explicit manually prepared family transcriptions. Each row is evidence of
# targeted family work, not necessarily a standalone individual attack.
families={
 'v-corps.tsv':'V. 1896','v-calendrier.tsv':'V. 1896','p-c-1896.tsv':'P/C 1896',
 'livre-1892-1893.tsv':'Série nº1 / livre 1892–1893','serie17.tsv':'Série 17',
 '77-90-transcriptions.tsv':'77/90/5225/444','5225-444-transcriptions.tsv':'77/90/5225/444',
 'bma-transcriptions.tsv':'MIG/BMA','mig-1887-transcriptions.tsv':'MIG/BMA','mig-1888-transcriptions.tsv':'MIG/BMA','mig-1889-transcriptions.tsv':'MIG/BMA',
 'codex_m1_transcriptions.tsv':'B4/M9','codex_m1_moc_temoins.tsv':'B4/M9',
 'codex_52_transcriptions.tsv':'52','chatgpt_jn22_20261128.tsv':'J.N.22 / I.N.22','chatgpt_jn22_20261128_extension.tsv':'J.N.22 / I.N.22',
 'numeriques-1887-1888.tsv':'Numérique miroir','groupes-quatre-chiffres.tsv':'Groupes quatre chiffres'}
manual_tsv=[];unmatched=[]
for p,s in data.items():
    name=Path(p).name
    if name not in families:continue
    rows=list(csv.DictReader(io.StringIO(s),delimiter='\t'));n=0
    for j,r in enumerate(rows,2):
        k=r.get('image') or r.get('id') or r.get('annonce') or r.get('identifiant')
        if not k:continue
        i=resolve(k,True)
        if not i:
            if k not in unmatched:unmatched.append(k)
            continue
        v=r.get('chiffre') or r.get('transcription') or r.get('transcription_diplomatique') or str(r)[:240]
        ev(i,'serious',p+':'+str(j),v,families[name]);n+=1
    manual_tsv.append(dict(source=p,rows=len(rows),matched=n))

# Exact result rows of the broad key-transfer sweep; raw OCR is NOT a test.
for r in jsonl('experiments/chatgpt_key_reuse.jsonl'):
    i=resolve(r['image'],True)
    if i:ev(i,'auto','experiments/chatgpt_key_reuse.jsonl',f"{r.get('key')} rank={r.get('rank'):.3f}; couverture lexicale={r.get('coverage'):.3f}; {r.get('plain','')}");E[i]['auto_best']=r
ocr={r['image']:r['ocr'] for r in jsonl('Figaro/07_Decouvertes/ocr.jsonl')}
assert len(ocr)==1253

# These are completed recognition tests (not cipher-solving trials).
family_screen=set()
for r in jsonl('experiments/codex_m1_extension.jsonl'):
    i=resolve(r['image'],True)
    if i and isinstance(r.get('initial'),dict) and 'score' in r['initial']:
        family_screen.add(i)

# Whitelist of actual targeted review / test artefacts, established by their
# accompanying reports. A material image digest alone is NOT evidence.
manual_prefixes=('chatgpt_mix23_validate','chatgpt_mix25_targets','chatgpt_mix25b_targets','chatgpt_mix25c_targets','chatgpt_mix25e_targets','chatgpt_mix25f_targets','chatgpt_mix25_review','codex_review_1881_1886','chatgpt_mix20_jane','chatgpt_lc15_review_overlay','chatgpt_lc15_rev','chatgpt_book12_physical_validate','chatgpt_landais14_material','chatgpt_arh14_mixed','chatgpt_vp7_external_review','chatgpt_mix25b_vta_quarantine','chatgpt_mix25d_series38','chatgpt_book9_printed')
visual_prefixes=('chatgpt_mix20_candidates','chatgpt_mix19_sittler','codex_52_external','codex_v_external')
manual_fields={'cipher','transcription','transcription_diplomatique','printed_body','printed','chiffre','literal','model_literal','projections','groups','observations','observation','candidate_cipher','decoded','reading','readings','plain','clair','note','status','checks','selected_printed_groups'}
auto_fields={'rank','score','scores','gain','coverage','covered','projection','projections','decoded','best','candidates','candidate','matches','hits','result','results','literal','plain','prediction','predictions','checks','holdout','test','train'}
img_fields=('image','id','image_id','annonce','target','file','filename','path','source_url')

def walk(obj,p,where='',parent_key=''):
    if isinstance(obj,dict):
        ks=set(obj);ids=[]
        for k in img_fields:
            x=obj.get(k)
            if isinstance(x,str):
                i=resolve(x)
                if i:ids.append(i)
        # Some artefacts have exact IDs as object keys, without an image field.
        if parent_key:
            i=resolve(parent_key)
            if i:ids.append(i)
        nm=Path(p).name
        for i in set(ids):
            tag=p+('#'+where if where else '')
            fields=ks&manual_fields
            short='; '.join(k+'='+str(obj[k])[:220] for k in sorted(fields) if k not in ('groups','checks','projections','readings'))
            if nm.startswith('chatgpt_mix25b_vta_quarantine') and 'selected_printed_groups' in ks:
                ev(i,'visual',tag,'Groupes imprimés contrôlés ; quarantaine maintenue. '+str(obj['selected_printed_groups']),'VTA/Valentin (quarantaine)')
            elif nm.startswith(manual_prefixes) and fields and not ('ocr' in ks and not (ks&{'cipher','transcription','printed_body'})):
                ev(i,'serious',tag,short or ','.join(sorted(fields)))
            elif nm.startswith(visual_prefixes) and (ks&{'observation','observations','sha256','cipher','transcription'}):
                ev(i,'visual',tag,short)
            elif ks&auto_fields and not nm.startswith(('chatgpt_key_reuse','chatgpt_mix25_audit')):
                ev(i,'auto',tag,short or ','.join(sorted(ks&auto_fields)))
            else:ev(i,'mention',tag)
        for k,v in obj.items():
            if isinstance(v,(dict,list)):walk(v,p,where+'/'+str(k),str(k))
    elif isinstance(obj,list):
        for j,v in enumerate(obj):
            if isinstance(v,(dict,list)):walk(v,p,where+'/'+str(j),parent_key)
        # Never assign all IDs from aggregate candidate lists as individual tests.

parsed=0;bad=[]
for p,s in data.items():
    if not p.startswith('experiments/') or not p.endswith(('.json','.jsonl')) or p.endswith('chatgpt_key_reuse.jsonl'):continue
    try:
        obj=json.loads(s) if p.endswith('.json') else [json.loads(l) for l in s.splitlines() if l.strip()]
        walk(obj,p);parsed+=1
    except (ValueError,TypeError,RecursionError) as e:bad.append([p,str(e)[:200]])

# Report references: classify conservatively. Only explicit ID in the same
# line plus positive evidence of a concrete intervention; no family-name-only
# inference and no upgrade merely from a negative report or link list.
manual_signal=re.compile(r'\b(?:fac.simile|image|original|imprime|transcri|relecture|relu|relue|visuel|glyph|jpeg|fragment|encart)\w*\b')
attack_signal=re.compile(r'\b(?:dechiffr|rechiffr|cle|substitution|transpos|projection|litteral|lecture|donne|table|crib|contrainte|code|chiffre|mecanisme|motif|compar|test)\w*\b')
mention_negative=re.compile(r'\b(?:pas de nouveau|non re(?:lu|vue|teste)|sans nouveau|non examine|aucun nouveau|absen[ct]|non acquis|non consulte|non disponible|non obtenu)\w*\b')
for p,s in data.items():
    if not (p.startswith('reports/') and p.endswith('.md') or p.startswith('Figaro/07_Decouvertes/preuves/') and p.endswith('.md')):continue
    if 'publication' in p or 'handoff' in p:continue
    for j,line in enumerate(s.splitlines(),1):
        if not re.search(r'18\d{6}|1900\d{4}',line):continue
        ids=list(intext(line))
        if not ids:continue
        n=norm(line);tag=p+':'+str(j)
        # Explicit targeted evidence rather than generic summary. If a line is
        # an aggregate (many IDs), retain it as a trace unless a TSV covers it.
        if len(ids)<=4 and manual_signal.search(n) and attack_signal.search(n) and not mention_negative.search(n):kind='serious'
        elif len(ids)<=4 and manual_signal.search(n) and not mention_negative.search(n):kind='visual'
        else:kind='mention'
        for i in ids:ev(i,kind,tag,line)

# Additional curated strong and intermediate candidates: these are existing
# findings with exact links in reports, no new decrypted text or promotion.
rapid={
 '18821111-CH':('P1','ECAD : SERAI ICI JOURNEE DU DIX SEPT, 24/24 ; revue indépendante favorable.','reports/codex-review-1881-1886.md:7'),
 '18810729-TELLY':('P1','Transposition 67/67, message suivi ; permutation éditoriale C/E. Revue indépendante favorable.','reports/codex-review-1881-1886.md:8'),
 '18810731-LB48':('P1','Atbash 41/41 ; adresse Saint-Valéry-en-Caux, patronyme réservé. Revue indépendante favorable.','reports/codex-review-1881-1886.md:9'),
 '18860629-CH':('P1','CEAD : TACHEZ EVITER SANS REFUSEZ / LE HUIT ; revue indépendante favorable.','reports/codex-review-1881-1886.md:10'),
 '18840331-CH':('P1','Tandem imprimé doublé ; CEAD donne JENDI PRIEZ POUR MOI après retrait ; réserve matérielle.','reports/codex-review-1881-1886.md:14'),
 '18810609-8':('P1','42-1881 : anglais presque complet ; 2 écarts résiduels sous variantes locales, revue visuelle.','reports/codex-review-1881-1886.md:16'),
 '18901004-MH':('P1','9A, LETRE TROP TARD … DONEZ RENDEZ VOUS ; début et rendez-vous lisibles, résidus.','reports/chatgpt-campagne-023.md:47'),
 '18930610-Mimi':('P2','Clé 10 César +9, plusieurs fragments lisibles ; segmentation/abréviations à confirmer.','reports/chatgpt-campagne-023.md:47'),
 '18911030-COCO':('P1','César +10 sans W, RETABLI… BRONCHITE GRAVE… SOIGNE VITE… MERE CHERIE ; résidus conservés.','reports/chatgpt-campagne-023.md:47'),
 '18960918-23':('P2','Une lettre sur deux donne RAIME UNIQUEMENT ; autre canal non expliqué.','reports/chatgpt-campagne-023.md:41'),
 '18840805-CH':('P2','CEAD : JE PARS, suite non lisible.','reports/chatgpt-campagne-023.md:25'),
 '18840730-CH':('P2','Fragment CE QUE J AI FAIT sous CEAD ; suite ouverte.','reports/chatgpt-campagne-023.md:25'),
}
curated={}
for k,v in rapid.items():
    i=resolve(k,True)
    if i:curated[i]=v;ev(i,'serious',v[2],v[1])
    else:unmatched.append('rapid:'+k)

# Explicit report references whose day/month/year notation did not match the
# filename regex. These are historical work, not new tests.
for k,kind,detail,p,fam in [
 ('18780525-SALAM','serious','Fac-similé vu ; inversion de groupes avec anomalies, non promue.','reports/chatgpt-campagne-023.md:47','SALAM'),
 ('18840806-ArH','visual','Fac-similé vu, clé 9A connue, pas de nouvelle résolution.','reports/chatgpt-campagne-023.md:47','ArH'),
 ('18860415-ArH','visual','Fac-similé vu, clé 9A connue, pas de nouvelle résolution.','reports/chatgpt-campagne-023.md:47','ArH'),
 ('18770828-VTAJ','serious','Transcription manuelle et test VTA avec allographe -1- ; fragments anglais.','experiments/chatgpt_key_candidates_verify.py:7-20','VTA/Valentin (quarantaine)'),
]:
    i=resolve(k,True)
    if i:ev(i,kind,p,detail,fam)

# Source-linked families: a known key is a screening opportunity, not a
# demonstration that the key fits a particular announcement. Keep hard families
# low priority. A simple OCR score is insufficient for P1.
simple={'VE','9A','10','42','42b','47','COCO','35','GEO','KP','JJ','??','ML','MAC','CHERY','25','DJA','Y7','GO','R','B','4747'}
hard={'V. 1896','P/C 1896','MIG/BMA','B4/M9','77/90/5225/444','Série nº1 / livre 1892–1893','Série 17','J.N.22 / I.N.22','52','Groupes quatre chiffres','VTA/Valentin (quarantaine)'}

def systems(r):
    return [str(x.get('nom') or x.get('valeur') or x.get('libelle') or x) if isinstance(x,dict) else str(x) for x in r.get('systemes_source',[])]
def sigs(r):return [str(x.get('valeur') or x.get('libelle') or x) if isinstance(x,dict) else str(x) for x in r.get('identifiants_source',[])]
rows=[];details={}
for i in sorted(base):
    r=meta[i];z=E[i];sys=systems(r);sg=sigs(r);families0=sorted(z['families']);a=z['auto_best'] or {};res=z['reserve']
    study='attaque_serieuse' if z['serious'] else 'controle_visuel_cible' if z['visual'] else 'automatique_seulement' if z['auto'] else 'criblage_familial_seulement' if i in family_screen else 'aucune_etude_documentee'
    # Separate family transcriptions from stronger individual intervention.
    specific=[p for p in z['serious'] if not any(Path(p.split(':')[0]).name==name for name in families)]
    mode='attaque_individuelle_documentee' if specific else 'attaque_familiale_transcrite' if z['serious'] else 'revue_visuelle_seule' if z['visual'] else 'aucun_examen_individuel_documente'
    # Don't count OCR-only as an actual cipher test. No evidence is not proof
    # of never having been studied, particularly undocumented chat work.
    potential='P3_non_etabli';reason='Aucun résultat antérieur suffisamment probant pour promettre une résolution rapide.';rp=''
    if res:potential='clos_avec_reserves';reason=res['lecture_resumee'];rp=res['source']
    elif i in curated:potential,reason,rp=curated[i]
    elif set(families0)&hard:potential='P4_difficile_differe';reason='Famille structurée à répertoire ou mécanisme non résolu ; ne pas relancer à court terme sans contrainte nouvelle.'
    elif (a.get('coverage',0)>=.35 and a.get('gain',0)>=1.0 and a.get('rank',0)>=2):potential='P2_a_verifier';reason='Projection OCR ancienne avec couverture lexicale et gain positifs ; vérifier sur original, aucun clair validé.';rp='experiments/chatgpt_key_reuse.jsonl'
    elif set(sys)&simple:potential='P2_a_verifier';reason='Système simple ou table déjà publié(e) dans les métadonnées Müller : tester le transfert sur le corps, pas seulement la signature.';rp='Figaro/Audit/donnees/annonces.jsonl'
    elif r.get('texte_clair') and study!='attaque_serieuse':potential='P2_a_verifier';reason='Clair partiel publié : crib externe possible, sans preuve de solution rapide.';rp='Figaro/Audit/donnees/annonces.jsonl'
    elif any('LC15' in f for f in families0):potential='P3_non_etabli';reason='Branche LC15 non transférable à la période tardive ; voir résultat Kaggle.'
    # Keep priority P1/P2 consistent, not a probability.
    if potential=='P2':potential='P2_a_verifier'
    if potential=='P1':potential='P1_quasi_resolu'
    row=dict(image=i,date=r['date'],signature=' / '.join(sg),systeme_source=' / '.join(sys),famille=' / '.join(families0),classement_source=r['classement'],statut_inventaire='dechiffree_avec_reserves' if res else 'sans_fiche_active',niveau_etude=study,ocr_disponible='oui' if i in ocr else 'non',test_automatique_documente='oui' if z['auto'] else 'non',examen_manuel_documente='oui' if z['serious'] or z['visual'] else 'non',nb_preuves_serieuses=len(z['serious']),nb_preuves_visuelles=len(z['visual']),nb_preuves_auto=len(z['auto']),priorite=potential,motif=reason,source_priorite=rp,cle_ocr=a.get('key',''),rang_ocr=round(a['rank'],4) if a else '',couverture_lexicale_ocr=round(a['coverage'],4) if a else '',projection_ocr=a.get('plain','')[:300],preuve_serieuse=' ; '.join(sorted(z['serious'])[:8]),preuve_visuelle=' ; '.join(sorted(z['visual'])[:4]),preuve_automatique=' ; '.join(sorted(z['auto'])[:5]),mentions_non_probantes=' ; '.join(sorted(z['mention'])[:4]),url_image=r['url_image'],gallica=r['gallica_date'])
    row.update(mode_etude=mode,criblage_familial_automatique='oui' if i in family_screen else 'non',source_criblage_familial='experiments/codex_m1_extension.jsonl' if i in family_screen else '')
    rows.append(row)
    details[i]={k:sorted(z[k]) for k in ('serious','visual','auto','mention','families')}|{'details':z['details'],'reserve':res}
assert len(rows)==len({r['image'] for r in rows})==776
active=[r for r in rows if r['statut_inventaire']=='sans_fiche_active'];closed=[r for r in rows if r['statut_inventaire']!='sans_fiche_active']
assert len(active)+len(closed)==776
for fn,subset in [('inventaire_776.tsv',rows),('inventaire_actif.tsv',active),('priorites_rapides.tsv',sorted([r for r in active if r['priorite'].startswith(('P1','P2'))],key=lambda r:(r['priorite'],r['image'])))]:
    with (OUT/fn).open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(subset)
(OUT/'preuves_par_annonce.json').write_text(json.dumps(details,ensure_ascii=False,indent=2))
summary=dict(source_non_resolus=len(meta),catalogue=len(cat),catalogue_status=C.Counter(r['niveau'] for r in cat.values()),original=len(rows),reserve_total=13,reserve_dans_776=len(closed),reserve_ids=[r['image'] for r in closed],active=len(active),historique_etude=C.Counter(r['niveau_etude'] for r in rows),actif_etude=C.Counter(r['niveau_etude'] for r in active),actif_priorite=C.Counter(r['priorite'] for r in active),actif_sans_examen_manuel=sum(r['examen_manuel_documente']=='non' for r in active),actif_ocr_only=sum(r['niveau_etude']=='aucune_etude_documentee' and r['ocr_disponible']=='oui' for r in active),actif_test_auto=sum(r['test_automatique_documente']=='oui' for r in active),annees={str(y):dict(total=sum(int(r['image'][:4])==y for r in rows),actif=sum(int(r['image'][:4])==y for r in active),etude=C.Counter(r['niveau_etude'] for r in active if int(r['image'][:4])==y)) for y in range(1875,1901)},familles=C.Counter(f for r in active for f in r['famille'].split(' / ') if f),fichiers_source=len(data),json_parsed=parsed,parse_errors=bad,manual_tables=manual_tsv,unmatched=unmatched,rapid=[{k:r[k] for k in ('image','niveau_etude','priorite','motif','source_priorite')} for r in rows if r['statut_inventaire']=='sans_fiche_active' and r['priorite'].startswith(('P1','P2'))],archive_sha256=archive_digest.hexdigest(),seconds=time.monotonic()-T,limitations='Inventaire exhaustif du périmètre, pas historique exhaustif de travaux non archivés. Catégories selon preuves positives. Une mention, OCR brut, SHA seul et métadonnées ne sont pas un test. Transcriptions de familles = attaque familiale documentée, pas nécessairement attaque individuelle de chaque encart. P1/P2 = pistes documentées, pas probabilités. Aucun calcul de cryptanalyse ni modification de catalogue.')
(OUT/'bilan_inventaire.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in summary.items() if k not in ('rapid','manual_tables','annees','unmatched')},ensure_ascii=False),flush=True)
summary.update(actif_mode=C.Counter(r['mode_etude'] for r in active),historique_mode=C.Counter(r['mode_etude'] for r in rows),actif_criblage_familial=sum(r['criblage_familial_automatique']=='oui' for r in active),actif_sans_test_cle=sum(r['test_automatique_documente']=='non' and r['mode_etude']=='aucun_examen_individuel_documente' for r in active),actif_sans_examen_et_sans_test_cle=[r['image'] for r in active if r['test_automatique_documente']=='non' and r['mode_etude']=='aucun_examen_individuel_documente'],unmatched_sources_already_resolved=[r['image'] for r in allmeta if r['statut_source']!='non-resolus' and any(stem(x).casefold()==stem(r['image']).casefold() for x in unmatched)])
(OUT/'bilan_inventaire.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
