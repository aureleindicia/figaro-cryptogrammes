# Campagne 015 — complément KEY15-LANDAIS, 27 novembre 2026

## État et méthode

Base distante vérifiée : d1731bba28341575aea67b7b055988afaad2cb5b. La campagne 015 initiale existait localement (KEY15 terminée), sans publication distante ; ses 18 fichiers ont passé leur manifeste SHA-256. Aucune transcription, entrée de catalogue ou résultat antérieur modifié. Les quatre blobs lectures.jsonl, v-corps.tsv, p-c-1896.tsv, mig-bma-numeros.tsv concordent entre Android et main (6c813f779557fcb0a6b0fe10ea6d60c5d568daaa, 85d5e843b20116936c6256d29baa01640a738c4c, c448cc8b6ebdb9d61a39cac9225c07fdee5a84fa, 144400a1a8e54e62be0010277431a2d02e4a16a9). Ce contrôle ne garantit pas l'identité de tous les fichiers. Les deux vérificateurs du catalogue ont reproduit exactement leurs sorties de référence. 295 confirmations inchangées.

## Répertoire Landais : extension physique puis consolidation

Les 20 images générées pendant 014 ont été vérifiées par PIL ; 19 intactes, 329.png tronquée. Le fichier d'origine est préservé ; la page 329 a été régénérée séparément par `pdftoppm -f 343 -l 343 -scale-to 1800 -png -singlefile ../Figaro/Audit/sources/bibliographie/lexiques/Landais-Petit-dictionnaire.pdf experiments/landais_key15_pages/329` et vérifiée. Les 17 pages restantes (15, 163, 258, 329, 353, 373, 380, 401, 406, 411, 436, 437, 442, 448, 534, 535, 565) ont été relues. Les quatre recadrages AIM du 20 et 25 janvier, 10 et 16 février 1882 ont été contrôlés.

`chatgpt_key15_landais.py` relève les préfixes de 20 colonnes en comptant les entrées grasses distinctes, sans décalage ajusté. Sur 36 occurrences numériques : 22 à séparateur explicite issues des nouvelles pages, 8 valeurs antérieures, 3 issues de 014-intercalaires, 2 séparateurs ambigus et 1 rang illisible. 14 contrôles historiques sur pages relues concordent au niveau du lemme. 163a17 est Demi (adj.), l'adverbe est au rang 18 ; la qualification antérieure était inexacte. 565a15 = Venir, 380.5 = Occasion, 442.12 = Prudence : lecture physique, mais texte clair historique du 25 janvier déjà connu. Les deux ambiguïtés restent ouvertes : 448?14 Quatre/Questeur, 329,25 Lèvre/Libeller ; 436a? reste sans rang (le numéro de page lui-même n'est pas entièrement assuré). 61.21 = Bidet et 102.2 = Châsse ne sont pas corrigés pour les besoins de la phrase. Le 25 janvier donne littéralement « Moi Attendre t Aujourd’hui de Deux r Demi m Jusque ou Jusques d Quatre b Venir si avez Occasion x Prudence » ; les lettres sont conservées sans valeur attribuée.

`chatgpt_key15_landais_key.py` consolide les préfixes physiques des trois JSON corrigés et du dictionnaire littéral du script messages_extended (dont new_prefixes est vide à cause d'un alias de dictionnaire). Extraction AST sans exécution du script ancien. 70 colonnes, 1 345 coordonnées, aucune divergence entre les entrées de ces quatre sources sélectionnées ; ce ne sont ni 1 345 groupes observés dans des annonces ni une édition intégrale. Le répertoire est utilisable prospectivement sur toute coordonnée couverte, sans choix contextuel. Les sources sont conservées par entrée, les conflits éventuels ne sont pas écrasés. Les deux sens d'un séparateur manquant sont rendus explicitement, un rang illisible reste inconnu. Contrôles de fonctionnement : 317.23 Je, 532a28 Te, 61.21 Bidet, 102.2 Châsse, 565a15 Venir, 380.5 Occasion, 442.12 Prudence, les deux ambiguïtés ci-dessus, 436a? et 999.1 (absent). Export répété identique. Exemple : `python experiments/chatgpt_key15_landais_key.py 565a15 448?14 436a?` (citer les arguments dans le shell si nécessaire).

## Intercalaires et transfert entre corpus

`chatgpt_key15_landais_format.py` : 54 caractéristiques (coordonnée, chiffres, colonne, première/dernière lettre et longueur du mot, sommes/différences de paires, décalages de César). Calibrage sur 10 frontières de janvier, contrôle sur 14 de février, exclusions selon données illisibles. 10 fonctions déterministes sur l'apprentissage parcellaire, 0 bijective, maximum 1 succès sur le contrôle parmi ces 10 ; aucun modèle déterministe n'explique le contrôle. Les meilleurs César à 3/10 sur janvier (rang/somme suivants) obtiennent 1/12 en février. La propriété 24/24 frontières N-N de 014 est confirmée structurellement, sans preuve que les lettres soient nulles ; même correspondance, pas de validation sémantique indépendante.

Crible des 1 253 OCR : coordonnées page ≤590, rang 1–45, trois coordonnées dont une avec a, ou deux intercalaires isolés ; strict = trois coordonnées dont deux avec a et une frontière avec lettre isolée. Neuf candidats : deux contrôles stricts AIM (16 février et 7 janvier sous nom sans AIM, déjà connu), un contrôle AIM du 20 janvier et six candidats larges vérifiés sur fac-similés (CHERY 8 novembre 1889 et nº1 des 26 février, 10 janvier, 17 février, 20 mars, 7 janvier 1893). Ces six appartiennent à des formats distincts connus. La série nº1 a également des intercalaires et couples numériques, mais des rangs plus élevés et aucun transfert lexical Landais démontré. Sur 4 054 métadonnées, douze correspondances de noms/méthodes dont AIMEE 1876 faux positif ; aucun nouveau témoin indépendant. Les JSON des deux expériences Landais sont reproduits bit à bit par leurs scripts.

## Recherche ciblée dans l'OCR BnF

`chatgpt_key15_bnf_transfer.py` exploite l'archive locale Le-Figaro-OCR-1875-1900.zip (582 578 612 octets, 6 761 fascicules). Mode ciblé : 1 311 fascicules 1880–1883 pour AIM, 577 fascicules 1887–1891 pour M1 et MIG. Signatures et formes, sans imposer un groupe lexical déjà connu. Un seul traitement, terminé sans erreur ; pas de seconde exécution lourde. Résultats : AIM 9 fenêtres/9 dates, 8/12 dates témoins disponibles retrouvées, seul nouveau candidat 1 octobre 1882 p4 = publicité de vêtements. M1 1 fenêtre/date, 1/20 dates disponibles sur 70 connues ; 6 juin 1888 déjà connu. MIG 77 fenêtres/34 dates, 14/27 témoins disponibles sur 142 dates connues, les 14 dates avec signature sont déjà connues ; 20 dates nouvelles sans signature, extraits boursiers ou listes numériques, aucun encart crédible. Les fenêtres peuvent se recouvrir, la concordance d'une date n'identifie pas seule une annonce. Les 3 fascicules disponibles en 1888 et 90 en 1889 expliquent une partie de la faible couverture. Sortie complète avec provenance et empreintes des membres touchés conservée. Aucun transfert nouveau confirmé ; cette recherche n'exclut pas les témoins non détectés ou absents de l'archive.

## Coordination et état scientifique

Codex a terminé V-EXTERNAL : témoin A du 16 octobre déjà publié en 008 ; BODI 25 septembre 1896 p6, date prédite 27 septembre, demeure candidat OCR. Sur 20 dates manquantes parmi 73, BODI seul candidat distinct, VAC(O) faux positif Zevaco. Vignette Europeana 400×569 insuffisante, Gallica HTTP 403, tailles supérieures renvoient le même JPEG. Empreinte de la vignette contrôlée. Voir rapport Codex et script calendrier. KEY15-BOOK est encore réservé à Codex ; rapport intermédiaire du 27 novembre : Duckett p237, 153 notices, 129 images, 95 numéros attendus selon OCR, 0 fenêtre au seuil .77 ; p236 30 notices seulement, pause pour ménager le téléphone. Sommer 1882 p74 CŒUR mais p10 ACRE–ADHE (contre l'ancre hypothétique AIME) ; pas de validation de la seconde coordonnée. Magasin pittoresque 1892 p123 décrit réellement page + rang et entrées lettres/syllabes/mots/phrases, homophones par répétition. Boulanger–Dillon renvoie à Sittler (Bazeries 1901), déjà testé. Ceci atteste un mécanisme historique, pas la clé des séries nº1 ou V. Attribution et détails : reports/codex-key15-book.md. Ne pas traiter la tâche comme terminée.

Les deux auxiliaires MIG et M1 ont été invités (run 51a1f424-d395-457e-9a4b-ad82ed0090f3) : la limite précédente n'a pas bloqué cette fois. Tous deux ont ensuite échoué au démarrage (page ouverte, aucune réponse remontée dans le délai). Aucun résultat auxiliaire, aucune nouvelle tentative identique, valeur actuelle exacte de la limite non accessible. Les cribles MIG/M1 ci-dessus ont été effectués par le coordinateur. Consigne utilisateur relayée par Codex : limiter CPU/RAM/batterie/chauffe, un seul traitement lourd et OCR monothread ; reprise légère sur caches privilégiée.

## Reprise

Pas de nouvelle famille de clés indépendante, pas de confirmation ajoutée ; le résultat positif est l'instrument Landais de 1 345 coordonnées avec provenance. Pour poursuivre : faire examiner BODI et le 30 mai 1875 sur des images natives ; chercher des répertoires à unités hétérogènes effectivement datés, puis fixer la règle de numérotation sur un sous-ensemble et tester des annonces distinctes sans ajustement. M1 et MIG : priorité à de nouveaux fascicules hors couverture BnF ou parallèles en clair indépendants ; ne pas répéter les modèles déjà réfutés. Ne pas relancer l'OCR massif sans coordination. Les scripts et JSON `chatgpt_key15_landais*`, `chatgpt_key15_bnf_transfer*`, les images et les manifestes restent dans experiments/ et reports/. Reproduction légère : scripts Landais en stdout, comparer au JSON ; BnF seulement à nouveau si la charge est acceptable. Les limites et contre-tests demeurent attachés aux résultats.

## Annexes reproductibles (rapports Codex attribués, état intermédiaire de BOOK)

### `reports/chatgpt-campagne-015-landais.sha256`

````text
c24ee04964ae0d94dc7b4c36d79d04cfcd8ba894acd2bdcd64849aa21c133896  experiments/chatgpt_key15_landais.py
36d6c48e150ec41051fd6631ef5619134836a93928341419ca85b630eb3ff872  experiments/chatgpt_key15_landais.json
bd76bedbd4f6ff96429eb524bb363d0ec9603a5ed2ed7db261ff03cc17856e1e  experiments/chatgpt_key15_landais_format.py
31d1aa65f9871f23b5abef339356dd40f3cfa0aac76e9e8e4fcacce7bc649de0  experiments/chatgpt_key15_landais_format.json
48ad6044bf262e95f90dbdfa309d1f2443d40b733b2b45a2dc489505bcb65165  experiments/chatgpt_key15_landais_key.py
628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf  experiments/chatgpt_key15_landais_key.json
745de4a2ad70fed1e474e226c3fb54a3b5051a1ec342073a97a0a1a3f894082c  experiments/chatgpt_key15_bnf_transfer.py
904098c88aa9a3ae6414a65476783a90e318782f9b77950590091159489b8d48  experiments/chatgpt_key15_bnf_transfer.json
c5786165975db7aec7f83044bf8cbfa7de9ac56d306247dd557bf68868b75cac  reports/chatgpt-campagne-015-landais.md
````

### `experiments/chatgpt_key15_landais.py`

````python
"""KEY15: literal rank lookup from newly read 17 Landais pages.
No context choice for a missing separator or unreadable rank.
Historic labels known; no independent prospective plaintext claim.
"""
import collections, contextlib, hashlib, io, json, re, unicodedata
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    from landais14_intercalaires import ADS, COLS as OLD_COLS, kind
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'
P=R/'07_Decouvertes'
# Each sequence is the bold-entry prefix from top of indicated printed column;
# separate articles count separately, not synonyms on same line.
fresh={
'15a':"Aîné|Aînesse|Ains|Ainsi|Air|Airain|Aire|Airée|Airelle|Airer|Airure|Ais|Aisance|Aise (nom)|Aise (adj.)|Aisé|Aisément|Aisselle|Aisson|Ajonc|Ajournement|Ajourner|Ajouté|Ajoutée|Ajouter|Ajoutoir|Ajustage|Ajustement",
'163a':"Déménagement|Déménager|Démence|Démener|Démenti|Démentir|Démérite|Démériter|Démesuré|Démesurément|Démettre|Démeublement|Démeubler|Demeurant|Demeure|Demeurer|Demi (adj.)|Demi (adv.)",
'258a':"Gazonnant|Gazonnement|Gazonner|Gazonneux|Gazouillement|Gazouiller|Gazouillis|Geai|Géant|Gecko|Géhenne|Geindre (verbe)|Geindre (nom)|Gélasin|Gélatine|Gélatineux|Gelée",
'329.':"Leur (nom)|Leur (pronom)|Leurre|Leurrer|Levain|Levant|Levanti|Levantin|Levantine|Lève|Levée|Lever (nom)|Lever (verbe)|Lever-Dieu|Leveur|Léviathan|Levier|Lévière|Lévigation|Léviger|Lévite|Lévitique|Levrauder|Levraut|Lèvre",
'329a':"Levron|Levûre|Lexicographe|Lexicographie|Lexicographique|Lexicologie|Lexique|Lez|Lézard|Lézarde|Lézardé|Liais|Liaison|Liaisonner|Liane|Liant|Liard|Liarder|Liardeur|Liasse|Libage|Liban|Libation|Libelle|Libeller",
'353.':"Méprisable|Méprisablement|Méprisant|Méprise|Mépriser|Mer|Mercantile|Mercantilement|Mercenaire|Mercenairement|Mercerie|Merci",
'373.':"Nettoiement ou Nettoyage|Nettoyer|Neuf (numéral)",
'380.':"Obusier|Obvier|Obvoluté|Occase|Occasion",
'401a':"Pastiche|Pastillage|Pastille|Pastoral|Pastorale|Pastoralement|Pastoreau|Pat|Pât|Patache|Patagon|Pataraffe|Patard|Patate|Patatras|Pataud|Patauger|Pâte|Pâté",
'406a':"Pennatifide|Penne|Penné|Pennon|Pénombre|Pensant|Pensée|Penser (nom)|Penser (verbe)",
'411a':"Pétillement|Pétiller|Pétiolaire|Pétiole|Pétiolé|Petit",
'436a':"Principalité|Principauté|Principe|Principicule ou Principion|Printanier|Printanière|Printemps|Priori (à)|Priorité|Prise|Prisée|Priser|Priseur|Prismatique|Prisme|Prison|Prisonnier|Privatif|Privation|Privativement|Privauté|Privé (nom)|Privé (adj.)|Privément|Priver|Privilège",
'437.':"Privilégié|Prix|Probabilisme|Probabiliste|Probabilité|Probable|Probablement",
'442.':"Provisionnel|Provisionnellement|Provisoire|Provisoirement|Provisorat|Provocateur|Provocation|Provoquer|Proximité|Prude|Prudemment|Prudence",
'448.':"Quartinier|Quartz|Quartzeux|Quasi|Quasi-contrat|Quasi-délit|Quasimodo|Quaternaire|Quaterne|Quatorze|Quatorzième|Quatorzièmement|Quatrain|Quatre",
'448a':"Quémander|Quémandeur|Qu'en-dira-t-on|Quenotte|Quenouille|Quenouillée|Quenouillette|Quérable|Quercitron|Querelle|Quereller|Querelleur|Quérir|Questeur",
'534.':"Tenable|Tenace|Tenacement|Ténacité|Tenaille|Tenailler|Tenaillon|Tenancier|Tenant (adj.)|Tenant (nom)|Ténare|Tendance|Tendant|Tendelet|Tendelin|Tender|Tenderie|Tendeur|Tendineux|Tendon|Tendre (adj.)|Tendre (verbe)|Tendrement",
'535a':"Terrasse|Terrassement|Terrasser|Terrasseux|Terrassier|Terre|Terre-à-terre|Terreau|Terreauter|Terrein|Terre-neuvier|Terre-plein|Terrer|Terrestre|Terrestréité|Terreur|Terreux|Terrible|Terriblement|Terrien|Terrier (adj.)|Terrier (nom)|Terrifier|Terrine",
'565.':"Velu|Venaison|Vénal|Vénalement|Vénalité|Venant|Vendable|Vendange|Vendangeoir|Vendangeoire|Vendanger|Vendangeur|Vendémiaire|Vendetta|Vendeur (vendresse)|Vendeur (euse)|Vendication|Vendiquer|Vendition|Vendre|Vendredi",
'565a':"Vénerie|Vénérien|Venette|Veneur|Venez-y-voir|Vengeance|Venger|Vengeur|Veniat|Véniel|Véniellement|Veni-mecum|Venimeux|Venin|Venir",
}
fresh={k:v.split('|') for k,v in fresh.items()}
# Reuse documented readings for other pages. Keep source layers explicit.
historic={a:b for a,b in re.findall(r'\| (\d+[.a]\d+) \| ([^|]+?) \|',(P/'preuves/aim-landais.md').read_text())}
known={**historic,'173.6':'Deux','282a8':'Heure','10.18':'Adorer','406a9':'Penser'}
def lookup(s):
    m=re.fullmatch(r'(\d+)([.a?,])(\d+|\?)',s)
    if not m:return None
    pg,sep,rank=m.groups()
    if rank=='?':
        return {'unknown_rank':True,'column_entries':fresh.get(pg+sep,[])}
    i=int(rank)
    out={}
    for t in ('.','a') if sep in ('?',',') else (sep,):
        key=pg+t; c=key+rank
        if key in fresh and i<=len(fresh[key]):out[t]={'value':fresh[key][i-1],'source':'fresh_page'}
        elif key in OLD_COLS and i<=len(OLD_COLS[key]):out[t]={'value':OLD_COLS[key][i-1],'source':'014_intercalaires'}
        elif c in known:out[t]={'value':known[c],'source':'prior'}
        else:out[t]={'value':None,'source':'missing'}
    return out
rows={}
for d,s in ADS.items():
    rows[d]=[{'token':t,'type':kind(t),'reading':lookup(t) if kind(t)=='N' else None} for t in s.split()]
def norm(s):return unicodedata.normalize('NFC',s.lower()).split(' (')[0].split(',')[0].strip()
controls=[]
for k,v in historic.items():
    if re.fullmatch(r'(\d+[.a])(\d+)',k).group(1) not in fresh:continue
    z=lookup(k);a=next(iter(z.values()))
    if a['source']=='fresh_page':controls.append({'coordinate':k,'literal':a['value'],'historical':v,'lemma_match':norm(a['value'])==norm(v),'sense_discrepancy':k=='163a17'})
pages=sorted({int(re.match(r'\d+',k)[0]) for k in fresh})
files=[E/'landais_key15_pages/329.png' if n==329 else E/'landais14_rules_pages'/f'{n}.png' for n in pages]
files += [R/'01_Cryptogrammes/1882'/f'{d}-AIM.jpg' for d in ADS]
files += [P/'preuves/aim-landais.md',E/'landais14_intercalaires.py']
out={'columns':fresh,'pages':pages,'rows':rows,'historic_controls':controls,
     'counts':dict(collections.Counter('unknown_rank' if 'unknown_rank' in z['reading'] else 'ambiguous_separator' if len(z['reading'])>1 else next(iter(z['reading'].values()))['source'] for rr in rows.values() for z in rr if z['type']=='N')),
     'sha256':{str(f.relative_to(E.parents[1])):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},
     'limits':'Prefixes only except 436a full column; all same correspondence; historical plaintext known. Unknown rank not restored; comma not silently read as dot.'}
print(json.dumps(out,ensure_ascii=False,indent=2))

````

### `experiments/chatgpt_key15_landais_format.py`

````python
"""Format transfer across OCR and a held-date test of simple intercalaire rules.
The format detector does not depend on any exact known coordinate.
All 1253 OCR, including partial AIM controls; no claim about absent images.
"""
import collections, hashlib, itertools, json, re, unicodedata
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'
P=R/'07_Decouvertes'
src=E/'chatgpt_key15_landais.json'
o=P/'ocr.jsonl'; meta=R/'Audit/donnees/annonces.jsonl'
land=json.loads(src.read_text())
# Numeric bounds fixed from the physical size of the dictionary; comma allowed.
pattern=re.compile(r'(?<!\d)([1-9]\d{0,2})\s*([aA.,])\s*(\d{1,2})(?!\d)')
def format_features(s):
    coords=[m for m in pattern.finditer(s) if int(m[1])<=590 and 1<=int(m[3])<=45]
    edges=[(a.group(0),s[a.end():b.start()],b.group(0)) for a,b in zip(coords,coords[1:]) if re.fullmatch(r'\s*[a-zA-Z]\s*\.?\s*',s[a.end():b.start()])]
    return {'n':len(coords),'a':sum(m[2].lower()=='a' for m in coords),'edges':edges,'coords':[m.group(0) for m in coords]}
# Broad: 3+ plausible coordinates with at least one right-column mark,
# or >=2 intercalaire edges. Strict: >=3 coords, >=2 a, >=1 edge.
rows=[]
for x in map(json.loads,o.open()):
    f=format_features(x['ocr'])
    if (f['n']>=3 and f['a']>=1) or len(f['edges'])>=2 or 'AIM' in x['image']:
        rows.append({'image':x['image'],'strict':f['n']>=3 and f['a']>=2 and len(f['edges'])>=1,**f,'ocr':x['ocr']})
rows.sort(key=lambda x:(x['strict'],len(x['edges']),x['a'],x['n']),reverse=True)
# Metadata search with exact signature/method, not full-text coincidences.
mrows=[]
for x in map(json.loads,meta.open()):
    text=x.get('texte_clair') or ''
    method=x.get('methode') or ''
    if 'landais' in method.lower() or 'AIM' in x['image'] or re.search(r'\bR\s*\.\s*Y\s*\.?\s*$',text,re.I) or re.match(r'\s*A\s*\.?\s*I\s*\.?\s*M\s*\.?\s*[-–]',text,re.I):
        mrows.append({'image':x['image'],'method':method,'clear':text,'source':x.get('statut_source')})
# Simple letter models: a direct feature or one learned bijective substitution.
# Learn only January, freeze for February; unknown rank/sep not guessed.
def word(z):
    r=z['reading']
    if not r or len(r)!=1 or 'unknown_rank' in r:return None
    v=next(iter(r.values()))['value']
    if not v:return None
    return ''.join(c for c in unicodedata.normalize('NFKD',v.split(' (')[0].lower()) if 'a'<=c<='z')
def features(z):
    m=re.fullmatch(r'(\d+)([.a])(\d+)',z['token'])
    if not m:return {}
    p,s,r=m.groups();p=int(p);r=int(r);w=word(z)
    f={'page_mod26':p%26,'rank_mod26':r%26,'sum_mod26':(p+r)%26,
       'difference_mod26':(p-r)%26,'last_page_digit':p%10,
       'last_rank_digit':r%10,'digit_sum_mod26':sum(map(int,str(p)+str(r)))%26,
       'column':s,'rank':r,'page':p}
    if w:f.update({'first_letter':ord(w[0])-97,'last_letter':ord(w[-1])-97,'length':len(w),'length_mod26':len(w)%26})
    return f
edges=[]
for d,rr in land['rows'].items():
    for i,z in enumerate(rr):
        if z['type']!='I':continue
        a,b=rr[i-1],rr[i+1]
        f1,f2=features(a),features(b)
        f={**{'prev_'+k:v for k,v in f1.items()},**{'next_'+k:v for k,v in f2.items()}}
        for k in f1.keys()&f2.keys():
            if isinstance(f1[k],int) and isinstance(f2[k],int):
                f['pair_sum_'+k]=(f1[k]+f2[k])%26
                f['pair_diff_'+k]=(f2[k]-f1[k])%26
        edges.append({'date':d,'letter':z['token'],'features':f})
train=[e for e in edges if e['date'][4:6]=='01']; test=[e for e in edges if e['date'][4:6]=='02']
# Exclude missing feature values; require >=6 train and >=6 test.
# Report all models, no winner promoted after seeing test.
models=[]
for key in sorted({k for e in edges for k in e['features']}):
    tr=[(e['features'][key],e['letter']) for e in train if key in e['features']]
    te=[(e['features'][key],e['letter']) for e in test if key in e['features']]
    if len(tr)<6 or len(te)<6:continue
    values=collections.defaultdict(set)
    for v,l in tr:values[v].add(l)
    inverse=collections.defaultdict(set)
    for v,l in tr:inverse[l].add(v)
    deterministic=all(len(s)==1 for s in values.values())
    mapping={v:next(iter(s)) for v,s in values.items() if len(s)==1}
    predicted=[(v,l,mapping[v]) for v,l in te if v in mapping]
    m={'feature':key,'train_n':len(tr),'test_n':len(te),'deterministic_train':deterministic,
       'bijective_train':deterministic and all(len(s)==1 for s in inverse.values()),
       'test_predicted':len(predicted),'test_correct':sum(l==p for _,l,p in predicted),'predictions':predicted}
    # A Caesar shift is constrained to integer features with modulo 26.
    if all(isinstance(v,int) for v,_ in tr+te):
        shifts=collections.Counter((ord(l.lower())-97-v)%26 for v,l in tr)
        best=max(shifts.values()); shiftset=sorted(k for k,v in shifts.items() if v==best)
        m['caesar']={'train_correct':best,'shifts':shiftset,'test_correct_by_shift':{k:sum((v+k)%26==ord(l.lower())-97 for v,l in te) for k in shiftset}}
    models.append(m)
out={'format_candidates':rows,'metadata_candidates':mrows,'intercalaires':{'train_edges':len(train),'test_edges':len(test),'models':models},
     'sha256':{str(f.relative_to(E.parents[1])):hashlib.sha256(f.read_bytes()).hexdigest() for f in (src,o,meta)},
     'limits':'AIM source controls are two OCR only; pattern screening exploratory; January/February same correspondence, not independent. No semantic null-letter proof. Feature search does not exhaust possible codes.'}
print(json.dumps(out,ensure_ascii=False,indent=2))

````

### `experiments/chatgpt_key15_landais_key.py`

````python
"""Consolidate physical column prefixes, not contextual guesses.

Usage: python chatgpt_key15_landais_key.py [coordinate ...]
No arguments exports the key, with provenance and conflicts; arguments look up
literal entries. A missing separator is never supplied from context.
"""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

E = Path(__file__).resolve().parent
sources = ['chatgpt_landais14_messages.json', 'landais14_intercalaires.json',
           'chatgpt_key15_landais.json']
extended = 'chatgpt_landais14_messages_extended.py'
key = {}
for name in sources + [extended]:
    raw = (E / name).read_bytes()
    if name == extended:
        # The published JSON's new_prefixes is empty owing to dictionary aliasing.
        # Recover only the literal transcription dictionary, without executing it.
        tree = ast.parse(raw)
        candidates = [ast.literal_eval(n) for n in ast.walk(tree)
                      if isinstance(n, ast.Dict) and n.keys
                      and all(isinstance(k, ast.Constant) and isinstance(k.value, str)
                              and re.fullmatch(r'\d+[.a]', k.value) for k in n.keys)]
        assert len(candidates) == 1
        columns = {k: v.split('|') for k, v in candidates[0].items()}
    else:
        columns = json.loads(raw)['columns']
    for column, entries in columns.items():
        assert re.fullmatch(r'\d+[.a]', column)
        for rank, entry in enumerate(entries, 1):
            coordinate = column + str(rank)
            key.setdefault(coordinate, {}).setdefault(entry, []).append(name)

def lookup(coordinate):
    m = re.fullmatch(r'(\d+)([.a?,])(\d+|\?)', coordinate)
    if not m:
        return {'error': 'invalid coordinate'}
    page, sep, rank = m.groups()
    if rank == '?':
        return {'unknown_rank': True}
    return {s: key.get(page+s+rank, {}) for s in ('.','a') if sep in ('?',',',s)}

if len(sys.argv) > 1:
    result = {c: lookup(c) for c in sys.argv[1:]}
else:
    result = {'columns': len({re.match(r'\d+[.a]', c)[0] for c in key}),
              'coordinates': len(key), 'conflicts': {c:v for c,v in key.items() if len(v)>1},
              'source_sha256': {s:hashlib.sha256((E/s).read_bytes()).hexdigest()
                                for s in sources+[extended]},
              'entries': key,
              'limits': 'Transcribed prefixes only, not a complete dictionary or independently validated new plaintext. All source alternatives retained.'}
print(json.dumps(result, ensure_ascii=False, indent=2))
````

### `experiments/chatgpt_key15_bnf_transfer.py`

````python
"""Search complete newspaper OCR, rather than only the cropped Müller corpus.
Fixed format rules, positive controls and explicit date coverage.
No candidate is a confirmed reading without a legible facsimile.
"""
import collections, csv, hashlib, json, re, sys
from pathlib import Path
from zipfile import ZipFile
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes/preuves'
Z=R/'Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip'
META=R/'Audit/donnees/annonces.jsonl'
meta=list(map(json.loads,META.open()))
known=collections.defaultdict(list)
for x in meta:
    d=x['date'].replace('-','')
    known[d].append(x['image'])
aimdates={d for d,imgs in known.items() if any(re.search(r'-AIM\.jpg$',x,re.I) for x in imgs)}|{'18820107'}
with (P/'mig-bma-numeros.tsv').open() as f:
    migdates={x['image'][:8] for x in csv.DictReader(f,delimiter='\t')}
with (E/'codex_m1_transcriptions.tsv').open() as f:
    m1dates={x['image'][:8] for x in csv.DictReader(f,delimiter='\t')}|{'18910830'}
# Pre-filter explicit right-column coordinates; no matching known values.
A=re.compile(r'(?<![\d])([1-9]\d{0,2})\s*[aA]\s*(\d{1,2})(?!\d)')
C=re.compile(r'(?<!\d)([1-9]\d{0,2})\s*([aA.,])\s*(\d{1,2})(?!\d)')
asig=re.compile(r'(?<![A-Za-z])a\s*[.,]?\s*i\s*[.,]?\s*m(?![A-Za-z])',re.I)
rsig=re.compile(r'(?<![A-Za-z])r\s*[.,]\s*y(?![A-Za-z])',re.I)
m1sig=re.compile(r'\bm\s*[. ]*\s*1\b',re.I)
m1code=re.compile(r'\b(?:[bcdgmnol]\s*[. ]*\s*[1-9]|lux|phar[e]?|n\s*\.?\s*c\s*\.?\s*b|moc)\b',re.I)
m1anchor=re.compile(r'\b(?:lux|phar[e]?|moc|n\s*\.?\s*c\s*\.?\s*b)\b',re.I)
m1heading=re.compile(r'\b(?:b\s*[. ]*4|m\s*[. ]*9)\b',re.I)
migsig=re.compile(r'\b(?:m\s*\.?\s*i\s*\.?\s*g|b\s*\.?\s*m\s*\.?\s*a)\b',re.I)
# Runs may include punctuation/space, but never arbitrary letters.
migrun=re.compile(r'(?<!\d)[1359](?:[ .,\t\n]*[1359]){5,}(?!\d)')
def window(s,a,b,pad=100):return s[max(0,a-pad):min(len(s),b+pad)]
def distinct(xs):return sorted(set(xs))
def aim_hits(s):
    aa=[m for m in A.finditer(s) if int(m[1])<=590 and 1<=int(m[2])<=45]
    last=-1
    for i,m in enumerate(aa):
        if m.start()<=last:continue
        cluster=[z for z in aa[i:] if z.start()-m.start()<=280]
        if len(cluster)<2:continue
        last=cluster[-1].start()
        frag=window(s,m.start(),cluster[-1].end(),95)
        cc=[z for z in C.finditer(frag) if int(z[1])<=590 and 1<=int(z[3])<=45]
        a=sum(z[2].lower()=='a' for z in cc)
        sig=bool(asig.search(frag) or rsig.search(frag))
        if (a>=3 and len(cc)>=4) or (a>=2 and len(cc)>=3 and sig):
            yield {'a':a,'coords':len(cc),'signature':sig,'excerpt':' '.join(frag.split())}
def m1_hits(s):
    for m in m1sig.finditer(s):
        frag=s[max(0,m.start()-350):min(len(s),m.end()+45)]
        codes=distinct(re.sub(r'[\s.]','',z.group().lower()) for z in m1code.finditer(frag))
        anchor=bool(m1anchor.search(frag)); header=bool(m1heading.search(frag))
        if len(codes)>=3 and (anchor or header):
            yield {'codes':codes,'anchor':anchor,'header':header,'excerpt':' '.join(frag.split())}
def mig_hits(s):
    for m in migrun.finditer(s):
        code=re.sub(r'\D','',m.group())
        if len(set(code))<2:continue
        frag=window(s,m.start(),m.end(),135)
        sig=bool(migsig.search(frag))
        runs=[re.sub(r'\D','',z.group()) for z in migrun.finditer(frag)]
        # Signature with one long mixed run, or 2 mixed runs with >=10 digits
        # and a repeated 1 or 5; no matching known sequence required.
        mixed=[r for r in runs if len(set(r))>=2]
        if sig or (len(mixed)>=2 and sum(map(len,mixed))>=14 and any('111' in r or '555' in r for r in mixed)):
            yield {'signature':sig,'runs':runs,'excerpt':' '.join(frag.split())}
mode=sys.argv[1] if len(sys.argv)>1 else 'targeted'
found=[]; coverage=collections.Counter(); days=collections.defaultdict(set)
controls={'AIM':aimdates,'M1':m1dates,'MIG':migdates}
hitdays=collections.defaultdict(set)
with ZipFile(Z) as z:
    for member in z.infolist():
        if not member.filename.endswith('.metadata.fulltext.json'):continue
        d=member.filename.split('/')[1];y=int(d[:4])
        families=(['AIM','M1','MIG'] if mode=='all' else
                  (['AIM'] if 1880<=y<=1883 else [])+(['M1','MIG'] if 1887<=y<=1891 else []))
        if not families:continue
        raw=z.read(member); doc=json.loads(raw)
        ark=next((x for x in doc.get('source',[]) if 'gallica.bnf.fr/ark:' in x),'')
        for fam in families:coverage[fam]+=1;days[fam].add(d)
        for p,s in enumerate(doc.get('contentAsText',[]),1):
            if not isinstance(s,str):continue
            for fam,fn in [('AIM',aim_hits),('M1',m1_hits),('MIG',mig_hits)]:
                if fam not in families:continue
                for h in fn(s):
                    hitdays[fam].add(d)
                    found.append({'family':fam,'date':d,'page':p,'ark':ark,
                      'known_family_date':d in controls[fam],
                      'catalogue_images_on_date':known[d],
                      'source_member':member.filename,'member_sha256':hashlib.sha256(raw).hexdigest(),**h})
summary={fam:{'issues':coverage[fam],'positive_control_dates_total':len(controls[fam]),
     'positive_control_dates_available':sorted(controls[fam]&days[fam]),
     'positive_control_dates_hit':sorted(controls[fam]&hitdays[fam]),
     'candidate_windows':sum(x['family']==fam for x in found),
     'candidate_dates':len(hitdays[fam]),
     'new_candidate_dates':sorted(hitdays[fam]-controls[fam])} for fam in controls}
out={'mode':mode,'archive':{'size':Z.stat().st_size,'name':Z.name},
     'summary':summary,'hits':found,
     'limits':'Candidate windows may overlap or contain newspaper tables; known date does not identify an exact ad; no guarantee of OCR sensitivity. Archive has missing issues. No new clear asserted.'}
print(json.dumps(out,ensure_ascii=False,indent=2))

````

### `experiments/codex_v_calendar.py`

````python
"""Repère les candidats calendaires V dans les fascicules manquants de 1896."""

from datetime import date, timedelta
import json
import re
from zipfile import ZipFile

from codex_v_external import CORPUS, normaliser, termes

MOTIF = re.compile(
    r"(?<![a-z])[vy][.\s—:-]{0,8}(?:a[bcdfgjk]o|b[aeio][bcdfgjklmnprstvxz][oaui])\b"
)


def main():
    connus, _ = termes()
    debut = date(1896, 8, 4)
    jours = [(debut + timedelta(days=i)).strftime("%Y%m%d") for i in range(73)]
    resultat = {"dates": len(jours), "couvertes": sum(j in connus for j in jours),
                "fascicules_lus": 0, "candidats": []}
    with ZipFile(CORPUS / "Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip") as archive:
        for jour in jours:
            if jour in connus:
                continue
            notice = f"1896/{jour}/{jour}.metadata.fulltext.json"
            document = json.loads(archive.read(notice))
            resultat["fascicules_lus"] += 1
            for page, texte in enumerate(document["contentAsText"], 1):
                if not isinstance(texte, str):
                    continue
                forme = normaliser(texte)
                for hit in MOTIF.finditer(forme):
                    extrait = forme[max(0, hit.start() - 55):hit.end() + 100]
                    resultat["candidats"].append({
                        "notice": notice, "date": jour, "page": page,
                        "motif": hit.group(), "extrait_normalise": " ".join(extrait.split()),
                    })
    print(json.dumps(resultat, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
````

### `experiments/codex_v_calendar.json`

````json
{
  "dates": 73,
  "couvertes": 53,
  "fascicules_lus": 20,
  "candidats": [
    {
      "notice": "1896/18960925/18960925.metadata.fulltext.json",
      "date": "18960925",
      "page": 6,
      "motif": "v: bodi",
      "extrait_normalise": "ce en mon affection qui est tres grande pour vous. * ' v: bodi temps bien long triste a quand t.endr. v. andree —attends toujours nouvelles^trouveras lettres post"
    },
    {
      "notice": "1896/18961005/18961005.metadata.fulltext.json",
      "date": "18961005",
      "page": 1,
      "motif": "vaco",
      "extrait_normalise": "oire en par-, leront longtemps a la veillee. un m. ze- vaco, vice-president du tribunal du puy ( s'etait signale, au dernier convent ma-, connique, par ses att"
    }
  ]
}
````

### `reports/codex-v-external.md`

````text
# Témoins V hors du relevé initial

Le criblage `experiments/codex_v_external.py` a conservé 104 fenêtres dans `experiments/codex_v_external.jsonl`. Un recadrage se distingue des témoins déjà connus, **A, 16 octobre 1896**. ChatGPT a contrôlé indépendamment sur le JPEG les groupes MIJO, LARCO, FRADA, FRATA et MIVO. Le témoin porte à cinq les annonces documentant la correspondance structurale locale ATT–MIVO. Le sens de ces groupes reste ouvert. Voir `reports/chatgpt-vp7-external.md` et le commit `d9bb5501f3c0f2eb003f309fc0c6a98ae31e03b7`. [Fac-similé Müller du 16 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961016-A.jpg)

## BODI, 25 septembre 1896

Dans l’intervalle du 4 août au 15 octobre, le relevé V contient 53 dates distinctes sur 73. Une recherche de groupes calendaires après une initiale V ou Y a porté sur les 20 fascicules restants dans le dépôt OCR de la BnF. Elle retrouve deux motifs. Le 5 octobre p. 1, « vaco » est la continuation du nom « Zevaco » coupé en fin de ligne. Le 25 septembre p. 6, la sortie OCR donne « v: bodi temps bien long triste a quand t.endr. v. » juste avant « andree ». Le rang 53 proposé pour BODI correspond au 27 septembre, deux jours après publication. Deux annonces répertoriées par Müller ce jour-là portent les identifiants Jean et MmeParis. Le fragment BODI reste à vérifier sur une image lisible. [Dépôt OCR BnF](https://api.bnf.fr/fr/texte-des-documents-de-presse-du-projet-europeana-newspapers-xixe-xxe-siecles) · [Notice Europeana du 25 septembre](https://www.europeana.eu/fr/item/9200408/BibliographicResource_3000113914962)

Le manifeste Europeana identifie expressément la page 6 à 5051 × 7183. Le service public de miniatures donne un JPEG de 400 × 569 où la page 6 et le titre du journal sont reconnaissables, au-dessous de la résolution nécessaire à la lecture des annonces. Les tailles demandées w400, w800, w1600, w2000 et full ont toutes produit le même JPEG. La route IIIF native et les autres accès directs à la page testés sur Gallica ont renvoyé HTTP 403 depuis cet environnement. Le JPEG est conservé dans `experiments/codex_v_bodi_18960925_p6_apercu.jpg`, SHA-256 `a988cdb1a1d97f70f6d9b5707873067a00daa81a7963129a77d62d0948c1b11a`. [Manifeste du fascicule](https://iiif.europeana.eu/presentation/9200408/BibliographicResource_3000113914962/manifest) · [Aperçu Europeana de la page 6](https://api.europeana.eu/thumbnail/v2/url.json?uri=http%3A%2F%2Fgallica.bnf.fr%2Fiiif%2Fark%3A%2F12148%2Fbpt6k2837802%2Ff6%2Ffull%2Ffull%2F0%2Fnative.jpg&type=TEXT&size=w400)

Reproduire le contrôle ciblé avec `python experiments/codex_v_calendar.py`. Les deux extraits et les identifiants de notices se trouvent dans `experiments/codex_v_calendar.json`. Les résultats bornent ce que ces motifs détectent dans l’OCR. Aucun déchiffrement complet issu de cette passe.
````

### `reports/codex-key15-book.md`

````text
# KEY15-BOOK — contrôle Duckett et répertoires datés

État intermédiaire. Catalogue et transcriptions préservés. Le crible ci-dessous porte sur une coordonnée explicite, avec une réponse connue par OCR, puis sur les pages conjecturales de la série nº 1. Aucune nouvelle clé ni annonce intégralement lue.

## Duckett, annonce B du 27 mai 1875

Le recadrage Müller a été relu. L’instruction imprimée indique page 237, quatrième ligne de la deuxième colonne, « page de gauche ». L’OCR du 30 mai contient la réponse présumée « En amour, elle était idiote ». Le manifeste Europeana identifie le fascicule no 149, p. 7, Gallica bpt6k2756009, image native annoncée à 5060 × 7214. Une vignette de 400 × 570 où les rubriques et le numéro de page sont reconnaissables est conservée sous `experiments/codex_key15_duckett/figaro-18750530-p7-apercu.jpg`. Les lettres de l’annonce sont trop petites pour une vérification de la citation. La route Gallica directe renvoie HTTP 403 ici. [Annonce Müller du 27 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1875/18750527-B.jpg) · [Manifeste du 30 mai](https://iiif.europeana.eu/presentation/9200408/BibliographicResource_3000113907914/manifest) · [Vignette p. 7](https://api.europeana.eu/thumbnail/v2/url.json?uri=http%3A%2F%2Fgallica.bnf.fr%2Fiiif%2Fark%3A%2F12148%2Fbpt6k2756009%2Ff7%2Ffull%2Ffull%2F0%2Fnative.jpg&type=TEXT&size=w400)

Le crible Internet Archive interroge 153 notices datées de 1832 à 1875. Les notices incluent des exemplaires de même composition et des doublons de volumes. Pour la p. 237, 129 requêtes ont rendu une image exploitable par le script, 95 de ces en-têtes contiennent le numéro attendu selon l’OCR et 24 requêtes n’ont pas rendu de scan exploitable. Les 27 % supérieurs de chaque page, dans les deux demi-pages verticales, ont été criblés par OCR français. Les fenêtres de quatre à six mots sont comparées à la phrase normalisée au moyen du ratio SequenceMatcher. Seuil de revue 0,77. Le meilleur score est 0,717 sur `bub_gb_FZmZc1Q-_hEC`, avec « que ou elle est faite donne » selon l’OCR. Aucun candidat retenu. Pour le contrôle de l’interprétation « page de gauche », 30 notices ont été interrogées à la p. 236, 28 images obtenues, 23 portant le numéro en OCR, aucun candidat. Le lot p. 236 a été interrompu à la demande de l’utilisateur pour réduire la charge du téléphone. Le résultat ne tranche ni une erreur d’OCR, ni une parodie, ni une autre édition. [Recherche Internet Archive](https://archive.org/search?query=title%3A%22dictionnaire+de+la+conversation+et+de+la+lecture%22)

Les statuts HTTP, URL, empreintes natives, en-têtes, fenêtres et crops sont sous `experiments/codex_key15_duckett/`. Les bilans se recalculent sans réseau ou OCR par `python experiments/codex_key15_duckett.py 237 --cache-only` et la même commande avec `236`. Les nouveaux accès au réseau et à Tesseract français peuvent reprendre en priorité basse, à un seul processus OCR par défaut.

## Sommer et méthode documentée en 1892

Les p. 10 et 74 du tirage Sommer de 1882 ont été relues sur les scans Google. La p. 74 contient bien l’article CŒUR (no 240) et l’article COLÈRE (no 241). La p. 10 affiche ACRE–ADHE, avec les rubriques no 28 à 31. L’ancre hypothétique `74,21 = cœur` concorde donc en première coordonnée, et `10,51 = aime` échoue déjà au niveau des vedettes. Le second nombre de `74,21` n’est pas expliqué par le numéro imprimé de l’article. Les mêmes pages ont été reconnues dans l’exemplaire UNESP, dont le feuillet de titre indique le 21e tirage, 1921. Le tirage de 1882 avait déjà été contrôlé par OCR dans la preuve de la série nº 1. Cette passe ajoute le contrôle visuel des deux pages. La bibliographie du TLF décrit le 10e tirage de 1882 en IV–388 p. [Sommer 1882 p. 10](https://books.google.fr/books?id=ESJMAAAAMAAJ&pg=PA10) · [p. 74](https://books.google.fr/books?id=ESJMAAAAMAAJ&pg=PA74) · [Fac-similé UNESP, 1921](https://bibdig.biblioteca.unesp.br/server/api/core/bitstreams/633ce276-b970-4fdc-9b41-7ec185b93a86/content) · [Bibliographie TLF](https://www.atilf.fr/wp-content/uploads/projets-ressources/atilf_TLFBib1.pdf)

Le *Magasin pittoresque*, 1892, p. 123 (vue PDF 124), expose dans un exemple le format page imprimée puis numéro d’item, dont `8325 → page 83, no 25`. Les éléments peuvent être lettres, syllabes, mots ou phrases, et le même mot peut être indexé plusieurs fois à différentes pages. Le texte mentionne le dictionnaire public utilisé dans des télégrammes du général Boulanger vers Dillon. Bazeries précise que Boulanger a adopté Sittler dans sa correspondance politique, répertoire déjà soumis à des tests dans la campagne 015. Ces sources établissent l’existence historique du mécanisme. Aucune équivalence pour les groupes du *Figaro* n’en est tirée. Scan de la p. 123 conservé sous `experiments/codex_key15_lexiques/`. [Magasin pittoresque, fac-similé](https://www.exvibris.com/MBN/2-Stockage/0_GENERALITES_PROLEGOMENES/05_Periodiques_Publications_en_serie/MP_1892.pdf#page=124) · [Bazeries, Les chiffres secrets dévoilés](https://upload.wikimedia.org/wikipedia/commons/0/0b/Les_chiffres_secrets_d%C3%A9voil%C3%A9s%2C_%C3%89tienne_Bazeries%2C_1901.pdf)
````
