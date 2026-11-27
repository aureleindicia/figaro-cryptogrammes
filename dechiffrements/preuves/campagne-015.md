# Campagne 015 — réemploi numérique et contraintes de répertoire

Objectif utilisateur : éviter les répétitions des campagnes antérieures et reconstruire des clés historiques transférables entre annonces. Aucun résultat n'est promu sur un score seul. Corpus local Figaro, 1 253 OCR, 477 fiches de lecture, dont 295 confirmées. Travail KEY15 ; V-EXTERNAL reste réservé à Codex. Dernier état distant connu avant cette passe : d1731bba28341575aea67b7b055988afaad2cb5b (non revérifié ici).

## 1. Réemploi des clés numériques par rechiffrement

Nouvelle expérience par rapport à CROSS13, qui utilisait des tables caractère à caractère : rechiffrement des textes clairs historiques publiés et des clairs littéraux confirmés avec les clés à largeur variable, et avec la table plusieurs-vers-un de Tonio (renversement de chaque mot). Aucune adaptation au texte cible. Fenêtres de 3 à 12 mots, au moins 20 chiffres, arrêt après 65 chiffres atteints. Les suites numériques OCR conservent les frontières alphabétiques ; ponctuation et espaces numériques retirés, pas de correction de glyphes. Source et cible distinctes pour les correspondances ; les autocontroles sont comptés séparément. Déduplication du plus long hit par image et offset dans une suite (plusieurs suites au même offset peuvent être fusionnées, sans incidence sur l'absence de hit hors fiches).

| Clé | Motifs distincts | Autocontrôles | Hits OCR | Hits transcrits | Hors fiches |
|---|---:|---:|---:|---:|---:|
| FL-1895 | 87016 | 18/28 | 0 | 1 | 0 |
| R-1879 | 350621 | 14/18 | 9 | 14 | 0 |
| 47-numerique | 437774 | 3/3 | 0 | 0 | 0 |
| 4747 | 443492 | 1/3 | 0 | 0 | 0 |
| CHERY-1889 | 437913 | 1/2 | 0 | 3 | 0 |
| 7-complet-1880 | 438878 | 1/1 | 0 | 0 | 0 |
| AVRIL-initiales | 444135 | 1/20 | 0 | 0 | 0 |
| Tonio | 280983 | 11/13 | 0 | 0 | 0 |

Total 2 920 812 motifs par clé (pas nécessairement distincts entre clés). Les seuls hits OCR concernent R-1879 et des fiches préexistantes. Les contrôles sont incomplets : OCR, parties alphabétiques, variations de segmentation, homophones écartés hors Tonio et absence de texte clair parallèle limitent la sensibilité. AVRIL-initiales est particulièrement mal adapté au rechiffrement de mots entiers. Pas de réfutation générale du réemploi. Aucun nouveau témoin indépendant déchiffré.

## 2. Boucherville 1889 : répertoire réel, lecture directe

Source : https://archive.org/details/cihm_00889, exemplaire local Boucherville-1889.pdf, introduction XII-XIII : cent mots numériques par page, deux colonnes de cinquante, chiffre des dizaines consonne, unités voyelles. Les 10 consonnes et les 10 voyelles sont explicitées dans le script. Page imprimée = partie entière de N/100 + 1 ; page PDF = partie entière de N/100 + 60. Sept cellules lues sur les scans ; onze pages rendues, seules sept effectivement vérifiées pour les résultats ci-dessous. Les deux annonces du 14 et 15 mai 1893 ont été relues sur JPEG, leurs empreintes sont dans le JSON.

| Groupe | Code du livre | Lecture | Affixe imprimé |
|---|---|---|---|
| 5594 | gaspu | Horreur | m’5594 |
| 8972 | nusmi | Comiquement | 8972ont |
| 5704 | gisau | Plaie de Punaises | m’5704 |
| 3433 | dudo | Personnifier | 3433s |
| 1584 | basnu | Expéditif | 1584e |
| 2126 | ceces | Sans espoir | aucun |
| 7924 | muscu | Bise (North-wind) | aucun |

Les cinq affixes ne donnent pas de forme française ordinaire par concaténation littérale (expéditif + e ne donne pas expéditive). « Sans espoir » et « bise » isolés sont trompeurs : le second est le vent, non un baiser. Pas de lecture globale validée. La première apparition de cette série en décembre 1888 précède en outre l'édition de 1889 ; un travail antérieur de l'auteur n'établit pas l'identité du répertoire. Les transformations arithmétiques que décrit l'auteur ne sont pas exclues par ce contrôle direct.

## 3. Sittler 1879 et 1889 : contrainte morphologique hors apprentissage

Les cinq affixes ci-dessus permettent de remplacer l'ancien score global de langue par un test de concaténation. Calibrage sur les deux groupes du 14 mai, test réservé aux trois du 15 mai. Les surfaces littérales (mots ou syllabes explicites, sans extraction arbitraire d'un mot dans une définition) sont vérifiées dans 69 romans ELTeC français parus au plus tard en 1893 : minimum deux romans distincts ; accents normalisés ; m’ doit être attesté devant la surface, les autres suffixes doivent produire une forme attestée. Index OCR existants Sittler : 88 pages/8056 cellules en 1879, 71 pages/6318 cellules en 1889.

24 permutations des quatre chiffres × 100 décalages de page × trois décalages de ligne (-1, 0, 1), soit 7200 réglages par édition. Deux cellules du calibrage disponibles pour 4418 réglages (1879) et 2717 (1889). Zéro réglage passe les deux affixes de calibrage, donc aucun véritable test positif hors apprentissage. En conservant les cellules absentes comme inconnues, 12 et 165 réglages respectivement n'ont pas de contre-exemple parmi les cinq affixes. Une permutation libre des pages, testée sur les cinq affixes à la fois par couplage injectif, reste compatible avec 24/72 configurations d'ordre/décalage de ligne en 1879 et 10/72 en 1889. Cette dernière mesure est ajustée aux cinq affixes et ne prédit rien : la liberté de permutation rend les contraintes insuffisantes.

Les cellules OCR mal lues, syllabes ou flexions non concaténatives, mots absents du corpus littéraire et limites de l'index empêchent une exclusion universelle de Sittler. L'expérience ne reconstruit pas une clé. Ne pas renouveler le classement global Sittler ni réessayer les mêmes permutations sans ancre matérielle supplémentaire. Pour la tâche KEY15-BOOK ouverte à Codex, la piste utile est un répertoire réel avec formes grammaticales et une règle de pagination vérifiable par des ancres non employées à la calibration, notamment sur 1888-1889 puis mai 1893.

## Livrables et état

Trois scripts et trois JSON sous experiments/chatgpt_key15_* ; scans sous experiments/key15_boucherville ; manifeste SHA-256 associé. Exécutions terminées sans erreur. Aucune entrée du catalogue ou des vérificateurs modifiée, aucune promotion, 295 confirmations inchangées. Aucun worker relancé. Publication distante non effectuée dans cette passe. Clôture de cette expérience bornée, pas de la recherche de clés.

## Annexes reproductibles (copie du laboratoire)

### `reports/chatgpt-campagne-015.sha256`

````text
6f42a859726044c15111654ff673da5fe4c78979056798585728f4ff3d4acc56  experiments/chatgpt_key15_boucherville.py
a82c05a35e658d9dfd4996923d6c3a5cf5fd91ca64ce79e0d889b707f503857a  experiments/chatgpt_key15_numeric_reuse.py
e59bc4df326bfa3cd699a87d09f68d9f29661761aaf2c7e655965fed3a4bf82c  experiments/chatgpt_key15_sittler_affixes.py
4db69ffd91e41e21c6d8cf961aac82709f05c75ba9447a03bd3a7de12197797d  experiments/chatgpt_key15_boucherville.json
d389a8c977101983c657c783237b65f69fffa32f8a3ebcf11242bc0959fec1af  experiments/chatgpt_key15_numeric_reuse.json
af1519a0202118ff88a613fdec26de6de86b535650e9525062e679808dbe95d5  experiments/chatgpt_key15_sittler_affixes.json
fd5ddd2f41caa130ae6fe4662d548e82e5c39a80fd58ef8113a2abc1c2277d48  experiments/key15_boucherville/page-106.png
52e318b336013e01c765cfad42fde8a08b69b0af4d9e3e2233db46ba9109cbbb  experiments/key15_boucherville/page-115.png
2371f91da6bee8f76d9e02da18799347839b6696a717131bb789f85ae9c1e5d7  experiments/key15_boucherville/page-117.png
858f4e9cc76312d4212bea26bf6b4f16d588240f6f5735fbecfa12290839ef29  experiments/key15_boucherville/page-138.png
dfb98a7f3c9edfc5f1228b2ea2a0ef6a36f8eab8cc67df95e025ae680a771dcc  experiments/key15_boucherville/page-139.png
066bb1967a40fc66f125983ab930f5c670c030cebc8aba48be853e7228dc2ff9  experiments/key15_boucherville/page-149.png
908e7e70b8c4b16d7f4bd1e4bcf10653e31d8ed2899eb209097314ad50c9903a  experiments/key15_boucherville/page-153.png
bedb9311917b8c6561cc12dd6d0c3e05e0cd6e1f577e2d7f705ab232e0f31148  experiments/key15_boucherville/page-64.png
69008a794dba960cc0a0385f4d0ca8f6d1d73b9213c093c5f9bdc62e0c228270  experiments/key15_boucherville/page-75.png
8244c98a4857896b583af6033062c7d61af2514f2ad70df21ab78d3cb42d091e  experiments/key15_boucherville/page-81.png
a6703e14c5a8717ca96dc5e9be4d9b435eb42830c6bd1a4206d907020407e896  experiments/key15_boucherville/page-94.png
34a6e95298098a4a8f678d8d9e9a8558cfa27fbd8a3f9cc5317c2482305e2cc8  reports/chatgpt-campagne-015.md
````

### `experiments/chatgpt_key15_numeric_reuse.py`

````python
"""Forward encryption of historical plaintext, including variable-width and
many-to-one keys omitted by the single-character screen in known13.
No key is fitted to the unknown target. Keep raw OCR and positive controls separate.
"""
import collections, csv, json, re, sys, unicodedata
from pathlib import Path
E=Path(__file__).resolve().parent
P=E.parents[1]/'Figaro'/'07_Decouvertes'
sys.path.insert(0,str(P))
import verifier as v

def words(s):
    s=unicodedata.normalize('NFKD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.findall('[a-z]+',''.join(c for c in s if not unicodedata.combining(c)))

def invert(k):
    m=collections.defaultdict(list)
    for c,p in v.mapping(k).items():
        if c.isdigit() and len(p)==1 and p.isascii() and p.isalpha(): m[p].append(c)
    return {p:cs[0] for p,cs in m.items() if len(cs)==1}

keys={k:(invert(k),False) for k in ('FL-1895','R-1879','47-numerique','4747','CHERY-1889','7-complet-1880','AVRIL-initiales')}
tonio={p:d for d,ps in enumerate(('a','jtu','isv','hrx','gq','fp','eo','dn','cm','bl')) for p in ps}
keys['Tonio']=(dict((p,str(d)) for p,d in tonio.items()),True)
N=20
def enc(w,m,reverse):
    if not all(c in m for c in w):return None
    return ''.join(m[c] for c in (w[::-1] if reverse else w))

def indexes(rows,m,reverse):
    ix=collections.defaultdict(set)
    for im,s in rows:
        ws=words(s); es=[enc(w,m,reverse) for w in ws]
        for i in range(len(es)):
            z=''
            for j in range(i,min(i+12,len(es))):
                if es[j] is None:break
                z+=es[j]
                if len(z)>=N and j-i>=2:
                    ix[z].add((im,' '.join(ws[i:j+1])))
                if len(z)>=65:break
    return ix

def runs(s):
    # Preserve letters as boundaries. Permit punctuation between digits, but no
    # substitutions such as OCR O→0; record actual tokens for inspection.
    return [re.sub(r'\D','',x) for x in re.findall(r'\d[\d\s.,;:\-–—/’\']*',s)]

def search(targets,ix,known_family):
    prefixes=collections.defaultdict(list)
    for z in ix:prefixes[z[:N]].append(z)
    hits=[]
    for im,s in targets:
        for r in runs(s):
            for i in range(len(r)-N+1):
                for z in prefixes.get(r[i:i+N],()):
                    if not r.startswith(z,i):continue
                    refs=sorted((a,b) for a,b in ix[z] if a!=im)
                    if refs:hits.append(dict(image=im,code=z,offset=i,refs=refs,control=im in known_family))
    # Keep longest hits within each image, position and family of sources.
    best={}
    for h in hits:
        k=(h['image'],h['offset'])
        if k not in best or len(h['code'])>len(best[k]['code']):best[k]=h
    return sorted(best.values(),key=lambda h:-len(h['code']))

lect=list(map(json.loads,(P/'preuves/lectures.jsonl').open()))
plain=[(r['image'],r['texte_clair']) for r in v.ANNONCES.values() if r['texte_clair']]
plain += [(r['image'],r['clair_litteral']) for r in lect if r['niveau']=='confirme']
ocr=[(r['image'],r['ocr']) for r in map(json.loads,(P/'ocr.jsonl').open())]
trans=[(r['image'],r['chiffre']) for r in lect]
known={r['image'] for r in lect}
out={}
for k,(m,rev) in keys.items():
    actual='numerique-miroir' if k=='Tonio' else k
    fam={r['image'] for r in lect if r['cle']==actual}
    ix=indexes(plain,m,rev)
    # Self-control is deliberately separate from independent matches.
    own=sum(any(z in run for run in runs(s)) for im,s in trans if im in fam for z in [] )
    selfmatches=[]
    for im,s in trans:
        if im not in fam:continue
        q=indexes([(im,next(r['clair_litteral'] for r in lect if r['image']==im))],m,rev)
        if any(z in run for z in q for run in runs(s)):selfmatches.append(im)
    a=search(ocr,ix,fam); b=search(trans,ix,fam)
    out[k]=dict(letters=m,reversed=rev,patterns=len(ix),family=len(fam),selfmatches=selfmatches,
                ocr_hits=a,transcribed_hits=b,unknown_hits=[h for h in a if h['image'] not in known])
    print(k,len(m),'patterns',len(ix),'self',len(selfmatches),'/',len(fam),'OCR',len(a),'trans',len(b),'unknown',len(out[k]['unknown_hits']),flush=True)
    for h in out[k]['unknown_hits'][:8]:print(h,flush=True)
with (E/'chatgpt_key15_numeric_reuse.json').open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2)
````

### `experiments/chatgpt_key15_boucherville.py`

````python
"""Direct numeric dictionary test; readings manually checked on rendered pages."""
import hashlib,json
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'
B=R/'Audit/sources/bibliographie/codes/Boucherville-1889.pdf'
C='abcdfglmnp'
V=('a','e','i','o','u','as','es','is','os','us')
rows=[('5594','18930514-R',"m’",'Horreur',False),
      ('8972','18930514-R','ont','Comiquement',False),
      ('5704','18930515-R1',"m’",'Plaie de Punaises',False),
      ('3433','18930515-R1','s','Personnifier',False),
      ('1584','18930515-R1','e','Expéditif',False),
      ('2126','1888-1889','','Sans espoir',None),
      ('7924','18930512-R / 18930513-R','','Bise (North-wind)',None)]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
out=[]
for g,im,aff,gloss,ok in rows:
    digits=list(map(int,g)); p=int(g)//100+60
    name=C[digits[0]]+V[digits[1]]+C[digits[2]]+V[digits[3]]
    image=E/'key15_boucherville'/f'page-{p}.png'
    out.append(dict(group=g,ad=im,affix=aff,code=name,gloss=gloss,
                    literal_compatible=ok,pdf_page=p,printed_page=p-59,
                    scan_sha256=sha(image)))
ads={im:sha(R/'01_Cryptogrammes/1893'/f'{im}.jpg') for im in ('18930514-R','18930515-R1')}
with (E/'chatgpt_key15_boucherville.json').open('x') as f:
    json.dump(dict(source='https://archive.org/details/cihm_00889',pdf_sha256=sha(B),ads=ads,readings=out),f,ensure_ascii=False,indent=2)
print('Direct readings:',len(out),'literal affixes:',sum(r['literal_compatible'] is True for r in out),'/',sum(r['literal_compatible'] is not None for r in out))
````

### `experiments/chatgpt_key15_sittler_affixes.py`

````python
"""Test literal stem+clear-affix readings, rather than a global language score.
Train on 14 May, hold out 15 May. Missing OCR is unknown, not failure.
Sittler allows syllables as well as words; only literal dictionary surfaces tested.
"""
import collections, csv, hashlib, itertools, json, re, sys, unicodedata
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'
P=R/'07_Decouvertes'
sys.path.insert(0,str(P))
import essai_sittler as s

def norm(x):
    return ''.join(c for c in unicodedata.normalize('NFKD',x.lower().replace('œ','oe').replace('æ','ae')) if not unicodedata.combining(c))

Z=R/'Audit/sources/bibliographie/langue/ELTeC-fra-v1.0.1.zip'
docs=collections.Counter(); elisions=collections.Counter(); n=0
with ZipFile(Z) as z:
    meta=list(csv.DictReader(z.read(next(x for x in z.namelist() if x.endswith('metadata.tsv'))).decode().splitlines(),delimiter='\t'))
    for m in meta:
        try:year=int(m['firsted-yr'])
        except ValueError:continue
        if year>1893:continue
        fn='ELTeC-fra-1.0.1/level1/'+m['filename']+'.xml'
        if fn not in z.namelist():continue
        body=ET.fromstring(z.read(fn)).find('.//{http://www.tei-c.org/ns/1.0}body')
        if body is None:continue
        n+=1; w=set(); e=set()
        for para in body.iter('{http://www.tei-c.org/ns/1.0}p'):
            t=norm(''.join(para.itertext()))
            w.update(re.findall('[a-z]+',t))
            e.update(re.findall(r"\bm['’]\s*([a-z]+)",t))
        docs.update(w); elisions.update(e)

# These five clear strings are printed in the two facsimiles. Only the first
# two are calibration constraints; the last three are independent by date.
A=[('5594','m', '18930514-R'),('8972','ont','18930514-R'),
   ('5704','m','18930515-R1'),('3433','s','18930515-R1'),('1584','e','18930515-R1')]
def surfaces(t):
    # Allow alternative whole headwords separated by punctuation, and explicit
    # syllables. Do not select arbitrary words out of prose definitions.
    t=norm(t).strip(' .;:!')
    a=[]
    for p in re.split(r'[,;]',t):
        p=p.strip(' .;:!')
        p=re.sub(r'\s*\(\s*sy[^)]*\)\s*','',p).strip(' .;:!')
        if re.fullmatch('[a-z]+',p):a.append(p)
    return a

def check(t,aff):
    if not t:return 'missing',[]
    cand=[]
    for w in surfaces(t):
        c=elisions[w] if aff=='m' else docs[w+aff]
        if c>=2:cand.append((w,c))
    return ('pass' if cand else 'fail'),cand

out={'novels':n,'minimum_docs':2,'source_hash':hashlib.sha256(Z.read_bytes()).hexdigest(),'anchors':A,'editions':{}}
for year,pagination in ((1879,s.EDITION_1879),(1889,s.EDITION_1889)):
    book=s.indexer_edition(year,pagination)
    look={(a,p,l):check(t,a) for a in ('m','ont','s','e') for p,rows in book.items() for l,t in rows.items()}
    passed=[]; missing_train=0; observed_train=0; observed_hold=0; possible=[]
    for order in itertools.permutations(range(4)):
        def coords(g):return int(g[order[0]]+g[order[1]]),int(g[order[2]]+g[order[3]])
        for shift in range(100):
            for ls in (-1,0,1):
                z=[]
                for g,a,im in A:
                    p,l=coords(g);p=(p+shift)%100;l=(l+ls)%100
                    st,c=look.get((a,p,l),('missing',[]))
                    z.append(dict(g=g,affix=a,image=im,page=p,line=l,entry=book.get(p,{}).get(l),state=st,candidates=c))
                train=[x['state'] for x in z[:2]]; hold=[x['state'] for x in z[2:]]
                if 'missing' in train:missing_train+=1
                else:observed_train+=1
                if 'fail' not in train and 'fail' not in hold:possible.append(dict(order=order,shift=shift,line_shift=ls,checks=z))
                if train==['pass']*2:
                    if 'missing' not in hold:observed_hold+=1
                    passed.append(dict(order=order,shift=shift,line_shift=ls,checks=z,hold_pass=hold.count('pass'),hold_missing=hold.count('missing')))
    passed.sort(key=lambda x:(-x['hold_pass'],x['hold_missing']))
    # Free permutation of pages: per-position constraints, same cipher page
    # must select the same book page; distinct cipher pages cannot collide.
    free=[]
    for order in itertools.permutations(range(4)):
        for ls in (-1,0,1):
            constraints=collections.defaultdict(list)
            for g,a,im in A:
                p=int(g[order[0]]+g[order[1]]);l=(int(g[order[2]]+g[order[3]])+ls)%100
                constraints[p].append((a,l,g))
            sets={p:[q for q in book if all(look.get((a,q,l),('missing',[]))[0]=='pass' for a,l,g in v)] for p,v in constraints.items()}
            # Existence of an injection without enumerating all assignments.
            ordered=sorted(sets,key=lambda p:len(sets[p])); matching={}
            def dfs(p,seen):
                for q in sets[p]:
                    if q in seen:continue
                    seen.add(q)
                    if q not in matching or dfs(matching[q],seen):matching[q]=p;return True
                return False
            yes=all(dfs(p,set()) for p in ordered)
            free.append(dict(order=order,line_shift=ls,possibilities={str(p):q for p,q in sets.items()},injection_exists=yes))
    out['editions'][year]=dict(pages=len(book),cells=sum(map(len,book.values())),observed_train=observed_train,missing_train=missing_train,train_pass=passed,observed_hold_given_train_pass=observed_hold,possible_including_missing=possible,free_page_permutation=free)
    print(year,'pages',len(book),'train observed',observed_train,'train pass',len(passed),'hold fully observed',observed_hold,'all 5 pass',sum(x['hold_pass']==3 for x in passed),'non-refuted with missing',len(possible),'free page permutation',sum(x['injection_exists'] for x in free),flush=True)
    for x in passed[:3]:print(x,flush=True)
with (E/'chatgpt_key15_sittler_affixes.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
````
