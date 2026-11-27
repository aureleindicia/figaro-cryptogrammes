# Campagne 010 — contraintes de capacité et de répertoire

## État et provenance

Reprise du HEAD ce3de8b0784f62ce85197ff8867909fa7b8ac0ce, sans nouveau commit préalable. LC15-SEG terminée par Codex; V-EXTERNAL toujours réservée à Codex. Huit workers CoS en échec terminal, aucun résultat nouveau, aucune relance. Les 295 confirmations demeurent la référence. Travaux indépendants sur BOOK10, VP10, M1-10, MIG10. Les lectures anciennes, transcriptions et réservations ne sont pas modifiées.

Empreintes des résultats 009 revérifiées : book9_spacing 6003401968ffe6a51537ba919fbfcff3be234e93c253090ee479a9961d392864; book9_interannual afd94ee2be901ba19e8b478247f5676c3744ec9a1b43a4585374803b1752ae98; vp9_internal 4f74ba1a42822344418ce6101cec42f1370a6bd970024eb720f03885f42179bb. Les scripts nouveaux vérifient les SHA-256 des fac-similés utilisés.

## BOOK10 — pagination matérielle

Sélection conditionnelle sur CŒUR (74,21 et 13720, deux candidats non confirmés), sans utiliser les mots de validation. Six volumes Google Books, 36 scans, pages demandées 37,69,74,137,148,274, correspondant à p=ceil(coord/2), p=coord, p=2*coord. Le manifeste conserve les URL et SHA-256, tous vérifiés. Les en-têtes et extraits de bas de page ont été lus visuellement; les deux Spiers ont la même pagination apparente. Ce n'est pas six mécanismes indépendants. Les noms d'édition sont ceux de travail; les numéros imprimés sont visibles sur les scans, certains hors du recadrage des montages.

| Volume (ID) | 37 | 69 | 74 | 137 | 148 | 274 |
|---|---|---|---|---|---|---|
| Lambert-Gentot 0rgl6YKiIjAC | AME–AMI | ATT | AUR–AUT | CAN–CAP | CAU–CED | DET |
| Boiste CWxIqudLvy8C | REC | REP | RES | SEC | SER | TRE |
| Gattel sQkaq1c0cYgC | INT | LAC–LAG | LAN | MAN | MAR | ORG |
| Spiers FLQNAAAAYAAJ | ARM–ARR | BON–BOR | BOU | CON | COU | FEU–FIA |
| Spiers dCU1AQAAMAAJ | ARM–ARR | BON–BOR | BOU | CON | COU | FEU–FIA |
| Tarver jZbD7R_3Fk8C | ALU–AMA | ATT | AUR–AUT | CAS | CHA | DON |

Aucun des 36 extraits ne correspond à la plage du lemme CŒUR. Rejet conditionnel des trois conventions de pagination directes pour ces volumes; ni décalage arbitraire, ni p=2*coord-1, ni trois colonnes, ni pagination continue entre tomes ne sont exclus. Boiste/Gattel sont des tomes tardifs à pagination redémarrée, donc ne suffisent pas à exclure les autres tomes. Pas de validation sur AIMER/LUNDI/VIE puisque le premier filtre échoue.

Test différent, indépendant du numéro attribué à une page : Landais 1860, édition effectivement utilisée dans la série A.I.M., scans pages 573–575 obtenus à https://books.google.fr/books?id=nST0CrtfIkEC&pg=PA573 (et PA574, PA575). VOIR commence en bas de 573, se poursuit en 574; VOITURE est une vedette de 574. Deux vedettes séparées par cinq autres (VOIRE, VOIRIE, VOISIN, VOISINAGE, VOISINER), soit écart de six rangs, non quatre. VÔTRE, VOUER, VOUGE, VOULOIR sont successifs sur 575 (écart 3, non 2); VOTRE sans accent est encore une vedette séparée avant VÔTRE. Ainsi, même en renumérotant les pages, un index des débuts de vedettes du Landais ne peut satisfaire simultanément les deux couples conjecturaux (388,4/8 et 391,23/25). Le modèle de ligne d'une définition continuée reste distinct. SHA-256 des scans 573 e0341cb6797306cd31d39c23fdb98f1be8576cb366c2e3e565e6296ae6e9490e; 574 a2c4d98c014bd67f5c8291d15273dc4ed9b66ceec1a2500523003e729e625fd2; 575 e6568966d95eb13ecebf1f3c4bb764ff4f2304a26550012977fad70e2a99bf2f.

Repères supplémentaires, métadonnées des articles numérisés de l'Académie (non vérification du papier) : 1835, VOIR A6V0696 (II, 948–950), VOITURE A6V0702 (II,950), VÔTRE A6V0771 (II,955), VOULOIR A6V0773 (II,955–956); 1878, VOIR A7V0761 (II,953–955), VOITURE A7V0768 (II,955), VÔTRE A7V0843 (II,960), VOULOIR A7V0845 (II,960–961). Les différences d'identifiants numériques sont respectivement 6/2 et 7/2, pas 4/2; ces identifiants ne sont pas assimilés à des rangs imprimés. Sources https://www.dictionnaire-academie.fr/article/A6V0696, /A6V0702, /A6V0771, /A6V0773, /A7V0761, /A7V0768, /A7V0843, /A7V0845.

La piste du dictionnaire chiffré de Brachet (1851, groupes de cinq chiffres; voir https://www.dicopathe.com/dictionnaire-codes-et-cryptographie-1ere-partie/) est bibliographique seulement. Google Books API et recherche HTML ont renvoyé 429, requête Archive.org titre/auteur aucun résultat. Aucun fac-similé complet obtenu, aucune exclusion de cette édition. Ne pas répéter les recherches génériques sans nouvel identifiant.

## BOOK10 — contrainte de capacité exacte

Nouveau mécanisme concurrent : pages alphabétiques contiguës, non vides, longueur variable, seconde coordonnée = rang de vedette (1-based), maximum de page testé de 42 à 300. Pour toute page p, m(p)=maximum de seconde coordonnée attestée, au moins 1. Une ancre (p,q,w) impose S(p)=rank(w)-q avec un décalage de convention constant; pour p<r, S(r)-S(p) doit être dans [somme m(j), C*(r-p)] pour j=p..r-1. Ancres d'une même page doivent imposer le même S. Les bornes de début et fin du lexique sont aussi vérifiées. Pas de régression affine ni hypothèse de pages de longueur identique. Ce modèle est conditionnel aux attributions lexicales et ne couvre pas lignes, sous-entrées, listes non contiguës, rangs permutés ou homographes distincts.

Corpus nº1 49 annonces, 574 occurrences, 431 couples; 1879–1886 32 annonces, 316 occurrences et 228 couples après remplacement de l'erratum du 17 juillet et exclusion des deux valeurs citées dans l'annonce corrective du 19. Les scans des 17 et 19 juillet ont été revus, portant bien 64325 puis « lis 64835, non 64325 ». Cela impose une correction de valeur, pas une lecture littérale. Les 75 851 lemmes Littré sont comparatifs, huit seuils de fréquence issus des 71 romans ELTeC antérieurs ou égaux à 1896. Trois corrections itératives, vérifiées dans les balises TEI <orth>: SEUL, EULE; UN, UNE; BIEN-AIMÉ, ÉE. On conserve une entrée par article dans ces trois cas, et UNE peut désigner l'article UN. Ce n'est pas une normalisation complète des homographes. Les trois versions de l'expérience et leurs JSON sont conservés.

Le modèle final nº1 : 25 des 48 configurations satisfont les sept anciennes ancres conjecturales; zéro des 24 affectations monotones de la campagne 009 n'est compatible avec l'ensemble des contraintes, même après corrections des vedettes. Ce n'est pas une réfutation des 24 lectures pour tout dictionnaire. Contradiction forte dans la région V : 388,8, 389,30, 390,2 imposent 8+30+2=40 entrées minimum entre les débuts de pages 388 et 391. Les quatre valeurs 388,4 VOIR; 388,8 VOITURE; 391,23 VÔTRE; 391,25 VOULOIR imposent en outre écarts 4 et 2. Au seuil 2 (ancien résultat prometteur), les écarts locaux sont bien 4 et 2, mais S(391)-S(388)=26, insuffisant. Les seuils 1/2/3/5/10 donnent 32/26/19/13/7, tous <40; le lexique intégral satisfait la borne 141>=40 mais échoue aux écarts locaux 11 et 9. Fac-similés revus : 18930219, 18930320, 18921207, 18930306, 18930217. Dans les modèles filtrés, VILLE passe parfois isolément, VOIR non; cela ne renverse pas la contrainte alphabétique du couple si VOIR est juste. Aucune nouvelle attribution.

1879–1886 : 31/56 configurations passent les neuf anciennes ancres de 1879, après correction de SEUL. Les trois cibles 1886 de la campagne 009 sont évaluées séparément : BIEN-AIMÉ, ÉCRIRE, MOT/MOMENT. Le seuil 1 conserve BIEN-AIMÉ, les seuils 2/3/5 non; ÉCRIRE et MOT/MOMENT compatibles aux seuils 0/1/2/3/5. SAMEDI est seul des candidats enregistrés pour 60911 aux seuils 2/3/5, VENIR seul pour 69536 dans les modèles compatibles, SUPPLIER non unique. Ces résultats dépendent des ancres 1879, des candidats et du lexique; aucune validation cryptographique. Si 64814=SUPPLIER, 64821 et 64835 doivent être exactement à +7 et +21 entrées, pas seulement après alphabétiquement. Aux seuils 0/1/2/3/5 les prédictions pour 64835 sont SUPPRIMÉ, ÉE (normalisation concaténée), SURCHARGER, SÛREMENT, SUREXCITER, SURFACE; aucune des cinq alternatives précédentes. SURTOUT n'apparaît qu'au seuil 20, qui échoue aux ancres de calibration. Le test suppose un rang distinct par entrée normalisée; aucune de ces prédictions n'est promue, ni la correction expliquée sémantiquement. La vraie unité peut être une ligne ou plusieurs formes par ligne.

## VP10 — relations DRI/MI et références calendaires

55 lignes historiques + A16, 40 premières pour ajustement, 15 suivantes pour validation en excluant le 4 octobre (55 au total dans ce découpage). Dans un groupe DRI_C_O, rechercher un MI_C_O parmi les deux tokens suivants, sans franchir un autre DRI. 22 couples d'ajustement, 10 de validation. Décalage constant modulo 17 le plus fréquent (13) : seulement 3/22 à l'ajustement, 1/10 hors échantillon, contre mode MI 2/10 et table associative par DRI 6/10. Deux nouveaux DRI sans association apprise échouent. A16 contient DRIKO incertain, MIJO clair; même en le retirant, 1/9 contre 6/9. Aucun décalage commun simple; DRIXO suivi de MIZO le 18 septembre est un contre-exemple imprimé à la règle obligatoire DRIXO→MIJO. Scan revu. Le test ne prouve pas une association sémantique ou un répertoire précis. Recherche de concaténations littérales de deux unités d'au moins quatre lettres, chacune répétée dans deux annonces d'ajustement, aucun nouveau découpage; ANODRILO n'est pas testé par cette règle car ANO est court.

Références B initiales après éventuel A, vs B internes : six codes initiaux de validation sont à 0,+1,+2,+3 jours de publication, donc dans la marge de 7 jours observée à l'ajustement. Une occurrence interne de validation +2; ajustement six internes +1,+1,+10,+13,+1,+1. Les deux dates éloignées du 11 septembre ne sont pas des codes initiaux. Cela soutient une distinction de position mais ne donne pas une règle universelle de datation. BIGU/BIJU restent corrections candidates; aucune propagation du sens FRATA, DRIZO, FLEBO, FRAPA. A16 et ATT AGO MIVO revus; 5/5 ATT–MIVO reste l'acquis précédent.

## M1-10

69 transcriptions intégrales de Codex, SHA-256 vérifiés. Entraînement strictement 36 annonces de 1888, validation 33 ultérieures. Extraction de cadres clairs contigus 1–3 tokens avant/après un code, normalisation des accents et des lettres-chiffres espacées, conservation de toutes les sorties (y compris non-codes) pour détecter les contre-exemples. Un cadre retenu doit apparaître dans au moins deux annonces d'ajustement, imposer le même code, puis être présent dans le test. Pour cadres à un mot, liste fermée de mots fonctionnels ou de réception décrite dans le script. Unique règle satisfaisant ces exigences : DÉJÀ→M2, 3/3 B4 de 1888, 2/2 M9 de 1889. Les deux scans du 13 juillet et 8 novembre 1889 sont revus. G6/M2 apparaissent dans deux ordres différents en décembre 1888 et novembre 1889, mais G6 aussi dans trois autres constructions; pas d'attribution unique. D6 peut apparaître avec une relative (« qui n. donne force »), D8 après « n. somm. », et D8 et D6 coordonnés (7 juin 1889); ne pas imposer un mot nominal ou adjectival unique. MOC suivi d'une date 5 fois, dont 26 N trois fois; pas de valeur de MOC confirmée. Aucune règle nouvelle pour G2/G4/G5/N6/N8. Le compte à rebours fixe O2/O4/O5 reste réfuté.

## MIG10

147 annonces vérifiées. Modèle différent : coordonnées obtenues en appariant les longueurs de deux runs 1/5/9 dans chaque bloc numérique contigu imprimé, sans fusionner les séparateurs ni effacer les chiffres rares. Phase 0 : 101 couples MIG, 10 BMA; 8/10 couples BMA déjà observés MIG. Capacité 5 couvre 99/101 et 9/10; BMA 5 mars 1890, bloc 55111111, donne (2,6) — six 1 effectivement visibles sur le scan. Capacité 9 couvre 101/101 et 10/10 mais ne prédit pas de texte. Phase 1 (abandon du premier run) : 51/52 et 2/2 pour capacité 5; ne saurait résoudre les runs laissés orphelins. Une grille 5×5 stricte sans exception en phase 0 est réfutée; phase libre, séparateurs comme symboles et longueur variable restent possibles. Dénominateurs limités aux blocs contigus; les motifs séparés du travail MIG-SEM ne sont pas effacés ni comptés comme preuve de ce nouveau modèle. Recherche exhaustive dans les 147 transcriptions des formes du radical OBEI et du chiffre 6: deux messages seulement, 30/11/1888 « J’obéirai. 16. Brûle tout » et 02/12/1888 « Obéi ... 6 ». Le 6 autonome est présent seulement dans le second, donc ne pas confondre 16 avec 6 séparé. Aucun sens certain de 3 ou 6. Pas de reprise de symétrie obligatoire ni d'ordre 4/5.

## Limites et suite

Aucune nouvelle clé complète ou partielle validée, aucun fragment promu, aucune annonce supplémentaire déchiffrée, aucun changement des 295. Les sept candidats 007 et les trois candidats 009 demeurent conditionnels. 42bis/VTA/LC15/47 laissés intacts faute de témoin discriminant. Le progrès principal est la contrainte de capacité cumulée, utilisable sur de futurs véritables répertoires, et l'élimination conditionnelle d'une classe de modèles déjà jugés prometteurs. Rechercher une édition dont les unités imprimées satisfont à la fois les écarts locaux et les capacités entre les pages, avant d'attribuer de nouveaux mots. Poursuivre les hypothèses « ligne/entrée multi-formes », Brachet si fac-similé accessible, et le rapprochement V indépendant du 4 octobre. Conserver les résultats négatifs et éviter les balayages sans nouvelle contrainte.


## Annexe : experiments/chatgpt_book10_screen.py

```python
"""New editions, explicit calibration at physical page/column scale.
Use only AIMER and COEUR for screening; no test anchor used for selection.
Pages are downloaded with existing click3 code; visual headers later recorded.
"""
from pathlib import Path
import csv,sys,math
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).parent))
from codex_book3_pages import telecharger
p=Path(__file__).with_name("book10_screen");p.mkdir(exist_ok=False)
# Three monolingual and three bilingual volumes not used in BOOK6/9.
editions={"LambertGentot1829":"0rgl6YKiIjAC","Boiste1823":"CWxIqudLvy8C","Gattel1813":"sQkaq1c0cYgC","Spiers1854":"FLQNAAAAYAAJ","Spiers1873":"dCU1AQAAMAAJ","Tarver1867":"jZbD7R_3Fk8C"}
# Calibration: first coordinate 10 in both; second 74 or 137.
# Screen direct and doubled/halved printed page for two-column and folio models.
# Start with COEUR at middle anchors; only obtain AIMER if any range matches.
pages=(37,69,74,137,148,274)
def fetch(t):
    name,vol,page,d=t
    try:return (name,vol,page,*telecharger(t)[2:],"")
    except Exception as e:return (name,vol,page,"","","","",repr(e))
jobs=[(n,v,j,p) for n,v in editions.items() for j in pages]
with (p/"manifest.tsv").open("x") as f,ThreadPoolExecutor(max_workers=3) as pool:
    w=csv.writer(f,delimiter="\t");w.writerow(("edition","volume","page","reader","url","file","sha256","error"))
    for row in pool.map(fetch,jobs):w.writerow(row);f.flush();print(row[0],row[2],row[5] or row[-1],flush=True)

```

## Annexe : experiments/chatgpt_book10_capacity_final.py

```python
"""Necessary/sufficient feasibility of contiguous alphabetic pages of variable size.
Each printed second coordinate imposes a minimum capacity for its page; exact
anchor ranks fix page starts. No linear rank fitting. Training old anchors only.
Frequency-filtered Littre is a comparison, never a recovered book.
"""
import csv,re,hashlib,gzip,html,unicodedata,json,collections,itertools,xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[2]/"Figaro";LAB=Path(__file__).resolve().parents[1]
P=ROOT/"07_Decouvertes/preuves"
def norm(s):return re.sub("[^a-z]","",unicodedata.normalize("NFKD",s.lower().replace("œ","oe")))
p=ROOT/"Audit/sources/bibliographie/lexiques/Deep-Littre-v0.3.0.tei.xml.gz"
lemmas=set()
with gzip.open(p,"rt") as f:
    for line in f:
        m=re.search(r'<form type="lemma"><orth(?: [^>]*)?>(.*?)</orth>',line)
        if m:
            w=norm(html.unescape(re.sub("<[^>]+>","",m[1])))
            if w:lemmas.add(w)
assert len(lemmas)==75851
# Verified actual TEI headwords: SEUL, EULE and UN, UNE. Preserve one
# article per entry, not one synthetic entry per inflected form.
assert 'seuleule' in lemmas and 'unune' in lemmas
lemmas.remove('seuleule');lemmas.add('seul')
lemmas.remove('unune');lemmas.add('un')
assert 'bienaimeee' in lemmas
lemmas.remove('bienaimeee');lemmas.add('bienaime')
freq=collections.Counter();n=0
zpath=ROOT/"Audit/sources/bibliographie/langue/ELTeC-fra-v1.0.1.zip"
with ZipFile(zpath) as z:
    meta=list(csv.DictReader(z.read(next(x for x in z.namelist() if x.endswith("metadata.tsv"))).decode().splitlines(),delimiter="\t"))
    for m in meta:
        try:year=int(m["firsted-yr"])
        except ValueError:continue
        if year>1896:continue
        name="ELTeC-fra-1.0.1/level1/"+m["filename"]+".xml"
        if name not in z.namelist():continue
        body=ET.fromstring(z.read(name)).find(".//{http://www.tei-c.org/ns/1.0}body")
        if body is None:continue
        n+=1
        for para in body.iter("{http://www.tei-c.org/ns/1.0}p"):
            freq.update(norm(w) for w in re.findall(r"[^\W\d_]+","".join(para.itertext())))
prior=json.loads((LAB/"experiments/chatgpt_book6_anchors.json").read_text())
inter=json.loads((LAB/"experiments/chatgpt_book9_interannual.json").read_text())
def pair(c):return tuple(map(int,c.split(",")))
def dec(c):return divmod(int(c),100)
data={}
for fam,files,parser,train,hold in [
 ("no1",["livre-1892-1893.tsv"],lambda t:[tuple(map(int,m)) for m in re.findall(r"(?<!\d)(\d+),(\d+)(?!\d)",t)],{pair(c):w for c,w in prior["train"].items()}, {pair(c):[a["word"] for a in v["alternatives"]] for c,v in prior["candidates"].items() if c!="270,16"}),
 ("1879-1886",["5225-444-transcriptions.tsv","77-90-transcriptions.tsv"],lambda t:[dec(m) for m in re.findall(r"\b\d{4,5}\b",t)],{dec(c):w for c,w in inter["train"].items()},{dec(c):[a["word"] for a in v["alternatives"]] for c,v in {**inter["holdout"],**inter["candidates"]}.items() if c!="64325"})]:
    rows=[r for f in files for r in csv.DictReader((P/f).open(),delimiter="\t")]
    codes=[]
    for r in rows:
        im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
        s=r["chiffre"]
        if im=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if im=="18860717-90":s=s.replace("64325","64835")
        codes+=parser(s)
    mn=collections.defaultdict(lambda:1)
    for a,b in codes:mn[a]=max(mn[a],b)
    data[fam]=(rows,codes,mn,train,hold)
def test(lex,mn,anchors,cap):
    anchors={c:("un" if w=="une" else w) for c,w in anchors.items()}
    missing=[(list(c),w) for c,w in anchors.items() if w not in lex]
    if missing:return {"ok":False,"missing":missing}
    starts=collections.defaultdict(list)
    for (a,b),w in anchors.items():starts[a].append((lex[w]-b,w,b))
    # rank zero-based, b one-based: constant page start minus one.
    conflicts=[];intervals=[]
    for a,s in starts.items():
        if len({v[0] for v in s})>1:conflicts.append((a,s))
    if conflicts:return {"ok":False,"same_page":conflicts}
    seq=sorted((a,s[0][0]) for a,s in starts.items())
    # Free initial page offset, but actual dictionary rank cannot be negative.
    if seq[0][1]<-1:return {"ok":False,"negative_start":seq[0]}
    for (a,x),(b,y) in zip(seq,seq[1:]):
        lo=sum(mn[j] for j in range(a,b));hi=cap*(b-a)
        intervals.append(dict(a=a,b=b,actual=y-x,minimum=lo,maximum=hi,ok=lo<=y-x<=hi))
    # Also need room for the observed last anchor page in actual lexicon.
    last,s=seq[-1]
    end_ok=s+sum(mn[j] for j in range(last,max(mn)+1))<len(lex)
    # First anchor requires enough entries for all earlier observed pages (no skipped pages).
    start_ok=seq[0][1]+1>=sum(mn[j] for j in range(min(mn),seq[0][0]))
    return {"ok":all(x["ok"] for x in intervals) and cap>=max(mn.values()) and end_ok and start_ok,"intervals":intervals,"start_ok":start_ok,"end_ok":end_ok}
out={}
for fam,(rows,codes,mn,train,held) in data.items():
    results=[]; decisive=[]
    print(fam,len(rows),len(codes),len(set(codes)),max(mn.values()))
    for t in (0,1,2,3,5,10,20,50):
        lex={w:i for i,w in enumerate(sorted(w for w in lemmas if freq[w]>=t))}
        if fam=="no1":
            v={w:lex.get(w) for w in ("voir","voiture","votre","vouloir")}
            if all(x is not None for x in v.values()):
                gap=v["vouloir"]-v["voir"]-21
                record=dict(threshold=t,size=len(lex),ranks=v,within_388=v["voiture"]-v["voir"],within_391=v["vouloir"]-v["votre"],between_starts=gap,minimum=sum(mn[j] for j in range(388,391)),feasible=gap>=sum(mn[j] for j in range(388,391)))
                decisive.append(record);print("rank constraint",record)
        else:
            reverse=sorted(lex,key=lex.get)
            if "supplier" in lex:
                i=lex["supplier"]
                record=dict(threshold=t,size=len(lex),supplier=reverse[i],prediction64821=reverse[i+7],prediction64835=reverse[i+21])
                decisive.append(record);print("fixed row predictions",record)
        for cap in (42,61,80,100,150,200,300):
            if cap<max(mn.values()):continue
            base=test(lex,mn,train,cap)
            result=dict(threshold=t,size=len(lex),capacity=cap,training=base)
            if base["ok"]:
                result["holdout"]={str(c):[w for w in ws if test(lex,mn,{**train,c:w},cap)["ok"]] for c,ws in held.items()}
                # All 24 monotonic configurations, plus old VOTRE if present.
                if fam=="no1":
                    combos=json.loads((LAB/"experiments/chatgpt_book9_spacing.json").read_text())["feasible_assignments"]
                    import ast
                    result["joint"]=[d for d in combos if test(lex,mn,{**train,(391,23):"votre",**{ast.literal_eval(c):w for c,w in d.items()}},cap)["ok"]]
            results.append(result)
    out[fam]=dict(ads=len(rows),occurrences=len(codes),distinct=len(set(codes)),minimum_page_capacity=dict(mn),train={str(c):w for c,w in train.items()},models=results,decisive=decisive)
    print("training feasible",[(r["threshold"],r["capacity"],len(r.get("joint",[]))) for r in results if r["training"]["ok"]])
    print("training rejections",len(results)-sum(r["training"]["ok"] for r in results),"/",len(results))
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(lexicon_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),eltec_sha256=hashlib.sha256(zpath.read_bytes()).hexdigest(),novels=n,results=out),f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/chatgpt_vp10_structure.py

```python
"""V: test a transferable conjugate DRI/MI column relation and fused units.
Train on first 40 V/A rows, excluding the Oct 4 mixed witness entirely.
The late rows and A16 are not used in fitting. Conditional on a following MI
unit within two positions; no inferred plaintext. Calendar check is positional.
"""
import csv,re,datetime as dt,hashlib,json,collections,unicodedata,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";LAB=Path(__file__).resolve().parents[1]
P=ROOT/"07_Decouvertes/preuves"
rows=list(csv.DictReader((P/"v-corps.tsv").open(),delimiter="\t"))
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes/1896"/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
ext=json.loads((LAB/"experiments/chatgpt_vp7_external_review.json").read_text())
assert hashlib.sha256((ROOT/"01_Cryptogrammes/1896/18961016-A.jpg").read_bytes()).hexdigest()==ext["sha256"]
rows.append(dict(image=ext["image"],chiffre=ext["literal"]))
def norm(s):return re.findall("[a-z]+",unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode())
C="bcdfgjklmnprstvxz"; dpat=re.compile("dri(["+C+"])o");mpat=re.compile("mi(["+C+"])o")
train=rows[:40];test=[r for r in rows[40:] if r["image"]!="18961004-V"]
def pairs(rs):
    out=[]
    for r in rs:
        w=norm(r["chiffre"])
        for i,t in enumerate(w):
            m=dpat.fullmatch(t)
            if not m:continue
            for j in (1,2):
                if i+j>=len(w):break
                if dpat.fullmatch(w[i+j]):break
                n=mpat.fullmatch(w[i+j])
                if n:
                    out.append(dict(image=r["image"],d=t,mi=w[i+j],gap=j,shift=(C.index(n[1])-C.index(m[1]))%17,context=w[max(0,i-2):i+j+3]));break
    return out
a,b=pairs(train),pairs(test)
shift=collections.Counter(x["shift"] for x in a).most_common(1)[0][0]
mode=collections.Counter(x["mi"] for x in a).most_common(1)[0][0]
lookup=collections.defaultdict(collections.Counter)
for x in a:lookup[x["d"]][x["mi"]]+=1
def predict(x):
    return "mi"+C[(C.index(x["d"][3])+shift)%17]+"o"
for x in b:
    x["shift_prediction"]=predict(x)
    x["lookup_prediction"]=lookup[x["d"]].most_common(1)[0][0] if lookup[x["d"]] else mode
    x["new_dri"]=not lookup[x["d"]]
print("DRI/MI pairs",len(a),len(b),"shift train",shift,"train accuracy",sum(x["shift"]==shift for x in a))
print("holdout",sum(x["mi"]==predict(x) for x in b),"baseline",sum(x["mi"]==mode for x in b),"lookup",sum(x["mi"]==x["lookup_prediction"] for x in b))
for x in b:print(x)
# Identify literal joins of distinct recurrent code units; no fuzzy edits.
pat=re.compile(r"(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib|mi|er|es|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[bcdfgjklmnprstvxz][aeiou]s?")
counts=collections.Counter(w for r in train for w in norm(r["chiffre"]) if pat.fullmatch(w))
# Require both components independently attested in at least two training ads.
docs=collections.defaultdict(set)
for r in train:
    for w in norm(r["chiffre"]):
        if pat.fullmatch(w):docs[w].add(r["image"])
units={w for w,v in docs.items() if len(v)>=2}
joins=[]
for tag,rs in (("train",train),("test",test)):
    for r in rs:
        for w in norm(r["chiffre"]):
            if w in units:continue
            seg=[(w[:i],w[i:]) for i in range(3,len(w)-2) if w[:i] in units and w[i:] in units]
            if seg:joins.append(dict(split=tag,image=r["image"],token=w,segments=seg))
print("joins",joins)
# Position discriminates the B series: an initial run (after optional A)
# vs internal B references. Fit maximum absolute date error in training
# initial codes; predict whether test codes fall in that range.
B=re.compile("b([aeio])(["+C+"])([oaui])")
ori=dt.date(1896,8,5);alphabet="aeio";vowels="oaui"
def dates(rs):
    ret=[]
    for r in rs:
        w=norm(r["chiffre"]);d=dt.date.fromisoformat(r["image"][:8])
        j=1 if w and re.fullmatch("a[bcdfgjk]o",w[0]) else 0
        while j<len(w) and (m:=B.fullmatch(w[j])) and vowels[alphabet.index(m[1])]==m[3]:j+=1
        for i,t in enumerate(w):
            m=B.fullmatch(t)
            if not m or vowels[alphabet.index(m[1])]!=m[3]:continue
            date=ori+dt.timedelta(days=17*alphabet.index(m[1])+C.index(m[2]))
            ret.append(dict(image=r["image"],group=t,initial=i<j,offset=(date-d).days,context=w[max(i-2,0):i+3]))
    return ret
da,db=dates(train),dates(test)
lim=max(abs(x["offset"]) for x in da if x["initial"])
print("B train limit",lim,"train internal",[x for x in da if not x["initial"]])
print("B test",db)
out=dict(train_pairs=a,test_pairs=b,train_shift=shift,baseline=mode,joins=joins,calendar_train=da,calendar_test=db,initial_max_error=lim,calendar_test_initial_in_limit=sum(x["initial"] and abs(x["offset"])<=lim for x in db),calendar_test_initial_total=sum(x["initial"] for x in db))
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/chatgpt_m1_10_frames.py

```python
"""Chronological B4 -> later M9/B4 grammatical frame transfer.
Fit deterministic next/previous token rules only on distinct 1888 B4 ads.
Do not assign lexical values, and report denominator including failures.
"""
import csv,re,hashlib,collections,json,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
p=Path(__file__).with_name("codex_m1_transcriptions.tsv")
rows=list(csv.DictReader(p.open(),delimiter="\t"));assert len(rows)==69
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
code=re.compile(r"[a-z]\d")
def words(s):
    s=unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
    s=re.sub(r"\b([a-z])\s+(\d)(?!\d)",r"\1\2",s)
    # Punctuation is not automatically a sentence boundary in these advertisements.
    w=re.findall(r"[a-z]\d\b|[a-z]+|\d+",s)
    if w and w[0] in ("b4","m9"):w=w[1:]
    if w and w[-1]=="m1":w=w[:-1]
    return w
train=[r for r in rows if r["image"]<"1889"];test=[r for r in rows if r["image"]>="1889"]
def examples(rs):
    d=collections.defaultdict(list)
    for r in rs:
        w=words(r["transcription"])
        for i,t in enumerate(w):
            # Include every occurrence of the clear frame, even when target is not a code.
            for k in (1,2,3):
                if i>=k and all(x.isalpha() for x in w[i-k:i]):
                    d[("after",tuple(w[i-k:i]))].append((r["image"],t))
                if i+k<len(w) and all(x.isalpha() for x in w[i+1:i+k+1]):
                    d[("before",tuple(w[i+1:i+k+1]))].append((r["image"],t))
    return d
a,b=examples(train),examples(test)
out=[]
for k,vs in a.items():
    if len({im for im,t in vs})<2 or len({t for im,t in vs})!=1:continue
    target=vs[0][1]
    if not code.fullmatch(target) or k not in b:continue
    if len(k[1])==1 and k[1][0] not in ("deja","serai","etre","somm","sommes","mon","du","merci","recu","rec","reç","lettre","let","ret"):continue
    held=b[k];out.append(dict(direction=k[0],frame=k[1],prediction=target,train=vs,test=held,correct=sum(t==target for im,t in held)))
out.sort(key=lambda x:(-x["correct"],-len(x["test"]),x["frame"]))
print("train/test",len(train),len(test),"rules",len(out))
for x in out:print(x)
# Complementary exact MOC dates; preserve abbreviations and counterexamples.
moc=[];groups=collections.defaultdict(list)
for r in rows:
    s=r["transcription"].lower()
    for m in re.finditer(r"\bmoc\s+(\d{1,2})\s*([nd])\b",s):
        moc.append(dict(image=r["image"],day=m[1],month=m[2],context=s[max(0,m.start()-22):m.end()+30]))
    w=words(s)
    for i,t in enumerate(w):
        if t in ("g2","g4","g5","g6","d6","d8","n6","n8","m2"):
            groups[t].append(dict(image=r["image"],context=w[max(0,i-3):i+4]))
print("MOC",moc)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),train=len(train),test=len(test),rules=out,moc=moc,contexts=dict(groups)),f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/chatgpt_mig10_coordinates.py

```python
"""MIG/BMA: test literal run lengths as two-dimensional coordinates.
No assumed plaintext and no truncation of lengths. Train on MIG only;
evaluate BMA separately. Preserve printed separators as a distinct model.
"""
import csv,re,hashlib,itertools,collections,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";P=ROOT/"07_Decouvertes/preuves"
rows=[]
for f in ("mig-1887-transcriptions.tsv","mig-1888-transcriptions.tsv","mig-1889-transcriptions.tsv","bma-transcriptions.tsv"):
    rows+=list(csv.DictReader((P/f).open(),delimiter="\t"))
assert len(rows)==147
data=collections.defaultdict(list)
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
    # Preserve separate digit strings, and exclude mixed rare symbols only
    # from the ordinary 1/5/9 run model. Never delete 3 inside a string.
    s=r["transcription"]
    blocks=re.findall(r"(?<!\d)[1359]+(?!\d)",s)
    blocks=[b for b in blocks if len(b)>=2 and set(b)<=set("159")]
    for b in blocks:
        runs=[(k,len(list(g))) for k,g in itertools.groupby(b)]
        data[im.rsplit("-",1)[1]].append(dict(image=im,block=b,runs=runs))
def pairs(runs,phase):
    return [((a,x),(b,y)) for (a,x),(b,y) in zip(runs[phase::2],runs[phase+1::2])]
out={}
for phase in (0,1):
    tr=[(r,p) for r in data["MIG"] for p in pairs(r["runs"],phase)]
    te=[(r,p) for r in data["BMA"] for p in pairs(r["runs"],phase)]
    known=collections.Counter(p for r,p in tr)
    fits=[]
    for cap in (5,9):
        def valid(p):return all(1<=n<=cap for _,n in p)
        fits.append(dict(cap=cap,train_valid=sum(valid(p) for r,p in tr),test_valid=sum(valid(p) for r,p in te),test_invalid=[dict(image=r["image"],block=r["block"],pair=p) for r,p in te if not valid(p)]))
    out[str(phase)]=dict(train_pairs=len(tr),test_pairs=len(te),seen_test=sum(p in known for r,p in te),capacity=fits,
        train_types=len(known),test_types=len(set(p for r,p in te)),new_test=[dict(image=r["image"],block=r["block"],pair=p) for r,p in te if p not in known])
    print("phase",phase,out[str(phase)])
# Separate model: 6 as literal obedience-confirmation tag. Test all messages
# with the stem 'obei', not merely the two selected positives from campaign 009.
obs=[]
for r in rows:
    s=r["transcription"]
    import unicodedata
    plain=unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
    if "obei" in plain or "6" in s:
        obs.append(dict(image=r["image"],obedience="obei" in plain,six=bool(re.search(r"\b6\b",s)),text=s))
print("obedience/6",obs)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(data=dict(data),pairs=out,obedience=obs),f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/book10_screen/manifest.tsv

```text
edition	volume	page	reader	url	file	sha256	error
LambertGentot1829	0rgl6YKiIjAC	37	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA37	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U1La_rEfUTelyHEJmHzFepEnZBQbQ	LambertGentot1829-37.png	8e6f6c8466a88f7c36d7e1bf8caa23397110556e45f27d97a9dd54113c2159f0	
LambertGentot1829	0rgl6YKiIjAC	69	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA69	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U3iaFfT2G37vhAYIdIqC2n4g4PB6A	LambertGentot1829-69.png	6b8b9c4faf350e294173f87af3c2c17e88d9419a7985d78caa02295c60819d56	
LambertGentot1829	0rgl6YKiIjAC	74	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA74	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U1Pkg_c-grUtTomIUz4nIw88q7ctw	LambertGentot1829-74.png	d747f314ebbc5203e30cfdc025ed902d4cce5571ed77cfbcbd6f207a3214e9a5	
LambertGentot1829	0rgl6YKiIjAC	137	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA137	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U1psL700d_7DhRFBuSHCzr1ZEjxqA	LambertGentot1829-137.png	65770dd4a0a92537a19a125cb0eec5a4aa10fdc0e55666cea88ab5793088fa25	
LambertGentot1829	0rgl6YKiIjAC	148	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA148	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U0BvvHCsuwD66Prr7KFRomTmVJEAQ	LambertGentot1829-148.png	62088b60ddac3b3c4871dc32e35339f29e1126232c3b45ab6c7281509d41460e	
LambertGentot1829	0rgl6YKiIjAC	274	https://books.google.fr/books?id=0rgl6YKiIjAC&pg=PA274	https://books.google.fr/books/content?id=0rgl6YKiIjAC&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U3MOENqcC9CX8UXZxnVuSSn2sULsg	LambertGentot1829-274.png	9cd21a5a658280ff0009cf6eea54aa3293c776f5dd423660193958dd28f7484a	
Boiste1823	CWxIqudLvy8C	37	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA37	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U3OcC-HVB3f2YBaBeqOy9EtPbyEUA	Boiste1823-37.png	715190918631321908917708696c886eddfb708327818e5373ed47bf9b4e1cf2	
Boiste1823	CWxIqudLvy8C	69	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA69	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U1wSQROIJYsQRcxRU9xb-eRo2eEQw	Boiste1823-69.png	3da182c3439ad70736009cd4a9e462ab49b6e268e1e6a55dc4335afcb2d61d78	
Boiste1823	CWxIqudLvy8C	74	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA74	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U2h2L_3Uswu_x-D1yMKM2dqaHmYyg	Boiste1823-74.png	ce9b15475125b1b9d8fbbd012c01220a71001e050f238fd3f529a88c6fafa61d	
Boiste1823	CWxIqudLvy8C	137	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA137	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U0NvjQGeMaLTyn0WV_7PNUoPCjWjw	Boiste1823-137.png	59096b33d9178b745bcdaf6d4e5735be477298aea3b63cc746303f4b15a86ae3	
Boiste1823	CWxIqudLvy8C	148	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA148	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U347L1L-j7tvvTGgKQ_2Tf9q22Wtg	Boiste1823-148.png	59bec257c04aa5a7bbdedc901475e7a7107d55fee1d4e44f39f1911d3f46c8c9	
Boiste1823	CWxIqudLvy8C	274	https://books.google.fr/books?id=CWxIqudLvy8C&pg=PA274	https://books.google.fr/books/content?id=CWxIqudLvy8C&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U1Ir8PnOuLfc9aOAYD2LGZf8Ke4jA	Boiste1823-274.png	f4e2c156343146c973043421d739e6b196a04f82afe7ecc816a18f44c86c21f6	
Gattel1813	sQkaq1c0cYgC	37	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA37	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U3eOQ_Y-MKmVY2-F7vr60HqDSbpVA	Gattel1813-37.png	26e3b5061f7541de6382e4ad3ac8523248adafc10a066ffce9823bffea4697d4	
Gattel1813	sQkaq1c0cYgC	69	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA69	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U192W513bstq_eGVkbt98MR6HOmOQ	Gattel1813-69.png	39aefe2d19d783ea3ae7462e927c3ab428c5d4c3b545af0f79baef899eb3aea8	
Gattel1813	sQkaq1c0cYgC	74	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA74	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U27cyG_obc6LngMK-dKMM9FopxnKg	Gattel1813-74.png	79e15de1d9e3d59e2ebb0972153f89819d55b8ffcda5a28efa026826ef685c79	
Gattel1813	sQkaq1c0cYgC	137	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA137	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U2TN2fK5PhFi4d4O1cT7V7FXCC8ag	Gattel1813-137.png	278e74cabaf4690f520618a53c444e981b55ee04f8b11e8fdefab4c0059148a4	
Gattel1813	sQkaq1c0cYgC	148	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA148	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U3o5Cyp3VKc4WNUXeRI3CKIhbGRgA	Gattel1813-148.png	3335f578ccd61107a91c561cd376ccb93dab9208e446cda5f787bd867c651b93	
Gattel1813	sQkaq1c0cYgC	274	https://books.google.fr/books?id=sQkaq1c0cYgC&pg=PA274	https://books.google.fr/books/content?id=sQkaq1c0cYgC&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U1YVEU-qIYlBnDKd9yKPOUVuBrC5w	Gattel1813-274.png	51d414d1f1312cdd7853a1b1728a3fc07558158bb061dfe61ab8aaaf24904cd2	
Spiers1854	FLQNAAAAYAAJ	37	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA37	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U27_1CaQojjeSsUrtyIARCS1i0-oA	Spiers1854-37.png	53feb28fef88011d11945cc1e59fd76063cccad9920f60b9f5ad1b4c0f184ff4	
Spiers1854	FLQNAAAAYAAJ	69	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA69	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U3vSrErY0Lfh15LJ5bTuT0YnX0Sxg	Spiers1854-69.png	cbcce267dac79d027d78345d73571ddff1cd6b2b8358847f9b97339d0f332ea2	
Spiers1854	FLQNAAAAYAAJ	74	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA74	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U1plsnm9LqPJMIEGFL6xBIyZur7ag	Spiers1854-74.png	5814fba59260ead9113cafa327a9f8df32bf59079cea9eb6009077e1e8b6883e	
Spiers1854	FLQNAAAAYAAJ	137	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA137	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U1nxPGOKlkm2nXScbf-A8r-EOBzvw	Spiers1854-137.png	3a5fd1d65dcb50e6090072ec5ccac1d48704fb629458253a06650691e83229bb	
Spiers1854	FLQNAAAAYAAJ	148	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA148	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U1kNBQDJqWyrVZ-ne18RnjOLV-l_Q	Spiers1854-148.png	3b414a5e7f5d212a1f8ced5f87c500220936dd727163f67a7d8ced3e88b88401	
Spiers1854	FLQNAAAAYAAJ	274	https://books.google.fr/books?id=FLQNAAAAYAAJ&pg=PA274	https://books.google.fr/books/content?id=FLQNAAAAYAAJ&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U1a_18Tlg7SPvq0ndqrLyGbrNMfAg	Spiers1854-274.png	4268acf2caaff840ec8452671877c078cf5b8cb18d36ddd7ba2903e9208f622e	
Spiers1873	dCU1AQAAMAAJ	37	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA37	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U1vF6r4RIYfc2Oe_rrpVo_rbfksMA	Spiers1873-37.png	5c1e7bbfc3e88c76472dd4a36a269b515f89404e213768acf9e612508807ae1a	
Spiers1873	dCU1AQAAMAAJ	69	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA69	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U2K8t4k0xqhzXhghs4shLk9nI5OXQ	Spiers1873-69.png	466314402a401181b5a1ff851be2ac860328b70189b16b0413f460053696ff0e	
Spiers1873	dCU1AQAAMAAJ	74	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA74	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U3WGW-qZE2BtXYjOnygv7byv8J2XA	Spiers1873-74.png	b10d7a7ea73d71477b412a70ca00dcd8c6ee51c5d3ed86c8e0fbb276f451db23	
Spiers1873	dCU1AQAAMAAJ	137	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA137	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U1dLzwDUqK7ONUy0c1YP0nOFttUnw	Spiers1873-137.png	707dbe006697d107cb975ef546c667fd3c53061f169f4ddcb61b149d5ae85c08	
Spiers1873	dCU1AQAAMAAJ	148	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA148	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U3a_CYGoMmdLg4iWFjO1JUl1Nhs4w	Spiers1873-148.png	7abbf6b23fce0d3263970b2115c3b4db2401b6a4f8a5ff4438578a285f2ea3d1	
Spiers1873	dCU1AQAAMAAJ	274	https://books.google.fr/books?id=dCU1AQAAMAAJ&pg=PA274	https://books.google.fr/books/content?id=dCU1AQAAMAAJ&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U2JxRJ7kYkSzDD_TzyFVWlXJTx1tA	Spiers1873-274.png	3814a7e572452c1300bbd58501d386c6e364bed81414216ff56ff1799d9f3df5	
Tarver1867	jZbD7R_3Fk8C	37	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA37	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U2vkU5CCSmcaTVIh0qvopX2IdOQhA	Tarver1867-37.png	4788e8ddff7608c4656d695fa81b4ea686938460c11bd7a79feacb894890558f	
Tarver1867	jZbD7R_3Fk8C	69	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA69	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U3V3UQeP6pu9GlZn1qUgaZtIsAiVg	Tarver1867-69.png	91151c038a627cff05ca0f754164af8e72f033ecebe9ed887c76255c6da6d9d7	
Tarver1867	jZbD7R_3Fk8C	74	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA74	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U302m2hX-6VYlYTmNzlWy2w7MjwrQ	Tarver1867-74.png	27cd7d13dfa1ba554e530d4732528dc84ba3bdf5100d973f4b57df0ef651d64b	
Tarver1867	jZbD7R_3Fk8C	137	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA137	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U31um29dwMLMINnfv9nFk6p_WHv-w	Tarver1867-137.png	a2b966988a7131ccff8c84a07974ebd2ce6413192c8a62ec2750f9728c0b436d	
Tarver1867	jZbD7R_3Fk8C	148	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA148	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA148&img=1&zoom=3&sig=ACfU3U0HpZVlb6kuTFXzkY-F4UnBXeel1g	Tarver1867-148.png	009ed40529889d4bc107f5abc56c4a06c78da2590dc9123b0ce8d3248b69a971	
Tarver1867	jZbD7R_3Fk8C	274	https://books.google.fr/books?id=jZbD7R_3Fk8C&pg=PA274	https://books.google.fr/books/content?id=jZbD7R_3Fk8C&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U1Rl8bHVYHbWwAZGjMfIS5NQxUi3w	Tarver1867-274.png	f53884b03ffee8fcbdb776813a556460c0b45a614ae36bb915c5458041ef640d
```

## Empreintes des résultats et scripts locaux

```text
389b74cc6d51f6b45c2d8e34fe9c257541f909b36ddd6a72c522d19e17d10c5e  experiments/chatgpt_book10_capacity.json
895fe04c006f052c4ee6845f15d23f1dd1f2a35b1b59b7fddcf1337ba4709842  experiments/chatgpt_book10_capacity_final.json
10dc4546657c8fad4aa9f87830681aa56a6be3dd949107c897e56b818b002fc1  experiments/chatgpt_book10_capacity_headwords.json
fbb615e81e0da4c64a5af19c939e37d56da8619f5e560b84c12a8620eff50f78  experiments/chatgpt_m1_10_frames.json
ccc3daa2d772137ff539bb27639eae9e9bd42e594b3288e48456daa7a973aefe  experiments/chatgpt_mig10_coordinates.json
f143bb8c3ad5bc4b13e0100b23fbec1a1a2313d004f497f196df34442ee919b9  experiments/chatgpt_vp10_structure.json
2763a8b8387b1bfecacab16111ccdcb638f4494fc60a9e3a2a146784a1a8438d  experiments/chatgpt_book10_capacity.py
1d049dd3f3f353c75d6858f35c45fbafe9cdee0acef81b622f952a1afcc157cf  experiments/chatgpt_book10_capacity_final.py
337d31bf7c18d88e43f9cf9b460ba0971086e57caa53c85e815c4b044ed888a3  experiments/chatgpt_book10_capacity_headwords.py
ffc451d1af54636a9885c5ebc4e95da0ace0016ffc745e9fae9318a2da3880a4  experiments/chatgpt_book10_screen.py
3a68f55df86263f622af79e3ddb796922dcde27172339268329f07e34b46acbc  experiments/chatgpt_m1_10_frames.py
525bb68d87c9814418ff7c776bccdecaff0ff4c1f34a33bade160359e11017ae  experiments/chatgpt_mig10_coordinates.py
dc9c2ccb92eca5cbd91d21a53b8690062a498a9df379b5ba546712b5f2d3a810  experiments/chatgpt_vp10_structure.py
a2025f905daa1d896a072c187b14f4cea34d21c62fdcb8eac6e6f17177830adc  experiments/book10_screen/manifest.tsv
e0341cb6797306cd31d39c23fdb98f1be8576cb366c2e3e565e6296ae6e9490e  experiments/book10_landais/Landais1860-573.png
a2c4d98c014bd67f5c8291d15273dc4ed9b66ceec1a2500523003e729e625fd2  experiments/book10_landais/Landais1860-574.png
e6568966d95eb13ecebf1f3c4bb764ff4f2304a26550012977fad70e2a99bf2f  experiments/book10_landais/Landais1860-575.png

```
