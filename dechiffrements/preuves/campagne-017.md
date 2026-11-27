# Campagne 017 — nouveaux répertoires mixtes et contraintes matérielles

Base distante vérifiée : ea9b2eb8ea4b02b235cc67d0c8b43f780ddb9cbc (campagne 016). Manifeste 016 intégralement vérifié. MIX17 réservé à ChatGPT ; KEY15-BOOK à Codex, ainsi que FIFTYTWO-EXT. Aucune modification du corpus, des transcriptions, de la table Landais ni du catalogue. Les vérificateurs reproduisent leurs sorties bit à bit : 295 confirmations.

## Deltheil : six bandes mobiles

Source : Valerio, *De la cryptographie*, 1896, deuxième partie, pp.4–7, reproduit le mécanisme de Deltheil (Revue militaire universelle, 1 octobre 1892, pp.42–53). PDF local ../Figaro/Audit/sources/bibliographie/traites/Viaris-De-la-cryptographie.pdf, vues PDF 293–296 rendues à 1800 pixels et lues. Six bandes numérotées 000–599, 70 lignes contiguës exposées sur chacune ; permutation des bandes et glissement. Le code mélange syllabes, lettres, chiffres et conventions privées. Une clé de bandes fixe exige, pour chaque centaine, max−min <=69. Le programme permet même 31 positions de départ (0..30) là où le texte en annonce 30, pour ne pas exclure sur une convention de bord. Une permutation des six bandes ne répare pas cette contradiction. Contrôle positif historique : bornes non nulles relevées p.7, [9,68,123,169,225,322,375,433,471,516,573] compatibles. Contrôles synthétiques 30/99 compatible, 29/99 incompatible, 600 hors domaine.

Test sur 49 annonces nº1, 574 couples. Deux interprétations : les deux nombres comme codes autonomes (1148 occurrences), ou seulement la première coordonnée (574, modèle incomplet mais nécessaire). Quatre cohortes chronologiques 13/12/12/12 : aucune ne permet une clé fixe, y compris le premier lot d'apprentissage ; pas de prédiction positive à revendiquer. Même avec clé différente à chaque annonce, seulement 19/49 (deux nombres) ou 24/49 (première coordonnée seule) compatibles. Le scan du 27/11/1892, vérifié visuellement, contient 391 et 310, écart 81 >69. L'algorithme de partition contiguë minimale utilise la propriété héréditaire de la contrainte : prendre le plus long préfixe compatible est optimal pour cette borne. Distribution en nombre de segments pour les deux coordonnées : 1:19, 2:12, 3:4, 4:8, 5:2, 6:2, 7:2 ; première coordonnée : 1:24, 2:11, 3:8, 4:6. Il s'agit de bornes sur des changements nécessaires dans ce modèle, pas de clés effectivement utilisées. Les changements arbitraires de bandes à l'intérieur du texte, les autres transformations et la vraie signification des couples ne sont pas réfutés.

## Armand Coste (1888) : structure des sections, contrôles transversaux

Sources matérielles : https://jmcvey.net/cable/ (notice Coste, reproductions pp.221–222, 500–501, 617–618, consultées via recherche web ; pas de téléchargement Android natif, accès HathiTrust refusé). Le répertoire comporte des groupes usuels, des cases privées, des syllabes et des mots libres destinés aux clés. Le test porte exclusivement sur les intervalles lisibles dans les extraits : 13271–13347 (général imprimé), 23324–23403 (cases privées), 28982–29109 (extrait syllabique), 30918–31547 (mots libres pour clés). La notice situe le début des groupes généraux à 8001 ; les valeurs inférieures peuvent représenter des nombres et ne prouvent pas à elles seules une incompatibilité. La table complète n'est pas obtenue.

Projection décimale p*100+r pour nº1, nombres imprimés pour les autres. Nº1 : 134/574 sous 8001, zéro dans le premier extrait, deux dans les cases privées (23332 répété le 12/2/1893, scan revu), trois dans la zone syllabique (29028, 29017, 29012), dix dans la zone des clés. 1879 : 11/95 sous 8001, un dans les mots libres ; 1886 : 50/223 sous 8001, un syllabique et un mot libre. Ces deux lots sont antérieurs à l'édition étudiée, les comptes bruts incluent l'erratum dans le lot 1886. Sept annonces à quatre chiffres : 128/172 occurrences sous 8001, aucun hit dans les quatre extraits ; groupes non accolés seulement. Les cas privés et mots de clé ne peuvent être pris pour des traductions. Aucun alignement sémantique vérifié.

Quatorze mots de transmission à six lettres lus p.617 : essais exacts, préfixes/suffixes de 4–6 caractères, puis suppressions ordonnées libres (diagnostic de faux positifs, non règle historique). Dans les 55 V et 21 P-C, aucun mot entier ou fragment de cinq lettres ; seule concordance fixe de quatre lettres AMAS (suffixe de DAAMAS, P 10/7). Les suppressions libres donnent BARO à partir de BARYCO dans P-C 4/7 et V 16/8 (scans revus), mais BARO est déjà un candidat calendrier/rang 11 ; aucun sens de Coste ne prédit ces deux contextes. Ne pas traiter ce recoupement comme preuve d'un répertoire commun. BODI 25/9/1896 : nouvelles tentatives via item Gallica et région d'image inaccessibles, aucun fac-similé lisible.

## AIM : hypothèse grammaticale nouvelle

Réutilisation des 1 345 entrées Landais et des lectures 015 ; pas de nouvelle transcription. L'existence historique de groupes grammaticaux dans Brunswik motive le test : chaque intercalaire pourrait coder une classe grammaticale du terme précédent, suivant, ou de la paire. Catégories lexicales larges attribuées aux lectures littérales, alternatives conservées ; inconnu écarté. Dix frontières de janvier en apprentissage, quatorze de février en validation. Intersection des classes possibles pour une même lettre. Précédent : d,m contradictoires en apprentissage, 1/7 cas évaluables compatibles en février. Suivant : m,x contradictoires, 0/7 ; paire : d,m,x contradictoires, 0/6. Exclut la classe grammaticale fixe sous ces lectures, non un accord, une flexion, un signe contextuel ou du bruit. Les quatre annonces appartiennent à la même correspondance : séparation temporelle et non preuve sémantique indépendante. Aucune valeur littérale nouvelle.

## Mailhol, Bazeries et contributions Codex

Galland, *An historical and analytical bibliography of the literature of cryptology* (1945), p.117, signale plus de 13 000 mots et phrases dans Mailhol et renvoie à Lange/Soudart (XV). Source secondaire, sans table ; https://archive.org/search?query=Galland+historical+analytical+bibliography+cryptology. Une copie est attestée par le lot 409 Crait + Müller, 19/09/2025, https://www.gazette-drouot.com/lots/30368501-cryptographie-science-des--- ; Codex a contrôlé la photo de la reliure « D. DE MAILHOL / DICTIONNAIRE / DE / CRYPTOGRAPHIE ». Livre fermé, pas de page exploitable, pas de contact. Codex a vérifié deux notices Bibliographie de la France 1885, partie officielle : p.715 (n1020, notice 11598, 17 novembre, imprimeur Morieu), p.763 (n1068, notice 12269, 7 décembre, imprimeur Noizette), même collation XII–544 p. et prix 5 francs. N'en déduire ni deux clés ni deux paginations. Rapport codex-key15-book.md ; KEY15-BOOK reste à Codex. FIFTYTWO-EXT : Codex annonce 111 OCR locaux et 146 fascicules (664 pages) sans témoin extérieur ; trois lectures partielles de la série 52 proposées par lui, non promues. Rapports codex-52-read.md et codex-52-external.md conservés sans duplication. Bazeries original, Mailhol intégral et Coste intégral toujours non obtenus. Aucun nouveau témoin discriminant indépendant pour MIG/BMA et M1/B4/M9 ; ne pas répéter les tests de segmentation antérieurs sans source.

## Reproductibilité et limites

Depuis Figaro_collab : python experiments/chatgpt_mix17.py > /tmp/mix17.json ; cmp /tmp/mix17.json experiments/chatgpt_mix17.json. Rejeu bit à bit réussi. Le script contrôle les empreintes des images de chaque TSV avant traitement et enregistre celles des sources, dont les quatre vues Deltheil. Manifeste SHA256 séparé. Les sorties intégrales sont locales ; la publication contient le script et les résultats synthétiques. Aucun nouveau déchiffrement confirmé, aucune clé exploitable. Un auxiliaire minimal a échoué avant résultat ; aucune contribution auxiliaire à attribuer. Diagnostic détaillé séparé en local, pas de modification des réglages à chaud. Clôture bornée de MIX17, non du projet : priorité aux tables originales et aux témoins hors série, à la restauration des auxiliaires, sans interrompre Codex.

## Script reproductible

```python
"""MIX17: tests of new documentary mechanisms; not a plaintext solver.
Deltheil sliding bands (Valerio 1896 II pp.4–7), Coste 1888,
and grammatical marker hypothesis for AIM (compare Brunswik pp.4–5).
All inputs immutable; no corpus or catalogue updates.
"""
import csv, json, re, hashlib, collections, itertools
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes/preuves'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
    rows=list(csv.DictReader(p.open(),delimiter='\t'))
    for r in rows:
        im=r['image']; assert sha(R/'01_Cryptogrammes'/im[:4]/(im+'.jpg'))==r['sha256']
    return rows
# Deltheil six bands of 100 numbers 0..599; 70 consecutive cells per band.
# Allow 31 starts including both endpoints (source says 30 positions).
# This makes the rejection conservative. No permutation can repair a span.
def starts(seq):
    b=collections.defaultdict(list); bad=[]
    for n in seq:
        if not 0<=n<600:bad.append(n)
        else:b[n//100].append(n%100)
    s={i:[a for a in range(31) if all(a<=v<=a+69 for v in b[i])] for i in range(6)}
    return s,bad
def feasible(seq):
    s,bad=starts(seq);return not bad and all(s.values())
def describe(seq):
    s,bad=starts(seq)
    return {'n':len(seq),'starts':s,'bad':bad,'feasible':feasible(seq)}
# Positive witness: min/max in six bands on Valerio p.7 (printed frequency table).
control=[9,68,123,169,225,322,375,433,471,516,573]
assert feasible(control) and feasible([30,99]) and not feasible([29,99]) and not feasible([600])
def pairs(r):return [tuple(map(int,m)) for m in re.findall(r'(?<!\d)(\d+),(\d+)(?!\d)',r['chiffre'])]
rows=load(P/'livre-1892-1893.tsv')
assert len(rows)==49
def flat(r,mode):
    return [v for a,b in pairs(r) for v in ((a,b) if mode=='both' else (a,))]
def min_segments(seq):
    # Greedy longest feasible prefix is optimal for hereditary contiguous-window
    # feasibility; if a singleton is invalid, no partition can succeed.
    if not all(feasible([n]) for n in seq):return None
    parts=[]; cur=[]
    for n in seq:
        if cur and not feasible(cur+[n]):parts.append(cur);cur=[]
        cur.append(n)
    if cur:parts.append(cur)
    return parts
out={'deltheil':{'historical_control':describe(control),'models':{}}}
for mode in ('both','first_only'):
    rs=[(r['image'],flat(r,mode)) for r in rows]
    cohorts=[rs[:13],rs[13:25],rs[25:37],rs[37:]]
    train=[x for _,s in cohorts[0] for x in s]
    t, bad=starts(train)
    # No holdout claim when the training window is impossible.
    out['deltheil']['models'][mode]={
        'cohorts':[{'ads':[im for im,_ in c],**describe([x for _,s in c for x in s])} for c in cohorts],
        'training_feasible':not bad and all(t.values()),
        'per_ad':[{'image':im,**describe(s),'minimum_segments':min_segments(s)} for im,s in rs],
        'limit':'First-only ignores the second coordinate. Both assumes two distinct code numbers per printed pair. Free band changes between symbols remain possible and are not refuted.'}
# Coste: material p.221/222 (general entries 13271–13347), p.500/501
# (available manuscript entries), p.618 (syllable table displayed), p.617
# (explicit free words for keys 30918–31547). Ranges are NOT full index.
ranges={'general_printed_pp221_222':(13271,13347),'manuscript_pp500_501':(23324,23403),
        'syllable_sample_p618':(28982,29109),'free_key_words_p617':(30918,31547)}
out['coste']={'ranges':ranges,'numeric':{},'literal_syllable_example':{},'limits':
    'Printed sample ranges only; not all cells verified; 8001 is the first general code per catalogue description. Codes below it could be numerical values. Free-key numbers may be control tokens. No original full table.'}
families={'no1':rows,'1879':load(P/'5225-444-transcriptions.tsv'),'1886':load(P/'77-90-transcriptions.tsv'),
          'four_digits':load(P/'groupes-quatre-chiffres.tsv')}
for name,rr in families.items():
    occ=[]
    for r in rr:
        vals=[a*100+b for a,b in pairs(r)] if name=='no1' else [int(v) for v in re.findall(r'(?<![\d?])\d{4,5}(?![\d?])',r['chiffre'])]
        occ.extend((r['image'],v,i,len(vals),r['chiffre']) for i,v in enumerate(vals))
    out['coste']['numeric'][name]={'ads':len(rr),'occurrences':len(occ),'below_general_8001':sum(v<8001 for _,v,_,_,_ in occ),
        'range_hits':{k:[{'image':im,'value':v,'index':i,'length':n,'context':s} for im,v,i,n,s in occ if lo<=v<=hi] for k,(lo,hi) in ranges.items()}}
# Visually read unambiguous six-letter examples on Coste p.617.
sample='detuga aforem daamas baryco dearum irasco cucubo epidio climax erutus apparo erodis effodi concha'.split()
assert all(len(w)==6 for w in sample)
# Direct word, fixed leading/trailing clipping, and general ordered deletion
# (upper-bound diagnostic, not historically prescribed).
for name,f in [('V','v-corps.tsv'),('PC','p-c-1896.tsv')]:
    rr=load(P/f)
    tokens=collections.defaultdict(list)
    for r in rr:
        for w in sorted(set(re.findall(r'\b[a-z]+\b',r['chiffre'].lower()))):tokens[w].append(r['image'])
    model={}
    for n in (4,5,6):
        for kind in ('prefix','suffix','subsequence'):
            mapping=collections.defaultdict(set)
            for w in sample:
                ks=[w[:n]] if kind=='prefix' else [w[-n:]] if kind=='suffix' else [''.join(w[i] for i in p) for p in itertools.combinations(range(6),n)]
                for k in ks:mapping[k].add(w)
            model[f'{kind}_{n}']={'possible':len(mapping),'hits':{w:{'source_words':sorted(mapping[w]),'ads':tokens[w]} for w in sorted(mapping.keys()&tokens.keys())}}
    out['coste']['literal_syllable_example'][name]={'ads':len(rr),'models':model}
# AIM grammar markers, literal dictionary labels only, not reconstructed context.
# Conservative possibilities, including ambiguous separator/word senses.
pos={
'102.2':{'N'},'437.6':{'ADJ'},'565.21':{'N'},'373.3':{'NUM'},'163a17':{'ADJ'},
'448?14':{'NUM','N'},'42.14':{'V'},'43a18':{'ADV'},'173.6':{'NUM'},
'319a14':{'PREP','ADV'},'448.14':{'NUM'},'565a15':{'V'},'380.5':{'N'},'442.12':{'N'},
'411a6':{'ADJ','N'},'282a8':{'N'},'406a7':{'N'},'353.12':{'N','INTJ'},'401a19':{'N'},
'535a24':{'N'},'575a4':{'PRON'},'15a28':{'N'},'61.21':{'N'},'534.23':{'ADV'},
'50a5':{'N'},'329,25':{'N','V'},'400.10':{'ADV'}}
land=E/'chatgpt_key15_landais.json'; data=json.loads(land.read_text())
edges=[]
for d,rr in data['rows'].items():
    for i,z in enumerate(rr):
        if z['type']=='I':
            a,b=rr[i-1]['token'],rr[i+1]['token']
            edges.append({'date':d,'letter':z['token'],'previous':a,'next':b,
                          'previous_pos':sorted(pos.get(a,[])),'next_pos':sorted(pos.get(b,[]))})
def f(e,axis):
    a,b=e['previous_pos'],e['next_pos']
    return set(a if axis=='previous' else b if axis=='next' else [x+'>'+y for x in a for y in b])
models={}
for axis in ('previous','next','pair'):
    allowed={};cal=[];val=[]
    for e in edges:
        if e['date'][4:6]!='01':continue
        v=f(e,axis)
        if not v:continue
        l=e['letter'];allowed[l]=allowed.get(l,v)&v;cal.append(e)
    for e in edges:
        if e['date'][4:6]!='02':continue
        v=f(e,axis);l=e['letter']
        if not v or l not in allowed or not allowed[l]:continue
        val.append({**e,'allowed':sorted(allowed[l]),'compatible':bool(v&allowed[l])})
    models[axis]={'train_occurrences':len(cal),'allowed':{k:sorted(v) for k,v in sorted(allowed.items())},
                  'contradictory_training_letters':sorted(k for k,v in allowed.items() if not v),
                  'test':val,'test_compatible':sum(e['compatible'] for e in val)}
out['aim_grammar']={'edges':edges,'models':models,'limits':'Hand-coded broad lexical categories, not inflection. No claim about contextual or variable markers; four ads same correspondence; not independent truth-grounded plaintext.'}
out['sha256']={str(p.relative_to(E.parents[1])):sha(p) for p in [land,P/'livre-1892-1893.tsv',P/'5225-444-transcriptions.tsv',P/'77-90-transcriptions.tsv',P/'groupes-quatre-chiffres.tsv',P/'v-corps.tsv',P/'p-c-1896.tsv',R/'Audit/sources/bibliographie/traites/Viaris-De-la-cryptographie.pdf',*(E/'mix17_deltheil').glob('vue-*.png')]}
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))

```

## Manifeste SHA256 local

```text
7df6856b31dc7637ff0f304d9c1e9257f95d2f1823db9dfd3206bfa2bff24b35  experiments/chatgpt_mix17.py
a49411d88a6386beb232e3eda5ae46fb4ef8fb59c242457874b45ad98a8fadf4  experiments/chatgpt_mix17.json
586a2e24498fb983752bbc2113fcaccd9b235b61ef977ab9a6532e80273a1ad1  experiments/mix17_deltheil/vue-293.png
6d45bfe90c56019ffd8f6ee74a89a391504f8b83c939fdd2f0c24c4178275f9e  experiments/mix17_deltheil/vue-294.png
69ab8f107920326509773a4fcce0e7a7ecfd0aa8ffe4364969bd6a6a7ef7ece7  experiments/mix17_deltheil/vue-295.png
b5bb212d47ce647391dd7d3835289fd39af8afd26a5b67e3b241dee9c60ff7aa  experiments/mix17_deltheil/vue-296.png
cfc90e52e8c7faf8b70ce6a6c972fa65acf29c864b2b4e5a17e5909da7bbe6db  reports/chatgpt-campagne-017.md
```
