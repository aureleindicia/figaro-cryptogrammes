# Campagne 016 — répertoires mixtes, invariants et limites de transfert

Base distante vérifiée : 33c7186149180d070ec4326f5ae4406277249f13. Les trois publications 015 sont présentes ; la clé Landais n'a pas été reconstruite de nouveau. Travail réservé sous MIX16 ; KEY15-BOOK reste à Codex. Aucun changement de catalogue, de transcription ou d'ancien rapport. Les deux vérificateurs du catalogue ont reproduit leurs sorties byte à byte (verifier_OK, catalogue_OK, 295 confirmations conservées).

## Brunswik 1869 : transfert contrôlé de la clé historique

Volume TzpWAAAAcAAJ, [Dictionnaire pour la correspondance télégraphique secrète](https://books.google.fr/books?id=TzpWAAAAcAAJ). Les tables mixtes sont attestées sur les pages imprimées 3 (lettres et groupes de lettres), 4–5 (conjugaisons, genre, nombre, ponctuation), 11 (aimer), ainsi que les pages lexicales. Les vingt fichiers ciblés de mix16_brunswik, dont des copies d'anciens scans, passent leur contrôle SHA-256 ; la vue PA96 est blanche et n'a fourni aucune lecture. La pagination n'est pas assimilée partout à une formule uniforme : la page 98 contient 8900–8999, la page 101 contient 9200–9299. Les valeurs sont lues sur les en-têtes imprimés.

Contrôle positif : la méthode Müller Brunswik-300 est documentée pour 18790225-49 et 18791018-12 (0759/759 → 0459 AIMER, p.11), et 18800606-34 (5594 → 5294 LUNDI, p.59). Les trois images d'annonces ont été relues et le résultat comparé aux fiches sources Audit/donnees/annonces.jsonl. Ce contrôle ne concerne pas des annonces nouvellement résolues.

Transfert tenté sur les deux annonces des 14 et 15 mai 1893, à partir de cinq affixes imprimés, sans ajustement libre. Trois décalages -300, 0, +300 ; sélectionner sur les deux affixes du 14, contrôler les trois du 15. Pour -300, 5594 donne LUNDI après m' et 8972 donne VIEIL OU VIEUX avant ont : 0/2 compatibles littéralement. Pour 0, MITOYEN et MADRID : 0/2. Pour +300, OCTOBRE et case vide : deux indéterminés, puis deux incompatibilités littérales sur les trois groupes du 15. Aucun réglage calibré sur les deux contraintes. La qualification des affixes est conservatrice et manuelle ; les hypothèses de concaténation littérale et de lecture des affixes sont explicites, la flexion codée séparément et la réaffectation des cases ne sont pas exclues. Les quinze lectures, leurs pages et leurs empreintes sont dans le JSON.

Contre-test indépendant du français : 172 groupes explicites de quatre chiffres dans sept annonces de 1888–1893, sans découper les longues chaînes. Six occurrences donnent une valeur négative après -300 ; quatre dépassent 9999 après +300. Le transfert direct de la soustraction ordinaire (sans boucle modulo) est donc exclu pour le corpus entier, indépendamment des hypothèses lexicales. Le décalage 0 reste dans l'intervalle numérique mais échoue aux deux affixes du 14. Ne pas généraliser à toutes les variantes de Brunswik.

## Invariants, homophones et répertoires documentés

Valerio 1896, deuxième partie p.31 : lorsque seule la page est permutée, le rang reste invariant ; chez Bazeries, la dizaine du rang peut aussi changer. Magasin pittoresque 1892 p.123 permet plusieurs positions pour le même mot. Test conditionnel sur deux cribs anciens des familles nº1 et 5225/444/77/90 : AIME 10,51 vs 01026, COEUR 74,21 vs 13720. L'égalité des rangs échoue deux fois ; même l'hypothèse d'une fonction uniforme sur le dernier chiffre échoue (1 devrait donner 6 et 0). Une bijection libre sur les rangs entiers reste compatible avec ces deux exemples, sans prédiction. C'est une contrainte pour un modèle à entrée unique commune ; les cribs eux-mêmes ne sont pas confirmés, et les homophones ou des entrées distinctes peuvent supprimer la contradiction. L'instrument Landais 015 contient 1 345 libellés distincts après casefold, aucun libellé exactement répété ; cela ne prouve pas l'absence d'homonymes, de formes équivalentes ni d'entrées absentes.

Armand Coste, Code télégraphique français (1888), [notice et sommaire](https://jmcvey.net/cable/codescan_notes.htm), [pp.617–618](https://jmcvey.net/cable/coste_code_telegraphique_1888_p617-18_700w433h.jpg) : fac-similé consulté via accès web, mode d'emploi de la table syllabétique (mots de six lettres, autres parties au moins sept ; possibilité de chiffrer les numéros par une clé conventionnelle), [pp.500–501](https://jmcvey.net/cable/coste_code_telegraphique_1888_p500-1_700w501h.jpg) : numéros, mots de transmission et entrées imprimées ou manuscrites. Téléchargements locaux de trois images et HathiTrust refusés HTTP 403 ; conserver le manifeste des échecs. Aucun index de Coste obtenu. Criblage structurel V (55 annonces) et P-C (21) : respectivement 79 et 40 types de mots de 4–5 lettres répétés dans au moins deux annonces, parmi lesquels DRIVO (16), LARSO (12), FRATA (19), COSIO (5). Les comptes incluent du clair : ils ne sont pas des nombres de codes confirmés. Le transfert littéral des mots de transmission Coste en tant que groupes V/P-C courts est incompatible avec leurs longueurs ; troncature ou nouveau code non exclu. Ne pas confondre ce filtre avec une réfutation de toute table syllabétique.

Baravelli : [déposition imprimée, enquête 1904, pp.525–526](https://affaire-dreyfus.com/wp-content/uploads/2014/07/1904_ENQUETE__CC_VOL_-2.pdf#page=525), pages visuellement contrôlées : quatre tailles de groupes, 1, 2, 3 et 4 chiffres, avec syllabes, cases à compléter et permutation de pages. Aucun fac-similé du dictionnaire original obtenu. Un modèle à une unité par bloc imprimé échoue sur les blocs de plus de quatre chiffres : 99 occurrences sur 71 annonces MIG (123 au total), 21 sur 14 annonces BMA (24 au total). Les chiffres en clair ne sont pas retirés systématiquement ; aucun résultat sur une segmentation en unités de longueur variable. Le même modèle numérique direct n'explique pas G2, M2, N8 dans M1. Essai auxiliaire Brunswik p.3, lettre convertie par A=0 ou A=1 puis chiffre inchangé : G2 → 0062 j ou 0072 pl. Trois contextes de désignation dans M9 ; ce filtre ne tranche pas l'usage d'initiales ou de fragments. Ces essais de forme n'identifient aucun répertoire réel des deux familles.

## Coordination et reprise

Codex a trouvé deux publicités de décembre 1885 pour le dictionnaire à clés multiples, puis la notice 2472 de la Chronique du 5 décembre 1885, attestée sur scan et attribuée à Dayre de Mailhol. Dernier message (12:56:46 UTC) : deux notices distinctes 11598 (17 novembre, imprimeur Morieu) et 12269 (7 décembre, imprimeur Noizette), même collation XII–544 p. et prix 5 francs, encore en cours de vérification des images. Ne pas conclure à deux paginations ni à un déchiffrement avant sa revue. Voir reports/codex-key15-book.md, tâche laissée ouverte à Codex. BODI reste sans image lisible (rapport V-EXTERNAL). Les intercalaires AIM n'ont pas été réanalysés sans nouvelle preuve. Pas de nouvelle validation indépendante de sens pour MIG/BMA, M1 ou V.

Diagnostic local CoS : multiAgent.enabled=true, maxWorkers=2, globalMaxWorkers=2, chatsAtOnce=3, backgroundChats=true. Les derniers démarrages ont reçu leurs tâches mais aucun retour avant expiration (journal du 27 novembre 12:34:11 et 12:34:13 UTC). Environ 6 Gio de swap utilisé et 2,9 Gio de RAM disponible pendant la passe ; causalité non démontrée. Pas de nouvelle ouverture simultanée, ni changement de configuration à chaud ; recommandation à l'utilisateur : fermer les onglets auxiliaires périmés, tester sans background chats, vérifier le modèle, redémarrer l'application seule après sauvegarde puis tester un seul auxiliaire. L'utilisateur a demandé le dépannage pendant la campagne. Aucun résultat de worker revendiqué.

Reproduction : depuis Figaro_collab, python experiments/chatgpt_mix16.py produit le JSON en stdout ; deux exécutions identiques après correction de l'ordre des ensembles. Les manifestes de scans et les dépendances sont conservés. Résultat scientifique borné : zéro nouvelle clé Figaro démontrée, zéro nouvelle lecture confirmée ; priorité aux exemplaires Mailhol/Bazeries réels et à la comparaison des entrées sur les cribs réservés. Aucun calcul lourd concurrent.

## `reports/chatgpt-campagne-016.sha256`

````text
6e043d188b105537573e1655ee01fe4914cfe05791b7bd5b9ec4c29a635c68d8  experiments/chatgpt_mix16.py
b2829828c7ebd43a35ee4307cf8fbbf4ad48df6e049af6e4945ff4ad22b2c807  experiments/chatgpt_mix16.json
f76990a5501ebccc75413619779a0c264eb1312a9959071c0ff64bb1423502d6  experiments/mix16_brunswik/manifest.tsv
618c239b568bb6a74141b3d3d96e4415c039c64fbca10182f850ac6eeb289406  experiments/mix16_brunswik/manifest_extra.tsv
46b89acdbd3f9b7324864b97ce747011d7bdcc066fe3d22c2dcf3bb11e690a87  experiments/mix16_coste/manifest.json
9b2b9e3df5bc76e2014ef8b0bd8c23be4d24bead8a7db0160ad7fd903be7e101  reports/chatgpt-campagne-016.md
````

## `experiments/chatgpt_mix16.py`

````python
"""MIX16: bounded historical codebook tests; no plaintext inferred.
Run from Figaro_collab; all calculations small and deterministic.
"""
import csv, json, re, hashlib
from pathlib import Path
from collections import Counter

E = Path(__file__).resolve().parent
P = E.parent.parent / "Figaro/07_Decouvertes/preuves"

def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Each tuple: printed value, page, manual reading; test decisions are
# conservative literal French affix compatibility, not language scores.
# +: compatible; -: literal spelling incompatible; ?: unresolved.
data = [
    ("18930514-R", 5594, "m’", [(5294,59,"lundi","-"),(5594,62,"mitoyen","-"),(5894,65,"octobre","?")]),
    ("18930514-R", 8972, "ont", [(8672,93,"vieil ou vieux","-"),(8972,98,"Madrid","-"),(9272,101,"case vide","?")]),
    ("18930515-R1", 5704, "m’", [(5404,61,"marchand","-"),(5704,64,"musique","-"),(6004,67,"ôter","+")]),
    ("18930515-R1", 3433, "s", [(3133,38,"échauffement","+"),(3433,41,"entrer","-"),(3733,44,"fabriquer","-")]),
    ("18930515-R1", 1584, "e", [(1284,19,"brillant","+"),(1584,22,"chambellan","?"),(1884,25,"colonie","-")]),
]
folder = E / "mix16_brunswik"
manifest = rows(folder/"manifest.tsv")+rows(folder/"manifest_extra.tsv")
for row in manifest:
    if row["sha256"]:
        assert sha(folder/row["fichier"]) == row["sha256"]
out = {"brunswik": [], "manifest_verified": sum(bool(r["sha256"]) for r in manifest)}
for j, delta in enumerate((-300,0,300)):
    witnesses = []
    for ad, code, affix, readings in data:
        k,p,word,result=readings[j]
        assert code+delta==k
        witnesses.append(dict(ad=ad,code=code,affix=affix,entry=k,page=p,word=word,
                              literal=result,sha256=sha(folder/f"Brunswik-{p}.png")))
    train=Counter(w["literal"] for w in witnesses[:2])
    test=Counter(w["literal"] for w in witnesses[2:])
    out["brunswik"].append(dict(delta=delta,calibration=dict(train),holdout=dict(test),
                                admissible=not train["-"], fully_calibrated=train["+"]==2,
                                witnesses=witnesses))

# Valerio's page-only permutation leaves rank invariant. A more permissive
# model lets rank digits be globally relabelled; a function must remain consistent.
# The two cribs below are hypotheses, NOT established readings.
pairs=[("aime",51,26),("coeur",21,20)]
def mapping(pairs,mod,bijection):
    forward={}; backward={}; conflicts=[]
    for w,a,b in pairs:
        a,b=a%mod,b%mod
        if a in forward and forward[a]!=b: conflicts.append([w,a,b,"function"])
        if bijection and b in backward and backward[b]!=a: conflicts.append([w,a,b,"injectivity"])
        forward.setdefault(a,b); backward.setdefault(b,a)
    return dict(mapping=forward,conflicts=conflicts,consistent=not conflicts)
out["rank_invariants"]={"conditional_anchors":pairs,
   "rank_equal":all(a==b for _,a,b in pairs),
   "unit_equal":all(a%10==b%10 for _,a,b in pairs),
   "rank_bijection":mapping(pairs,100,True),
   "unit_bijection":mapping(pairs,10,True),
   "limitation":"same unique entry; homophones or distinct entries invalidate this assumption"}

# Coste (1888) six-letter syllabic transmission and >=7 elsewhere.
# Repeated exact tokens, not arbitrary alleged ciphertext: count the actual
# witnesses, without assuming that every token is encoded.
out["coste"]={}
for file in ("v-corps.tsv","p-c-1896.tsv"):
    corpus=rows(P/file)
    counts=Counter()
    ads={}
    for row in corpus:
        for token in sorted(set(re.findall(r"\b[a-zA-Z]{4,8}\b",row["chiffre"].lower()))):
            counts[token]+=1
            ads.setdefault(token,[]).append(row["image"])
    short={t:ads[t] for t,n in counts.items() if n>=2 and len(t)<6}
    out["coste"][file]={"ads":len(corpus),"repeated_short_types":len(short),
                       "witnesses":short,"source_sha256":sha(P/file)}

# Baravelli (1873): direct single-unit reading of a printed digit block
# has a hard maximum of four digits. Do not silently resegment a block.
out["baravelli"]={}
for family, files in {"MIG":["mig-1887-transcriptions.tsv","mig-1888-transcriptions.tsv","mig-1889-transcriptions.tsv"],
                      "BMA":["bma-transcriptions.tsv"]}.items():
    witnesses=[]; n=0
    for file in files:
        for row in rows(P/file):
            n+=1
            for block in re.findall(r"\d+",row["transcription"]):
                if len(block)>4:
                    witnesses.append([row["image"],block])
    out["baravelli"][family]={"ads":n,"long_blocks":len(witnesses),"ads_with_long_blocks":len(set(x[0] for x in witnesses)),
                            "witnesses":witnesses}
out["m1"]={"source_sha256":sha(E/"codex_m1_transcriptions.tsv"),
           "ads":len(rows(E/"codex_m1_transcriptions.tsv")),
           "direct_alphanumeric_examples": ["G2","M2","N8"],
           "limitation":"no direct all-numeric Baravelli cell; adaptation is not excluded"}
# Brunswik pp.3–5: a second, explicitly specified adaptation of the
# M1 notation. Convert letter A to 0 or 1, append the literal digit.
# A code functioning as a designation cannot be translated as a bare
# consonant cluster if the model asserts a complete literal reading.
for start in (0,1):
    value=(ord("G")-ord("A")+start)*10+2
    glyph={62:"j",72:"pl"}[value]
    contexts=[]
    for r in rows(E/"codex_m1_transcriptions.tsv"):
        if re.search(r"\b(?:près\s+de|att\.|av\.\s+d\s+et)\s+g\s*2\b",r["transcription"],re.I):
            contexts.append([r["image"],r["transcription"]])
    out["m1"][f"alphabet_start_{start}"]={"G2":value,"entry":glyph,"designation_contexts":contexts,
                                         "source_sha256":sha(E/"book11_brunswik_rules/Brunswik-3.png"),
                                         "limitation":"bare cluster incompatible with literal designation; initials/fragment encoding not excluded"}
# The existing AIM reconstruction is an instrument, not rebuilt here.
landais=E/"chatgpt_key15_landais_key.json"
words=Counter(w.casefold() for variants in json.loads(landais.read_text())["entries"].values() for w in variants)
out["landais_control"]={"source_sha256":sha(landais),"distinct_display_labels":len(words),
                         "repeated_exact_display_labels":sum(n>1 for n in words.values()),
                         "limitation":"partial headword labels, not semantic uniqueness or exhaustive homophone count"}
# Positive controls from previously solved Brunswik messages.
out["brunswik_positive_controls"]=[
    {"ads":["18791018-12","18790225-49"],"printed":"0759 / 759","entry":"0459","word":"aimer","page":11,
     "source_sha256":sha(E/"book11_brunswik_rules/Brunswik-11.png")},
    {"ads":["18800606-34"],"printed":"5594","entry":"5294","word":"lundi","page":59,
     "source_sha256":sha(folder/"Brunswik-59.png")}]
# The known Figaro rule is ordinary subtraction, not modular wrap.
# The 1893 run contains concatenated four-digit groups; only explicit
# standalone four-digit runs are retained here to avoid choosing a segmentation.
out["brunswik_range"]={}
for delta in (-300,0,300):
    bad=[]; n=0
    for row in rows(P/"groupes-quatre-chiffres.tsv"):
        for token in re.findall(r"(?<![\d?])[0-9]{4}(?![\d?])",row["chiffre"]):
            n+=1
            if not 0<=int(token)+delta<=9999:
                bad.append([row["image"],token,int(token)+delta])
    out["brunswik_range"][str(delta)]={"occurrences":n,"out_of_range":bad,
        "limitation":"ordinary integer addition only, not modular wrap; excludes concatenations"}
out["sources"]={"corpus":{f:sha(P/f) for f in ("groupes-quatre-chiffres.tsv","livre-1892-1893.tsv",
        "5225-444-transcriptions.tsv","77-90-transcriptions.tsv","mig-1887-transcriptions.tsv",
        "mig-1888-transcriptions.tsv","mig-1889-transcriptions.tsv","bma-transcriptions.tsv")},
    "coste_rules":"https://jmcvey.net/cable/coste_code_telegraphique_1888_p617-18_700w433h.jpg",
    "baravelli_description":"https://affaire-dreyfus.com/wp-content/uploads/2014/07/1904_ENQUETE__CC_VOL_-2.pdf#page=525"}
print(json.dumps(out,ensure_ascii=False,indent=2))
````

## `experiments/chatgpt_mix16.json`

````json
{
  "brunswik": [
    {
      "delta": -300,
      "calibration": {
        "-": 2
      },
      "holdout": {
        "-": 1,
        "+": 2
      },
      "admissible": false,
      "fully_calibrated": false,
      "witnesses": [
        {
          "ad": "18930514-R",
          "code": 5594,
          "affix": "m’",
          "entry": 5294,
          "page": 59,
          "word": "lundi",
          "literal": "-",
          "sha256": "b6e22b2622077fd92e7b48051d967f37617f00c5ccc21f2eca98e7bb1b92949d"
        },
        {
          "ad": "18930514-R",
          "code": 8972,
          "affix": "ont",
          "entry": 8672,
          "page": 93,
          "word": "vieil ou vieux",
          "literal": "-",
          "sha256": "d0767a46620386daa78629c18dd943cf8e19ae7f9af94126f3afa595a9066a8a"
        },
        {
          "ad": "18930515-R1",
          "code": 5704,
          "affix": "m’",
          "entry": 5404,
          "page": 61,
          "word": "marchand",
          "literal": "-",
          "sha256": "6fd3b6d5d7b82bc33784b2656cc7dc0985989755496550e535f47eb5358224e4"
        },
        {
          "ad": "18930515-R1",
          "code": 3433,
          "affix": "s",
          "entry": 3133,
          "page": 38,
          "word": "échauffement",
          "literal": "+",
          "sha256": "d2955e045ca60c32d1a0c84d0d8de1889605b0e89b1894a8e107fdf2ca945208"
        },
        {
          "ad": "18930515-R1",
          "code": 1584,
          "affix": "e",
          "entry": 1284,
          "page": 19,
          "word": "brillant",
          "literal": "+",
          "sha256": "d2c042b029a548ec8124abc38fd74c740194d18026cadc9a214f4a2d1ad2cd75"
        }
      ]
    },
    {
      "delta": 0,
      "calibration": {
        "-": 2
      },
      "holdout": {
        "-": 2,
        "?": 1
      },
      "admissible": false,
      "fully_calibrated": false,
      "witnesses": [
        {
          "ad": "18930514-R",
          "code": 5594,
          "affix": "m’",
          "entry": 5594,
          "page": 62,
          "word": "mitoyen",
          "literal": "-",
          "sha256": "ce7583a72ce216cb7ba0a95ac61a40f173b44dce74742497c34ce7c627a1696a"
        },
        {
          "ad": "18930514-R",
          "code": 8972,
          "affix": "ont",
          "entry": 8972,
          "page": 98,
          "word": "Madrid",
          "literal": "-",
          "sha256": "56f701e985348e15276e504964ed54c1cf7ecd8540fe656d35867a18b3e63ae6"
        },
        {
          "ad": "18930515-R1",
          "code": 5704,
          "affix": "m’",
          "entry": 5704,
          "page": 64,
          "word": "musique",
          "literal": "-",
          "sha256": "388eab39133ffa3f5104bb2d019b1c7c5099ecac042f470d3d6a104052137d93"
        },
        {
          "ad": "18930515-R1",
          "code": 3433,
          "affix": "s",
          "entry": 3433,
          "page": 41,
          "word": "entrer",
          "literal": "-",
          "sha256": "ceeee98cb31329394d1306e6acb177a82e83124b91000250434ea56e2c21d4ca"
        },
        {
          "ad": "18930515-R1",
          "code": 1584,
          "affix": "e",
          "entry": 1584,
          "page": 22,
          "word": "chambellan",
          "literal": "?",
          "sha256": "d99b4b112dae3d6b6beb71ff6d9057118a4d3a7d2a5c8a47794338df7148b6b9"
        }
      ]
    },
    {
      "delta": 300,
      "calibration": {
        "?": 2
      },
      "holdout": {
        "+": 1,
        "-": 2
      },
      "admissible": true,
      "fully_calibrated": false,
      "witnesses": [
        {
          "ad": "18930514-R",
          "code": 5594,
          "affix": "m’",
          "entry": 5894,
          "page": 65,
          "word": "octobre",
          "literal": "?",
          "sha256": "7ca06e707a5906394fe2a3b3e8a76f8dc6239fc56797fb9588aeca84abee1640"
        },
        {
          "ad": "18930514-R",
          "code": 8972,
          "affix": "ont",
          "entry": 9272,
          "page": 101,
          "word": "case vide",
          "literal": "?",
          "sha256": "64ad8f8a896e1d8dbfc07a1f3c3fb1678278a697bec3cf03e2491c113505635c"
        },
        {
          "ad": "18930515-R1",
          "code": 5704,
          "affix": "m’",
          "entry": 6004,
          "page": 67,
          "word": "ôter",
          "literal": "+",
          "sha256": "c1af6e93ea1111f1fcfe07f33b11e6e56af4048f4390ac7dff726807a4f6b7cb"
        },
        {
          "ad": "18930515-R1",
          "code": 3433,
          "affix": "s",
          "entry": 3733,
          "page": 44,
          "word": "fabriquer",
          "literal": "-",
          "sha256": "f4985b3f1cc7d0f0167fc61f31b4ac34f37987c18a7eb359c77715df7f5270b8"
        },
        {
          "ad": "18930515-R1",
          "code": 1584,
          "affix": "e",
          "entry": 1884,
          "page": 25,
          "word": "colonie",
          "literal": "-",
          "sha256": "be5b1734ff9398ff3e63ba02f5e2362e63db450a5ed9dde0f316fb8abc2635a6"
        }
      ]
    }
  ],
  "manifest_verified": 20,
  "rank_invariants": {
    "conditional_anchors": [
      [
        "aime",
        51,
        26
      ],
      [
        "coeur",
        21,
        20
      ]
    ],
    "rank_equal": false,
    "unit_equal": false,
    "rank_bijection": {
      "mapping": {
        "51": 26,
        "21": 20
      },
      "conflicts": [],
      "consistent": true
    },
    "unit_bijection": {
      "mapping": {
        "1": 6
      },
      "conflicts": [
        [
          "coeur",
          1,
          0,
          "function"
        ]
      ],
      "consistent": false
    },
    "limitation": "same unique entry; homophones or distinct entries invalidate this assumption"
  },
  "coste": {
    "v-corps.tsv": {
      "ads": 55,
      "repeated_short_types": 79,
      "witnesses": {
        "dribo": [
          "18960804-V",
          "18960826-V",
          "18960829-V",
          "18960830-V"
        ],
        "drijo": [
          "18960804-V",
          "18960816-V",
          "18960823-V",
          "18960911-V",
          "18960930-V"
        ],
        "fraxa": [
          "18960804-V",
          "18960819-V",
          "18960820-V",
          "18960902-V",
          "18960905-V",
          "18960920-V",
          "18960927-V",
          "18961004-V",
          "18961009-V"
        ],
        "galbo": [
          "18960804-V",
          "18960808b-V",
          "18960815-V",
          "18960816-V",
          "18960820-V",
          "18960823-V",
          "18960829-V",
          "18960905-V",
          "18960906-V",
          "18960908-V",
          "18960915-V",
          "18960917-V",
          "18960918-V"
        ],
        "galko": [
          "18960804-V",
          "18960814-V",
          "18960829-V",
          "18960905-V",
          "18961009-V",
          "18961015-A"
        ],
        "lardo": [
          "18960804-V",
          "18960827-V",
          "18960829-V",
          "18960910-V",
          "18960915-V",
          "18961015-A"
        ],
        "larko": [
          "18960804-V",
          "18960811-V",
          "18960912-V"
        ],
        "larpo": [
          "18960804-V",
          "18960808-V",
          "18960819-V",
          "18960822-V",
          "18960825-V",
          "18960827-V",
          "18960901-V",
          "18960903-V",
          "18960912-V",
          "18960915-V",
          "18960926-V",
          "18960930-V",
          "18961003-V",
          "18961008-V",
          "18961009-V"
        ],
        "mico": [
          "18960804-V",
          "18960808b-V",
          "18960814-V",
          "18960826-V",
          "18960930-V",
          "18961001-V"
        ],
        "erbo": [
          "18960805-V",
          "18960808b-V",
          "18960809-V",
          "18960811-V",
          "18960812-V",
          "18960820-V",
          "18960823-V",
          "18960905-V",
          "18960906-V",
          "18960909-V",
          "18960911-V",
          "18960913-V",
          "18961003-V",
          "18961009-V",
          "18961015-A"
        ],
        "erdo": [
          "18960805-V",
          "18960812-V",
          "18960815-V",
          "18960818-V",
          "18960820-V",
          "18960825-V",
          "18960828-V",
          "18960830-V",
          "18960908-V",
          "18960910-V",
          "18960911-V",
          "18960913-V",
          "18960916-V",
          "18960926-V",
          "18961001-V",
          "18961003-V",
          "18961008-V",
          "18961014-V"
        ],
        "flebo": [
          "18960805-V",
          "18960806-V",
          "18960821-V",
          "18960828-V",
          "18960830-V",
          "18960902-V",
          "18960916-V",
          "18960923-V",
          "18961014-V"
        ],
        "frasa": [
          "18960805-V",
          "18960809-V",
          "18960819-V",
          "18960822-V",
          "18960830-V",
          "18960901-V",
          "18960905-V",
          "18960906-V",
          "18960911-V",
          "18961004-V",
          "18961009-V"
        ],
        "larso": [
          "18960805-V",
          "18960806-V",
          "18960807-V",
          "18960808b-V",
          "18960816-V",
          "18960822-V",
          "18960826-V",
          "18960830-V",
          "18960903-V",
          "18960912-V",
          "18961004-V",
          "18961009-V"
        ],
        "larzo": [
          "18960805-V",
          "18960808b-V",
          "18960811b-V",
          "18960813-V",
          "18960816-V",
          "18960819-V",
          "18960823-V",
          "18960830-V",
          "18960901-V",
          "18960904-V",
          "18960906-V",
          "18960909-V",
          "18960912-V",
          "18960917-V",
          "18960918-V",
          "18960926-V",
          "18961001-V",
          "18961004-V",
          "18961008-V"
        ],
        "cagro": [
          "18960806-V",
          "18960807-V",
          "18960811b-V",
          "18960816-V",
          "18960909-V",
          "18960910-V"
        ],
        "capro": [
          "18960806-V",
          "18960828-V",
          "18960830-V"
        ],
        "drito": [
          "18960806-V",
          "18960807-V",
          "18960811-V",
          "18960821-V",
          "18960830-V",
          "18960903-V",
          "18960904-V",
          "18960913-V",
          "18960917-V",
          "18961003-V",
          "18961004-V"
        ],
        "drivo": [
          "18960806-V",
          "18960808b-V",
          "18960811b-V",
          "18960814-V",
          "18960825-V",
          "18960903-V",
          "18960906-V",
          "18960911-V",
          "18960912-V",
          "18960916-V",
          "18960918-V",
          "18960920-V",
          "18961004-V",
          "18961008-V",
          "18961009-V",
          "18961014-V"
        ],
        "flero": [
          "18960806-V",
          "18960811b-V",
          "18960812-V",
          "18960814-V",
          "18960819-V",
          "18960901-V",
          "18960906-V",
          "18960911-V",
          "18961008-V"
        ],
        "galda": [
          "18960806-V",
          "18960808b-V",
          "18960811-V",
          "18960813-V",
          "18960818-V",
          "18960819-V",
          "18960820-V",
          "18960823-V",
          "18960827-V",
          "18960829-V",
          "18960830-V",
          "18960903-V",
          "18960908-V",
          "18960911-V",
          "18960916-V",
          "18960917-V",
          "18960920-V",
          "18960927-V",
          "18961004-V",
          "18961008-V",
          "18961009-V"
        ],
        "milo": [
          "18960806-V",
          "18960808b-V",
          "18960811-V",
          "18960812-V",
          "18960816-V",
          "18960818-V",
          "18960823-V",
          "18960825-V",
          "18960827-V",
          "18960830-V",
          "18960901-V",
          "18960902-V",
          "18960904-V",
          "18960906-V",
          "18960908-V",
          "18960912-V",
          "18960915-V",
          "18961004-V",
          "18961008-V",
          "18961014-V"
        ],
        "mivo": [
          "18960806-V",
          "18960830-V",
          "18960904-V",
          "18960917-V"
        ],
        "desvo": [
          "18960807-V",
          "18960815-V",
          "18960826-V",
          "18960830-V",
          "18960911-V"
        ],
        "erco": [
          "18960807-V",
          "18960813-V",
          "18960818-V",
          "18960827-V",
          "18960923-V",
          "18960927-V",
          "18961001-V"
        ],
        "erxo": [
          "18960807-V",
          "18960830-V",
          "18960910-V"
        ],
        "larmo": [
          "18960807-V",
          "18960811b-V",
          "18960901-V",
          "18960905-V",
          "18960908-V",
          "18960916-V",
          "18960918-V",
          "18960927-V",
          "18961008-V"
        ],
        "miro": [
          "18960807-V",
          "18960815-V",
          "18960902-V",
          "18960908-V",
          "18960918-V",
          "18960922-V",
          "18961014-V"
        ],
        "seul": [
          "18960807-V",
          "18960815-V"
        ],
        "erzo": [
          "18960808-V",
          "18960808b-V",
          "18960809-V"
        ],
        "fleso": [
          "18960808-V",
          "18960815-V"
        ],
        "larvo": [
          "18960808-V",
          "18960809-V",
          "18960811b-V",
          "18960814-V",
          "18960816-V",
          "18960821-V",
          "18960822-V",
          "18960823-V",
          "18960829-V",
          "18960830-V",
          "18960901-V",
          "18960904-V",
          "18960905-V",
          "18960909-V",
          "18960911-V",
          "18960917-V",
          "18960927-V",
          "18961009-V"
        ],
        "drizo": [
          "18960808b-V",
          "18960811b-V",
          "18960825-V",
          "18960902-V",
          "18960903-V",
          "18960912-V",
          "18960918-V",
          "18961008-V",
          "18961014-V"
        ],
        "frata": [
          "18960808b-V",
          "18960815-V",
          "18960819-V",
          "18960820-V",
          "18960821-V",
          "18960828-V",
          "18960829-V",
          "18960903-V",
          "18960906-V",
          "18960909-V",
          "18960913-V",
          "18960915-V",
          "18960917-V",
          "18960920-V",
          "18960926-V",
          "18960930-V",
          "18961003-V",
          "18961008-V",
          "18961009-V"
        ],
        "miso": [
          "18960808b-V",
          "18960903-V",
          "18960913-V",
          "18961001-V"
        ],
        "mito": [
          "18960808b-V",
          "18960815-V",
          "18960821-V",
          "18961003-V",
          "18961008-V"
        ],
        "frada": [
          "18960809-V",
          "18960813-V",
          "18960814-V",
          "18960819-V",
          "18960826-V",
          "18960828-V",
          "18960829-V"
        ],
        "frava": [
          "18960809-V",
          "18960822-V",
          "18960828-V",
          "18960901-V",
          "18960906-V",
          "18960913-V",
          "18960915-V",
          "18960927-V"
        ],
        "mixo": [
          "18960809-V",
          "18960813-V",
          "18960816-V",
          "18960821-V",
          "18960904-V",
          "18960912-V",
          "18961001-V",
          "18961003-V"
        ],
        "drilo": [
          "18960811-V",
          "18960812-V",
          "18960816-V",
          "18960822-V",
          "18960826-V",
          "18960910-V",
          "18960918-V"
        ],
        "driso": [
          "18960811-V",
          "18960811b-V",
          "18960816-V",
          "18960821-V",
          "18960826-V",
          "18960902-V",
          "18960918-V",
          "18960923-V",
          "18961008-V"
        ],
        "larco": [
          "18960811b-V",
          "18960827-V",
          "18961001-V",
          "18961003-V"
        ],
        "mizo": [
          "18960811b-V",
          "18960823-V",
          "18960904-V",
          "18960918-V"
        ],
        "fraga": [
          "18960812-V",
          "18960815-V"
        ],
        "frapa": [
          "18960812-V",
          "18960813-V",
          "18960821-V",
          "18960830-V",
          "18960910-V",
          "18960913-V",
          "18960918-V",
          "18960922-V",
          "18961003-V",
          "18961014-V",
          "18961015-A"
        ],
        "mijo": [
          "18960812-V",
          "18960814-V",
          "18960821-V",
          "18960826-V",
          "18960911-V",
          "18960916-V",
          "18961004-V",
          "18961009-V",
          "18961014-V"
        ],
        "nula": [
          "18960812-V",
          "18960819-V",
          "18960901-V",
          "18960912-V"
        ],
        "touj": [
          "18960812-V",
          "18960813-V",
          "18960908-V",
          "18960910-V",
          "18960916-V"
        ],
        "driko": [
          "18960813-V",
          "18960819-V",
          "18960822-V",
          "18960826-V",
          "18960909-V",
          "18960911-V",
          "18960912-V",
          "18960930-V",
          "18961001-V",
          "18961004-V"
        ],
        "larto": [
          "18960813-V",
          "18960828-V",
          "18960910-V"
        ],
        "mifo": [
          "18960813-V",
          "18960830-V",
          "18961003-V"
        ],
        "drixo": [
          "18960814-V",
          "18960825-V",
          "18960902-V",
          "18960911-V",
          "18960918-V",
          "18961009-V",
          "18961014-V"
        ],
        "larjo": [
          "18960814-V",
          "18960909-V",
          "18960911-V",
          "18960912-V",
          "18960913-V",
          "18961003-V",
          "18961014-V"
        ],
        "tout": [
          "18960814-V",
          "18960822-V",
          "18960927-V"
        ],
        "drido": [
          "18960816-V",
          "18960823-V",
          "18960901-V",
          "18960912-V",
          "18960916-V"
        ],
        "drimo": [
          "18960818-V",
          "18960908-V"
        ],
        "dripo": [
          "18960818-V",
          "18960904-V",
          "18960908-V",
          "18960912-V"
        ],
        "migo": [
          "18960818-V",
          "18960821-V",
          "18961014-V"
        ],
        "supp": [
          "18960818-V",
          "18960827-V"
        ],
        "esbo": [
          "18960820-V",
          "18960927-V",
          "18961001-V"
        ],
        "fraza": [
          "18960820-V",
          "18960823-V",
          "18960829-V",
          "18960905-V",
          "18960906-V",
          "18960911-V",
          "18960913-V"
        ],
        "drico": [
          "18960823-V",
          "18960830-V",
          "18960911-V",
          "18960913-V",
          "18960915-V"
        ],
        "frama": [
          "18960825-V",
          "18960909-V",
          "18961001-V"
        ],
        "nufa": [
          "18960825-V",
          "18960830-V",
          "18960904-V",
          "18960905-V",
          "18960906-V",
          "18960908-V"
        ],
        "mais": [
          "18960827-V",
          "18960909-V"
        ],
        "cabro": [
          "18960830-V",
          "18960911-V",
          "18961004-V"
        ],
        "dibro": [
          "18960902-V",
          "18960910-V"
        ],
        "nuda": [
          "18960902-V",
          "18961001-V",
          "18961014-V"
        ],
        "cacro": [
          "18960903-V",
          "18960904-V",
          "18960917-V",
          "18960927-V"
        ],
        "larxo": [
          "18960905-V",
          "18960908-V",
          "18960917-V"
        ],
        "nuba": [
          "18960909-V",
          "18960912-V",
          "18960913-V",
          "18961003-V",
          "18961014-V"
        ],
        "rufa": [
          "18960911-V",
          "18960912-V"
        ],
        "bivu": [
          "18960915-V",
          "18960920-V"
        ],
        "binu": [
          "18960916-V",
          "18960917-V"
        ],
        "maint": [
          "18960916-V",
          "18960922-V"
        ],
        "flego": [
          "18960918-V",
          "18960922-V",
          "18960923-V",
          "18960927-V"
        ],
        "fraja": [
          "18961001-V",
          "18961015-A"
        ],
        "cher": [
          "18961003-V",
          "18961015-A"
        ],
        "prie": [
          "18961003-V",
          "18961014-V"
        ]
      },
      "source_sha256": "3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8"
    },
    "p-c-1896.tsv": {
      "ads": 21,
      "repeated_short_types": 40,
      "witnesses": {
        "abat": [
          "18960624-P",
          "18960708-P",
          "18960714-P",
          "18960728-P"
        ],
        "guro": [
          "18960624-P",
          "18960702-P",
          "18960704-P",
          "18960714-P",
          "18960725-P"
        ],
        "guxo": [
          "18960624-P",
          "18960723-P",
          "18960729-P"
        ],
        "lemon": [
          "18960624-P",
          "18960709-P",
          "18960728-P"
        ],
        "retan": [
          "18960624-P",
          "18960707-Jean",
          "18960709-P",
          "18960728-P"
        ],
        "achat": [
          "18960625-P",
          "18960709-P",
          "18960723-P",
          "18960729-P"
        ],
        "cosio": [
          "18960625-P",
          "18960704-P",
          "18960707-Jean",
          "18960726-P",
          "18960729-P"
        ],
        "ibis": [
          "18960625-P",
          "18960627-P",
          "18960630-P",
          "18960704-P",
          "18960707-Jean",
          "18960719-P",
          "18960722-P",
          "18960726-P",
          "18960728-P"
        ],
        "agar": [
          "18960626-P",
          "18960723-P"
        ],
        "corno": [
          "18960626-P",
          "18960704-P",
          "18960708-P",
          "18960725-P",
          "18960726-P"
        ],
        "meil": [
          "18960626-P",
          "18960714-P"
        ],
        "acamo": [
          "18960627-P",
          "18960714-P",
          "18960719-P"
        ],
        "acaro": [
          "18960627-P",
          "18960709-P",
          "18960723-P"
        ],
        "doca": [
          "18960627-P",
          "18960729-P"
        ],
        "guto": [
          "18960627-P",
          "18960709-P",
          "18960726-P",
          "18960728-P"
        ],
        "merci": [
          "18960627-P",
          "18960707-Jean",
          "18960712-P",
          "18960714-P"
        ],
        "acapo": [
          "18960630-P",
          "18960712-P"
        ],
        "mais": [
          "18960630-P",
          "18960709-P",
          "18960714-P",
          "18960728-P"
        ],
        "abago": [
          "18960702-P",
          "18960704-P"
        ],
        "adivo": [
          "18960702-P",
          "18960723-P"
        ],
        "avar": [
          "18960702-P",
          "18960728-P"
        ],
        "balo": [
          "18960702-P",
          "18960704-P"
        ],
        "cobro": [
          "18960702-P",
          "18960719-P"
        ],
        "colmo": [
          "18960702-P",
          "18960725-P"
        ],
        "dora": [
          "18960702-P",
          "18960704-P"
        ],
        "epir": [
          "18960702-P",
          "18960704-P"
        ],
        "lamo": [
          "18960702-P",
          "18960722-P"
        ],
        "suis": [
          "18960702-P",
          "18960719-P"
        ],
        "abalo": [
          "18960704-P",
          "18960707-Jean",
          "18960708-P"
        ],
        "plus": [
          "18960707-Jean",
          "18960707-Jean"
        ],
        "avant": [
          "18960708-P",
          "18960712-P"
        ],
        "revan": [
          "18960708-P",
          "18960719-P",
          "18960729-P"
        ],
        "proj": [
          "18960712-P",
          "18960714-P"
        ],
        "reman": [
          "18960712-P",
          "18960714-P"
        ],
        "caron": [
          "18960714-P",
          "18960723-P",
          "18960726-P"
        ],
        "impl": [
          "18960714-P",
          "18960726-P"
        ],
        "souv": [
          "18960714-P",
          "18960723-P"
        ],
        "prob": [
          "18960722-P",
          "18960723-P"
        ],
        "voudr": [
          "18960723-P",
          "18960725-P"
        ],
        "caton": [
          "18960725-P",
          "18960726-P"
        ]
      },
      "source_sha256": "fdb4a1c3779ce113870b24cdec56d27a341e4e7fab8dff5dff46eb45e39316a7"
    }
  },
  "baravelli": {
    "MIG": {
      "ads": 123,
      "long_blocks": 99,
      "ads_with_long_blocks": 71,
      "witnesses": [
        [
          "18870529-MIG",
          "114511"
        ],
        [
          "18870601-MIG",
          "1115111"
        ],
        [
          "18870602-MIG",
          "11145111"
        ],
        [
          "18870615-MIG",
          "951111"
        ],
        [
          "18870622-MIG",
          "111111"
        ],
        [
          "18870623-MIG",
          "1115111"
        ],
        [
          "18870626-MIG",
          "11511"
        ],
        [
          "18870701-MIG",
          "1155111"
        ],
        [
          "18870702-MIG",
          "11151"
        ],
        [
          "18870708-MIG",
          "1155511"
        ],
        [
          "18870716-MIG",
          "11555"
        ],
        [
          "18870720-MIG",
          "31111"
        ],
        [
          "18870720-MIG",
          "59955"
        ],
        [
          "18870720-MIG",
          "11111"
        ],
        [
          "18870723-MIG",
          "31111"
        ],
        [
          "18870723-MIG",
          "99555"
        ],
        [
          "18870726-MIG",
          "11111551"
        ],
        [
          "18870728-MIG",
          "111111"
        ],
        [
          "18871010-MIG",
          "1111115551111"
        ],
        [
          "18871014-MIG",
          "111111555511111111"
        ],
        [
          "18871018-MIG",
          "11111"
        ],
        [
          "18871201-MIG",
          "11111"
        ],
        [
          "18871201-MIG",
          "1111155111"
        ],
        [
          "18871208-MIG",
          "111111"
        ],
        [
          "18871208-MIG",
          "111111111"
        ],
        [
          "18871215-MIG",
          "11111"
        ],
        [
          "18871215-MIG",
          "111111"
        ],
        [
          "18871222-MIG",
          "11555"
        ],
        [
          "18871222-MIG",
          "55111"
        ],
        [
          "18871229-MIG",
          "11111"
        ],
        [
          "18880105-MIG",
          "11111"
        ],
        [
          "18880105-MIG",
          "995555"
        ],
        [
          "18880105-MIG",
          "11111111111"
        ],
        [
          "18880118-MIG",
          "991111"
        ],
        [
          "18880118-MIG",
          "11155599911111"
        ],
        [
          "18880126-MIG",
          "111555"
        ],
        [
          "18880126-MIG",
          "11115511"
        ],
        [
          "18880202-MIG",
          "555111"
        ],
        [
          "18880314-MIG",
          "311111555111"
        ],
        [
          "18880314-MIG",
          "11111"
        ],
        [
          "18880329-MIG",
          "111111111"
        ],
        [
          "18880405-MIG",
          "11111"
        ],
        [
          "18880405-MIG",
          "999999"
        ],
        [
          "18880405-MIG",
          "111111"
        ],
        [
          "18880604-MIG",
          "111155"
        ],
        [
          "18880604-MIG",
          "551111"
        ],
        [
          "18880617-MIG",
          "11155"
        ],
        [
          "18880617-MIG",
          "111111"
        ],
        [
          "18880623-MIG",
          "11111555"
        ],
        [
          "18880623-MIG",
          "5551111"
        ],
        [
          "18880707-MIG",
          "3111555"
        ],
        [
          "18880707-MIG",
          "55111"
        ],
        [
          "18880904-MIG",
          "111191"
        ],
        [
          "18880911-MIG",
          "111991"
        ],
        [
          "18880919-MIG",
          "11119911111"
        ],
        [
          "18881110-MIG",
          "111111"
        ],
        [
          "18881110-MIG",
          "11111"
        ],
        [
          "18881120-MIG",
          "111111"
        ],
        [
          "18881126-MIG",
          "11111"
        ],
        [
          "18881130-MIG",
          "11111"
        ],
        [
          "18890111-MIG",
          "551111"
        ],
        [
          "18890123-MIG",
          "11111"
        ],
        [
          "18890210-MIG",
          "11111"
        ],
        [
          "18890210-MIG",
          "551111"
        ],
        [
          "18890214-MIG",
          "111551"
        ],
        [
          "18890220-MIG",
          "11111"
        ],
        [
          "18890222a-MIG",
          "111511"
        ],
        [
          "18890302-MIG",
          "15111"
        ],
        [
          "18890307-MIG",
          "11511"
        ],
        [
          "18890309-MIG",
          "551111991111"
        ],
        [
          "18890317-MIG",
          "115511"
        ],
        [
          "18890317-MIG",
          "111151111"
        ],
        [
          "18890321-MIG",
          "1115111"
        ],
        [
          "18890323-MIG",
          "5511111"
        ],
        [
          "18890330-MIG",
          "111559"
        ],
        [
          "18890405a-MIG",
          "115191"
        ],
        [
          "18890405a-MIG",
          "11951"
        ],
        [
          "18890405b-MIG",
          "15911"
        ],
        [
          "18890411-MIG",
          "1151911"
        ],
        [
          "18890412-MIG",
          "1155991"
        ],
        [
          "18890414-MIG",
          "1155999"
        ],
        [
          "18890418-MIG",
          "155999991111"
        ],
        [
          "18890425-MIG",
          "11511"
        ],
        [
          "18890425-MIG",
          "911111"
        ],
        [
          "18890427b-MIG",
          "111111"
        ],
        [
          "18890619-MIG",
          "11111111"
        ],
        [
          "18890622-MIG",
          "111155"
        ],
        [
          "18890623b-MIG",
          "111111"
        ],
        [
          "18890627-MIG",
          "115511"
        ],
        [
          "18890627-MIG",
          "11991"
        ],
        [
          "18890706-MIG",
          "11591"
        ],
        [
          "18890706-MIG",
          "11911"
        ],
        [
          "18890706-MIG",
          "1191511"
        ],
        [
          "18890706b-MIG",
          "113499"
        ],
        [
          "18890707-MIG",
          "111155599111"
        ],
        [
          "18890723-MIG",
          "11111"
        ],
        [
          "18890723-MIG",
          "99999"
        ],
        [
          "18890723-MIG",
          "11111"
        ],
        [
          "18890807-MIG",
          "11599111"
        ]
      ]
    },
    "BMA": {
      "ads": 24,
      "long_blocks": 21,
      "ads_with_long_blocks": 14,
      "witnesses": [
        [
          "18891211-BMA",
          "11155"
        ],
        [
          "18891225-BMA",
          "111551"
        ],
        [
          "18900102-BMA",
          "3111155"
        ],
        [
          "18900102-BMA",
          "555111"
        ],
        [
          "18900109-BMA",
          "711551111555111"
        ],
        [
          "18900116-BMA",
          "111155"
        ],
        [
          "18900116-BMA",
          "111111"
        ],
        [
          "18900129-BMA",
          "311115"
        ],
        [
          "18900129-BMA",
          "5551111"
        ],
        [
          "18900205-BMA",
          "3111155"
        ],
        [
          "18900220-BMA",
          "5511111"
        ],
        [
          "18900305-BMA",
          "55111111"
        ],
        [
          "18900312-BMA",
          "11111"
        ],
        [
          "18900312-BMA",
          "111111"
        ],
        [
          "18900319-BMA",
          "99999"
        ],
        [
          "18900319-BMA",
          "111111111"
        ],
        [
          "18900326-BMA",
          "11111"
        ],
        [
          "18900326-BMA",
          "99999"
        ],
        [
          "18900326-BMA",
          "1111111111"
        ],
        [
          "18900402-BMA",
          "11199111"
        ],
        [
          "18900507-BMA",
          "99999"
        ]
      ]
    }
  },
  "m1": {
    "source_sha256": "288c1006a65cbe03fe0363e8d7c3673927a26a6d19fbe4afb0c28b3e3d3b2e05",
    "ads": 69,
    "direct_alphanumeric_examples": [
      "G2",
      "M2",
      "N8"
    ],
    "limitation": "no direct all-numeric Baravelli cell; adaptation is not excluded",
    "alphabet_start_0": {
      "G2": 62,
      "entry": "j",
      "designation_contexts": [
        [
          "18890911-M9",
          "M 9, touj. près de G2 pense et vis, Lux n6, n8, M1."
        ],
        [
          "18890913-M9",
          "M9 4e mess. vis trist. seul. att. G2 av. impa. aaa. adncb. garde nous, ta pens. me sout. Lux. n8, M1."
        ],
        [
          "18891108-M9",
          "M9 adncb o4, g5 à l’idée que gar, que de nouv. m8, déjà m2, être g6, te dire que b3 que d6 et mer que lor n8 pl. q. j. moc 26 N, aaa gar, av. D et G2, Lux M1."
        ]
      ],
      "source_sha256": "d473513f25090c5e7c3fd8ee42d6b5433b88059aaed44a25e9d195b95e2fdfc1",
      "limitation": "bare cluster incompatible with literal designation; initials/fragment encoding not excluded"
    },
    "alphabet_start_1": {
      "G2": 72,
      "entry": "pl",
      "designation_contexts": [
        [
          "18890911-M9",
          "M 9, touj. près de G2 pense et vis, Lux n6, n8, M1."
        ],
        [
          "18890913-M9",
          "M9 4e mess. vis trist. seul. att. G2 av. impa. aaa. adncb. garde nous, ta pens. me sout. Lux. n8, M1."
        ],
        [
          "18891108-M9",
          "M9 adncb o4, g5 à l’idée que gar, que de nouv. m8, déjà m2, être g6, te dire que b3 que d6 et mer que lor n8 pl. q. j. moc 26 N, aaa gar, av. D et G2, Lux M1."
        ]
      ],
      "source_sha256": "d473513f25090c5e7c3fd8ee42d6b5433b88059aaed44a25e9d195b95e2fdfc1",
      "limitation": "bare cluster incompatible with literal designation; initials/fragment encoding not excluded"
    }
  },
  "landais_control": {
    "source_sha256": "628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf",
    "distinct_display_labels": 1345,
    "repeated_exact_display_labels": 0,
    "limitation": "partial headword labels, not semantic uniqueness or exhaustive homophone count"
  },
  "brunswik_positive_controls": [
    {
      "ads": [
        "18791018-12",
        "18790225-49"
      ],
      "printed": "0759 / 759",
      "entry": "0459",
      "word": "aimer",
      "page": 11,
      "source_sha256": "85034dea32afa667a7bf1b636ae77d230083bb851880af77d465b3b05c008be7"
    },
    {
      "ads": [
        "18800606-34"
      ],
      "printed": "5594",
      "entry": "5294",
      "word": "lundi",
      "page": 59,
      "source_sha256": "b6e22b2622077fd92e7b48051d967f37617f00c5ccc21f2eca98e7bb1b92949d"
    }
  ],
  "brunswik_range": {
    "-300": {
      "occurrences": 172,
      "out_of_range": [
        [
          "18930512-R",
          "0251",
          -49
        ],
        [
          "18930512-R",
          "0261",
          -39
        ],
        [
          "18930513-R",
          "0241",
          -59
        ],
        [
          "18930514-R",
          "0124",
          -176
        ],
        [
          "18930514-R",
          "0152",
          -148
        ],
        [
          "18930514-R",
          "0174",
          -126
        ]
      ],
      "limitation": "ordinary integer addition only, not modular wrap; excludes concatenations"
    },
    "0": {
      "occurrences": 172,
      "out_of_range": [],
      "limitation": "ordinary integer addition only, not modular wrap; excludes concatenations"
    },
    "300": {
      "occurrences": 172,
      "out_of_range": [
        [
          "18930511-R",
          "9755",
          10055
        ],
        [
          "18930511-R",
          "9797",
          10097
        ],
        [
          "18930513-R",
          "9755",
          10055
        ],
        [
          "18930514-R",
          "9766",
          10066
        ]
      ],
      "limitation": "ordinary integer addition only, not modular wrap; excludes concatenations"
    }
  },
  "sources": {
    "corpus": {
      "groupes-quatre-chiffres.tsv": "ca1832d509f33be7e8db4cccab3078bd1f3e47f6b87ce78d0dc753ab1e01c8e1",
      "livre-1892-1893.tsv": "5e07850636468da26379bc3e56e657846e724f27bd3ac100bfe1e0ae77541cbd",
      "5225-444-transcriptions.tsv": "07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a",
      "77-90-transcriptions.tsv": "910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68",
      "mig-1887-transcriptions.tsv": "8ddbb149062317d0a2674a1432ef4282b70e9cb748bf1a05e274a461a5db12e3",
      "mig-1888-transcriptions.tsv": "ffe977e03d0f8015dd0b7ee939c56530d8933609570c6bd724da39118b9f9e07",
      "mig-1889-transcriptions.tsv": "5dca561ae6b4161374f465352cdc92a8635a363486cff7491006dca6f0b2b55d",
      "bma-transcriptions.tsv": "c4522777a12a17addde1abf8cfae818dedfe57eeadd1ca3dbb7ca2d1833b484f"
    },
    "coste_rules": "https://jmcvey.net/cable/coste_code_telegraphique_1888_p617-18_700w433h.jpg",
    "baravelli_description": "https://affaire-dreyfus.com/wp-content/uploads/2014/07/1904_ENQUETE__CC_VOL_-2.pdf#page=525"
  }
}
````

## `experiments/mix16_brunswik/manifest.tsv`

````text
edition	page	lecteur	source_image	fichier	sha256
Brunswik	19	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA19	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA19&img=1&zoom=3&sig=ACfU3U1gr6moT8I7h1B9B6HOsoqg2-3PxA	Brunswik-19.png	d2c042b029a548ec8124abc38fd74c740194d18026cadc9a214f4a2d1ad2cd75
Brunswik	22	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA22	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA22&img=1&zoom=3&sig=ACfU3U3xprlikk2fw06Ductloy79lkIbRA	Brunswik-22.png	d99b4b112dae3d6b6beb71ff6d9057118a4d3a7d2a5c8a47794338df7148b6b9
Brunswik	25	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA25	local:experiments/book11_brunswik_focus/Brunswik-25.png	Brunswik-25.png	be5b1734ff9398ff3e63ba02f5e2362e63db450a5ed9dde0f316fb8abc2635a6
Brunswik	38	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA38	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA38&img=1&zoom=3&sig=ACfU3U3FCVN3G7Z0VqWFF-r3c-N2wcoItQ	Brunswik-38.png	d2955e045ca60c32d1a0c84d0d8de1889605b0e89b1894a8e107fdf2ca945208
Brunswik	41	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA41	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA41&img=1&zoom=3&sig=ACfU3U0Bkfk_DzpQF7dxah0_-25T5gCXiA	Brunswik-41.png	ceeee98cb31329394d1306e6acb177a82e83124b91000250434ea56e2c21d4ca
Brunswik	44	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA44	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA44&img=1&zoom=3&sig=ACfU3U0TbQblIjVXeTx8gHHJiqrfagHMjQ	Brunswik-44.png	f4985b3f1cc7d0f0167fc61f31b4ac34f37987c18a7eb359c77715df7f5270b8
Brunswik	59	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA59	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA59&img=1&zoom=3&sig=ACfU3U29LOnnfq2yJR_dmM_5hQ-NhtRrlQ	Brunswik-59.png	b6e22b2622077fd92e7b48051d967f37617f00c5ccc21f2eca98e7bb1b92949d
Brunswik	61	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA61	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA61&img=1&zoom=3&sig=ACfU3U1s47ZTvINcaUNDPfCfb3sNVl4vug	Brunswik-61.png	6fd3b6d5d7b82bc33784b2656cc7dc0985989755496550e535f47eb5358224e4
Brunswik	62	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA62	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA62&img=1&zoom=3&sig=ACfU3U1JmUKwa279uLePmK6GOWOCg-jifw	Brunswik-62.png	ce7583a72ce216cb7ba0a95ac61a40f173b44dce74742497c34ce7c627a1696a
Brunswik	64	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA64	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA64&img=1&zoom=3&sig=ACfU3U35976fpq130dApF3fn8VZ2RJMEoA	Brunswik-64.png	388eab39133ffa3f5104bb2d019b1c7c5099ecac042f470d3d6a104052137d93
Brunswik	65	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA65	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA65&img=1&zoom=3&sig=ACfU3U0_Q8hqWi5Sa2UKKJTPtt5srX7X7A	Brunswik-65.png	7ca06e707a5906394fe2a3b3e8a76f8dc6239fc56797fb9588aeca84abee1640
Brunswik	67	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA67	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA67&img=1&zoom=3&sig=ACfU3U1pqrsJYWsTKKnC422_xrxGU5LZag	Brunswik-67.png	c1af6e93ea1111f1fcfe07f33b11e6e56af4048f4390ac7dff726807a4f6b7cb
Brunswik	93	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA93	local:experiments/book11_brunswik_focus/Brunswik-93.png	Brunswik-93.png	d0767a46620386daa78629c18dd943cf8e19ae7f9af94126f3afa595a9066a8a
Brunswik	96	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA96	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA96&img=1&zoom=3&sig=ACfU3U2jMi0334jvsAQz_rdFMd3YJ8CdXg	Brunswik-96.png	a7d67c48f445a51155240cbce8de4c29c26b524ee152f223097e1d2d4ee7cfa7
Brunswik	99	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA99	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA99&img=1&zoom=3&sig=ACfU3U1W6nrZYcTwDn4ECblKd_rS_KqtKA	Brunswik-99.png	87d6317e9573575f7bd19d0bea76bb60fc46e59f2c4e801b42c90c963152cdcd
````

## `experiments/mix16_brunswik/manifest_extra.tsv`

````text
edition	page	lecteur	source_image	fichier	sha256
Brunswik	97	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA97	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA97&img=1&zoom=3&sig=ACfU3U3QELuANsmGDVWNerWifHz2Vp4iOg	Brunswik-97.png	a2559a99dc3a0a4b12eb0d1b89e1f64bbb467f22ee5ba6e6c5ac29596af2d55b
Brunswik	98	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA98	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA98&img=1&zoom=3&sig=ACfU3U38y4r3iG75-bN-4_F3MOFfHRQhKg	Brunswik-98.png	56f701e985348e15276e504964ed54c1cf7ecd8540fe656d35867a18b3e63ae6
Brunswik	100	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA100	local:experiments/book11_brunswik/Brunswik-100.png	Brunswik-100.png	c0bc1db5c646fd581f6fe69d6308471352ee62abd7cc1c56ab6d8ef75263681d
Brunswik	101	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA101	local:experiments/book11_brunswik_rules/Brunswik-101.png	Brunswik-101.png	64ad8f8a896e1d8dbfc07a1f3c3fb1678278a697bec3cf03e2491c113505635c
Brunswik	102	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA102	local:experiments/book11_brunswik_rules/Brunswik-102.png	Brunswik-102.png	949baa712ee2550c33b0d5b7cdc68b7b8c6f264abf14ac723300a1870ab0c3b2
````

## `experiments/mix16_coste/manifest.json`

````json
[
  {
    "url": "https://jmcvey.net/cable/coste_code_telegraphique_1888_p617-18_700w433h.jpg",
    "error": "HTTP Error 403: Forbidden"
  },
  {
    "url": "https://jmcvey.net/cable/coste_code_telegraphique_1888_p221-2_700w541h.jpg",
    "error": "HTTP Error 403: Forbidden"
  },
  {
    "url": "https://jmcvey.net/cable/coste_code_telegraphique_1888_p500-1_700w501h.jpg",
    "error": "HTTP Error 403: Forbidden"
  }
]
````
