# Campagne 018 — tables Bazeries originales et revue NUM1900

Base distante vérifiée : 1b1d287d3f881a60c227bc8e74cc18088a7d0b27. MIX18 réservé à ChatGPT ; KEY15-BOOK et NUM1900-MATIN demeurent réservés à Codex. Aucun fichier du corpus ou du catalogue modifié. Les résultats Codex sont attribués, non réinventés. Les travaux 017 et la table Landais de 1345 coordonnées restent intacts.

## 1. Substitution numérique portugaise (découverte Codex, revue ChatGPT)

Rapport original : reports/codex-numbers-1900.md, manifeste experiments/codex_numbers_1900/manifest.sha256 vérifié intégralement. Deux annonces non déchiffrées chez Müller, 25 juin et 15 juillet 1900. Les deux JPEG ont été relus indépendamment : la transcription de juillet concorde ; le premier signe de juin semble un 7 endommagé, alternative OCR 1 conservée. Le rapprochement OCR BnF fourni par Codex situe le premier encart le 25 juin (bpt6k285182h f6), non le 26, et le second le 15 juillet (bpt6k2852022 f6).

La clé de juin (1 C, 2 N, 4 I, 5 M, 6 U, 7 A, 8 O, 9 E, 10 R, 13 S, 17 T) est bijective sur les valeurs observées. Les jointures E NCONTREI et EST OU donnent ENCONTREI ESTOU IMMENSAMENTE TRISTE. Le groupe initial A?A ou C?A demeure ouvert. En juillet, la clé de juin seule donne ?EIA CARTA AMAN?A NO MATIN sur 20/22 positions. Les mots complets CARTA, NO, MATIN ne sont pas utilisés pour estimer la clé.

Revue lexicale indépendante : trois romans ELTeC-por v2.0.0, premières éditions 1848 (Herculano), 1868 (Dinis), 1875 (Queirós). 428436 jetons, 32777 formes normalisées. Un quatrième fichier de 1908 a été téléchargé mais exclu du calcul. Les URL et empreintes des XML sont dans experiments/mix18_portuguese/eltec_manifest.json. Gutenberg a répondu 503, non utilisé. Recherche exhaustive par motif de répétition et bijection dans les quatre mots de juin, avec seulement les deux jointures déclarées : 3, 1522, 0 et 118 candidats, donc aucune solution stricte. Une sensibilité autorisant une consonne redoublée supplémentaire ne remplit pas le motif de douze lettres non plus. Le lexique de trois romans est incomplet. L'orthographe IMMENSAMENTE est attestée par des textes historiques : Teófilo Braga, Contos Tradicionaes do Povo Portuguez (1882), Advertencia Preliminar, transcription https://pt.wikisource.org/wiki/Contos_Tradicionaes_do_Povo_Portuguez/Advertencia_Preliminar ; A Familia 1890, OCR (image refusée), https://hemeroteca-pdf.bn.gov.br/379034/per379034_1890_00058.pdf. En fixant ce seul mot déjà proposé par Codex, le solveur trouve exactement une solution compatible pour les trois autres mots dans le lexique, et reconstruit les onze valeurs ci-dessus. Il transfère la clé à juillet sans réajustement. Revue rétrospective, non découverte aveugle ; les jointures et l'ancre documentaire sont des hypothèses explicites.

Le lexique donne FEIA, LEIA, PEIA, VEIA pour ?EIA, et AMANHA seul pour AMAN?A. LEIA CARTA est un impératif portugais naturel, sans correction I/J : 23=L est une alternative sérieuse à 23=V (VEIA, édité VE[J]A par Codex). Les deux variantes rechiffrent également le texte ; le rechiffrement n'est pas une preuve du choix. 21=H est fortement soutenu sous ce modèle mais non transféré à un autre témoin. ALA/AZA ou CHA/CLA sont compatibles pour le groupe initial de juin, sans choix justifié. Les trois romans attestent CARTA (84,20,39 occurrences) et NO (713,780,763) ; MATIN n'y figure pas, attendu si titre de presse français. Un contrôle de 20000 permutations de la clé de onze lettres donne 10951 scores 0, 8937 scores 1, 111 scores 2 et 1 score 3, score réel 2 (mots complets appartenant au lexique). Ce contrôle conditionnel est un diagnostic rétrospectif, pas une p-valeur inférentielle. Deux dates distinctes de la même correspondance, pas deux correspondants indépendants démontrés.

Prédiction externe : si la lecture « Leia carta amanhã no Matin » est correcte, chercher dans Le Matin du 16 juillet 1900, n°5986. NUM1900-MATIN appartient à Codex ; pas de téléchargement concurrent du ZIP de près de 2 Go. Crible nouveau du Figaro complet, mai–septembre 1900 : 153 fascicules, 918 pages. Six motifs exacts sous la clé de juin, séparateurs OCR élargis ; seuil fixé de deux ancres distinctes dans 140 caractères ou IMMENSAMENTE seul. Deux pages avec ancres, les deux dates connues. Juin : ENCONTREI, ESTOU, TRISTE, juillet : MATIN seulement (le contrôle à deux ancres manque). Aucun candidat supplémentaire au seuil. Sensibilité limitée par l'OCR. Le crible précédent de Codex sur 1253 fragments n'est pas répété. Aucun troisième témoin établi.

Conclusion : nouvelle clé partielle réutilisable sur deux encarts, revue indépendante favorable. Les lettres 15,21,23 et la lecture initiale restent à résoudre ; ne pas promouvoir les deux lectures intégrales en confirmations. Catalogue de référence inchangé : 295.

## 2. Bazeries 1893 : sources originales et mécanisme de changement

Les volumes originaux sont enfin obtenus par pages : https://books.google.fr/books?id=l3MxAQAAMAAJ (table nº1) et https://books.google.fr/books?id=i3MxAQAAMAAJ (table nº2). Les deux pages de titre PP5 attestent Paris, A. Hermann, 1893. 18 scans numérotés et 6 vues préliminaires téléchargés et vérifiés par empreinte. Les deux tentatives PA100 n'ont pas fourni de fichier ; la page 00 est PP6 dans les deux volumes. Échantillon, non numérisation exhaustive. Ne pas traiter les volumes comme deux éditions identiques. La page 00 de la table nº2 contient les commandes 09–15 : retour à l'ordinaire, passage au réservé ou spécial, changement de table nº1 ou nº3, début et fin d'un nombre en clair. Les pages comportent 100 rangs et trois emplacements de numéros conventionnels ; la table nº1 p00 commence par A. Cette différence est matérielle et ne dépend pas d'une hypothèse sur le Figaro.

Test d'un transfert direct des cinq affixes des 14/15 mai 1893 : 5594 donne « lettre particulière, s. » ou « lendemain » ; 8972 donne « supplanter » ; 5704 donne « lucr. atif, e. » ou « LORRAIN, E. » ; 3433 et 1584 donnent des entrées à flexions multiples (ne pas les réduire à un radical arbitraire). Les deux m' suivis d'un groupe ne sont pas compatibles avec les lectures directes ordinaires. Même en autorisant une permutation libre des dizaines de rang, sous hypothèse page 55 fixe et unité 4 inchangée, les dix entrées de chacun des volumes commencent par une consonne autre que h. Cela exclut cette adaptation bornée pour m'5594, pas une permutation libre des pages ni une case privée ni un fragment non littéral. Les annonces de 1888–1889 précèdent l'édition étudiée.

Comparaison de rang entre les deux tables, avec six libellés communs de la page 55 en calibration : écarts modulo 100 de 23 (1), 24 (4), 26 (1). L'écart modal 24, gelé, ne prédit que 4/12 correspondants sur les pages 57,34,89,99. Les pages 34,89,99 observées montrent des rangs identiques pour les six entrées testées. Modèle uniforme réfuté ; comparaison rétrospective de libellés sélectionnés, non estimation statistique générale. Le comparateur conserve les rangs réels.

Contrainte de capacité, modèle une page conventionnelle à deux chiffres par groupe : 247 pages distinctes dans nº1 (416/574 occurrences hors 00–99), 78 dans 1879 (84/95 hors), 148 dans 1886 (171/223 hors), 77 dans les sept annonces quatre chiffres (0/172 hors). Les deux familles dépassant 100 étiquettes ne peuvent être expliquées par une bijection de pages vers une seule table, sous cette projection. La famille 1879 échoue à la représentation directe mais pas à la seule cardinalité. Plusieurs tables, sous-clés, autres découpages et indices plus longs ne sont pas exclus. Les chiffres accolés ne sont pas découpés arbitrairement.

Commande p00/14–15 : test conditionnel de deux groupes XX14 puis XX15 sous simple permutation des pages et rangs inchangés, calibrage sur 11–13 mai, contrôle 14–15 mai. Aucun couple complet, ni dans les 89 contrôles adjacents de même décennie. Aucune puissance discriminante ; ne pas présenter cette absence comme une réfutation. Les commandes peuvent ne pas être utilisées, les groupes accolés peuvent masquer des occurrences, les unités peuvent être transformées. Les sorties détaillées sont dans experiments/chatgpt_mix18_bazeries.json.

## 3. Autres pistes et auxiliaires

Mailhol : aucune table nouvelle accessible dans cette passe. 13001 unités / 544 pages donnent seulement une moyenne minimale approximative de 23,9 unités par page, pas un rang maximal ; le chiffre secondaire englobe des mots et phrases, et toutes les pages ne sont pas forcément des tables. Les notices Morieu/Noizette, l'exemplaire Crait + Müller et les travaux Codex sont conservés sans duplication. Pas de contact externe. Coste, Deltheil, AIM, V/BODI, MIG/BMA, M1 : aucun témoin nouveau discriminant ; tests négatifs précédents non répétés. Réserver les prochains essais à des tables originales ou témoins distincts. Bazeries est une avancée documentaire, non une nouvelle clé du Figaro.

Auxiliaires : Background chats désactivé via l'interface et confirmé dans config.json sans redémarrage. Test unique worker-4, invitation 13:24:45 UTC, échec terminal 13:28:08 UTC, « the page picked up its task, then reported nothing more ». Aucun résultat, second non lancé. Extension 2.1.55 connectée au pont à 13:27:46, pendant le test ; le chat principal recevait ses propres messages. Le dépôt local CoS fbfe422a contient déjà la correction #2300 et la fenêtre de retry redeem de 120 s (#882). Profil Chromium Default référence l'extension non empaquetée /root/chat-on-steroids/extension. Modèle auxiliaire par défaut non imposé, pas de sélection confirmée. Impossible d'attribuer l'échec à une cause précise (réponse de handshake, état de la page, sélection, ressources). Chromium possédait encore une fenêtre masquée et une fenêtre visible ; désactiver le réglage ne supprime pas nécessairement les fenêtres existantes. Mémoire observée ~3 Gio disponibles et 5,2–7 Gio swap utilisés ; température non accessible. Aucun arrêt de Codex, pas de nouveau test identique, pas de modification de code CoS. Intervention proposée après sauvegarde : dans Chromium chrome://extensions, vérifier l'extension chargée, recharger seulement l'extension si nécessaire, vérifier qu'un nouveau chat normal s'ouvre, que le modèle est disponible et que le composeur est utilisable, garder la fenêtre visible. La reconnexion du chat principal doit être confirmée avant un nouveau test unique. Pas de garantie de réparation.

## 4. Fichiers et reprise

Scripts chatgpt_mix18_portuguese.py, chatgpt_mix18_bazeries.py, chatgpt_mix18_ocr1900.py et leurs JSON ; manifests Bazeries et ELTeC dans les sous-dossiers. Les images et XML restent locaux. La validation indépendante de la clé partielle NUM1900 est le résultat principal ; aucun ajout au catalogue. Préserver les tâches Codex, qui a signalé un quota proche de l'épuisement. Reprendre Le Matin sur témoin lisible, résoudre 23 et 15 avec de nouveaux encarts, puis tenter les tables Bazeries à permutations contraintes seulement avec une ancre fiable. Pas de nouveau test lourd concurrent.

## `reports/codex-numbers-1900.md`

````text
# Deux annonces chiffrées en portugais en 1900

## Résultat transmis pour revue

Les deux annonces figurent sans texte clair dans la liste Müller. Les fac-similés de travail donnent une substitution numérique commune. Le texte de juin fournit 11 correspondances, dont 10 se retrouvent dans 20 des 22 positions de juillet. Les deux autres positions de juillet ont chacune une proposition contextuelle. Le premier groupe de juin reste ouvert.

| Annonce | Lecture littérale | Lecture éditée ou proposée |
| --- | --- | --- |
| 25 juin, `19000625-2` | `A?A E NCONTREI EST OU IMMENSAMENTE TRISTE` | « […] Encontrei. Estou immensamente triste. » |
| 15 juillet, `19000715` | `?EIA CARTA AMAN?A NO MATIN` avec la seule clé de juin. `VEIA CARTA AMANHA NO MATIN` avec les deux nouvelles valeurs proposées. | « Ve[j]a carta amanhã no Matin. » |

Juin signifie « J’ai trouvé. Je suis immensément triste. » La lecture proposée de juillet signifie « Regardez la lettre demain dans *Le Matin*. » Cette interprétation du titre de presse prédit un témoin potentiel le 16 juillet. L’orthographe `immensamente` avec deux M est attestée en portugais d’époque, par exemple dans l’OCR de la [Hemeroteca Digital Brasileira en 1905](https://hemeroteca-pdf.bn.gov.br/116300/per116300_1905_00150.pdf).

Le 15 juillet, le 4 donne littéralement I en appliquant la valeur établie le 25 juin. L’interprétation en J dans le premier mot est éditoriale. La table compatible avec l’impression est bijective sur les valeurs retenues. Une règle générale I/J demanderait un autre témoin. Juillet est une forte lecture proposée pour revue, juin une lecture partielle. Aucun fichier du catalogue n’a été modifié.

## Transcription et date

Première image, signature visible `2,` à gauche de deux lignes. La ponctuation ci-dessous suit les séparations utiles à la reproduction.

```text
2,    7,15,7  9.  2,1,8,2,17,10,9,4  9,13,17.  8,6
      4,5,5,9,2,13,7,5,9,2,17,9  17,10,4,13,17,9.
```

Le premier signe endommagé ressemble au deuxième 7 dans l’agrandissement `experiments/codex_numbers_1900/19000625-first-crop.png`. L’OCR BnF propose 1, ce qui donnerait `C?A` au lieu de `A?A`. La valeur 15 est absente ailleurs dans les deux annonces. La date du 26 juin affichée sur la page Müller et reprise par le rapprochement automatique de l’audit doit être signalée pour correction. La suite distinctive est dans la rubrique « Correspondance personnelle », à la vue 6 de l’OCR BnF du 25 juin, numéro 176. Son occurrence complète a été recherchée dans les OCR des 25 et 26. Le fichier image garde son nom. [Fac-similé Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000625-2.jpg), [fascicule du 25 juin](https://gallica.bnf.fr/ark:/12148/bpt6k285182h/f6), [fascicule du 26 juin](https://gallica.bnf.fr/ark:/12148/bpt6k285183w), [source du jeu OCR](https://api.bnf.fr/fr/texte-des-documents-de-presse-du-projet-europeana-newspapers-xixe-xxe-siecles).

```text
23,9,4,7   1,7,10,17,7   7,5,7,2,21,7   2,8   5,7,17,4,2.
```

La suite figure aussi à la vue 6 de l’OCR BnF du 15 juillet, numéro 196, avec le dernier 7 du deuxième groupe illisible dans l’OCR et lisible sur le fragment. [Fac-similé Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000715.jpg), [fascicule du 15 juillet](https://gallica.bnf.fr/ark:/12148/bpt6k2852022/f6).

## Origine des valeurs et contrôle indépendant de la calibration

Le motif de `17,10,4,13,17,9` suggère `TRISTE`. Dans la suite de douze chiffres juste avant, cette hypothèse donne `I??E?S??E?TE`. La répétition des chiffres aux positions des deux M et l’alternance des E orientent vers `IMMENSAMENTE`. Ces deux mots établissent huit valeurs distinctes et dix-huit positions. La première ligne devient alors `A?A E N??NTREI EST ??`. Les trois valeurs supplémentaires proviennent de `ENCONTREI ESTOU` avec la segmentation éditée.

| Chiffre | 1 | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 13 | 15 | 17 | 21 | 23 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettre | C | N | I | M | U | A | O | E | R | S | ? | T | H (prop.) | V (prop.) |

L’application de la clé de juin au témoin du 15 juillet livre `?EIA CARTA AMAN?A NO MATIN` sur 20 positions sur 22. Le H proposé correspond à `AMANHA`, le V proposé à `VEIA`, lu éditorialement `VEJA`. Chacun n’est observé qu’une fois dans ce lot. Le script rechiffre les 32 positions lues en juin et les 22 de la proposition de juillet, sans forcer le premier groupe de juin.

Sur les 1 253 lignes d’OCR d’annonces, un crible limité aux suites d’au moins six petits entiers séparés par virgule, point, deux-points ou point-virgule trouve 57 suites restantes, dont une complètement couverte par la table. Les chaînes littérales `ENCONTREI`, `ESTOU`, `IMMENSAMENTE`, `TRISTE`, `AMANHA` et `NOMATIN` ne donnent aucun autre résultat. Ce crible exclut les suites mal lues ou séparées par des espaces seuls. La couverture de la clé reste partielle.

## Reproduction

Depuis `Figaro_collab`, sur l’appareil disposant de l’archive OCR du Figaro.

```sh
python experiments/codex_numbers_1900.py | cmp - experiments/codex_numbers_1900/result.json
sha256sum -c experiments/codex_numbers_1900/manifest.sha256
```

Le script contrôle les empreintes des deux JPEG, les trois membres JSON d’OCR, les alignements et le rechiffrement. Les empreintes des entrées et le résultat intégral du crible sont dans le JSON. Les seules vues matériellement relues sont les fragments Müller. La référence et la page des fascicules complets proviennent de l'OCR BnF.

## Passation

Priorité à la lecture de la « Correspondance personnelle » du *Matin*, n° 5986, du lundi 16 juillet 1900, puis aux jours voisins si nécessaire. La publication ce jour-là d’une fantaisie de Gaston Leroux fournit une référence de numéro, sans lien démontré avec l’annonce. L’accès Gallica par date a répondu HTTP 403. Le serveur de transfert BnF a répondu HTTP 200 sans honorer Range et indiqué un ZIP de 1 926 452 445 octets. Le flux a été fermé sans téléchargement de l’archive. Privilégier l’extraction d’un fascicule ou une autre source disponible pour ménager le téléphone. [Index BnF du Matin](https://gallica.bnf.fr/ark:/12148/cb328123058/date), [date du 16 juillet](https://gallica.bnf.fr/ark:/12148/cb328123058/date19000716), [fiche Audiocité du texte de Leroux](https://www.audiocite.net/recherche.php?livre-audio-gratuit=Leroux).

Sur KEY15-BOOK, parallèle documentaire seulement. Le catalogue du National Cryptologic Museum signale `ABC` de Viaris sous V53, daté 1897. Le guide Friedman répertorie un exemplaire Paris, Imprimerie nationale, 1898 au n° 381 et la copie carbone de l’analyse de Charles J. Mendelsohn au n° 381.1. L’extrait reproduit par le guide décrit une surcharge additive avec changement de clé après certains groupes. Galland p. 123 signale les douze feuillets dans la collection Mendelsohn à l’Université de Pennsylvanie. Table originale et analyse complète non obtenues. Aucun lien avec les deux annonces portugaises. [Catalogue du musée](https://www.nsa.gov/portals/75/documents/about/cryptologic-heritage/museum/national-cryptologic-museum-library-catalog.pdf), [guide Friedman](https://files.4in1.ws/Rose%20Mary%20Sheldon%20-%20The%20Friedman%20Collection%20Guide.pdf), [bibliographie Galland](https://files.4in1.ws/Joseph%20S.%20Galland%20-%20An%20Historical%20And%20Analytical%20Bibliography%20Of%20The%20Literature%20Of%20Cryptology%20%281945%29.pdf).
````

## `reports/chatgpt-campagne-018.sha256`

````text
dd9e9c89bf6149eda4b64afd945bdbd2b1324bb5f73f1516acfa7328e521645c  experiments/chatgpt_mix18_portuguese.py
071c7c4e6e180bf8c66170107fc357ce0295374a543ace33cb35f341d668e579  experiments/chatgpt_mix18_portuguese.json
83497f848d6feaa15751de7f42958c7bdf9ea725627ad0863f8120d60a38b271  experiments/chatgpt_mix18_bazeries.py
3f878ab97816e016b37bef31dd55afbb8946971ae76ff0fbdd18dfbf1862b09f  experiments/chatgpt_mix18_bazeries.json
dddd3bd5579e6aeb2111ff4e3a8158d957c55c12e242877c1d85cdce9980bdb1  experiments/chatgpt_mix18_ocr1900.py
9548ce944db2bff8e4f83e692853940125fcddcd2adb2eae916529a83b6ee15c  experiments/chatgpt_mix18_ocr1900.json
9be23949a9bfef3fe99539706dc27f5dd38df212bae4971fa59359d870021508  experiments/mix18_bazeries/manifest.tsv
542ede29a2d8a832e41f7dd1cad18d9c3ef4ab3fb8af7637d1f0411c67bb1794  experiments/mix18_bazeries/manifest_target.tsv
0c1a9299807e2fcc3f335aab3a49c061631fcc857d617134ffddcb1e31be5d98  experiments/mix18_bazeries/front_manifest.json
3dd792f610dfac5cdf0bd71bcd54634ad28cf190e1d858611e4a60cfea03c2ec  experiments/mix18_portuguese/manifest.json
91f58a579c05660852617f8b7011359461220eb3dd7328fadec9d6c1ffede3f0  experiments/mix18_portuguese/eltec_manifest.json
13e5ebaf32b8e284cc65fa38420e46de553df37e8bc6cb8b820aa41a764abd4f  reports/chatgpt-campagne-018.md
````

## `experiments/codex_numbers_1900.py`

````python
"""Reproduce the Figaro 1900 Portuguese readings and search held-out OCR."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
CORPUS = HERE.parents[1] / "Figaro"
BNF_OCR = Path.home() / "figaro/audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip"
PROOFS = CORPUS / "07_Decouvertes"

JUNE = (
    (7, 15, 7), (9,), (2, 1, 8, 2, 17, 10, 9, 4), (9, 13, 17), (8, 6),
    (4, 5, 5, 9, 2, 13, 7, 5, 9, 2, 17, 9), (17, 10, 4, 13, 17, 9),
)
JULY = (
    (23, 9, 4, 7), (1, 7, 10, 17, 7), (7, 5, 7, 2, 21, 7), (2, 8),
    (5, 7, 17, 4, 2),
)
EXPECTED_IMAGES = {
    "19000625-2": "8afdc47e7e0252bf0e7a19598e316d97025780442d370dfd8c41ca953d678c76",
    "19000715": "5260cdcc53db12d069e2639cbde89ced785822d14ea7aaab702befe3d146ebd5",
}
ANCHORS = {
    "19000625": r"1,15, 7 9\. 2, 1, 8, 2\. 17, 10, 9,-4 9, 13,17\. 8, 6 , t, "
                r"5,5,9, 2, 13, 7, 5, 9,2,17, 9 17,10,4,13,17,9",
    "19000715": r"23,9,4,7 1,7,10,17,'\? 7,5,7,2,21,7 2,8 5,7,17,4,2",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def align(key, codes, words):
    assert len(codes) == len(words)
    key = dict(key)
    for code, word in zip(codes, words):
        assert len(code) == len(word)
        for number, letter in zip(code, word):
            assert number not in key or key[number] == letter
            assert letter not in key.values() or key[number] == letter
            key[number] = letter
    return key


def decode(groups, key):
    return tuple("".join(key.get(number, "?") for number in g) for g in groups)


def encipher(words, key):
    reverse = {letter: number for number, letter in key.items()}
    return tuple(tuple(reverse[letter] for letter in word) for word in words)


def bnf_evidence():
    found = {}
    with ZipFile(BNF_OCR) as archive:
        for day in ("19000625", "19000626", "19000715"):
            raw = archive.read(f"1900/{day}/{day}.metadata.fulltext.json")
            notice = json.loads(raw)
            hits = []
            # Also check the misleading date with the exact June anchor.
            pattern = ANCHORS["19000625" if day == "19000626" else day]
            for i, page in enumerate(notice["contentAsText"], 1):
                for match in re.finditer(pattern, page):
                    hits.append({"page_ocr": i, "excerpt": match[0]})
            found[day] = {"ark": notice["source"][1], "date": notice["date"][0],
                          "member_sha256": sha(raw), "hits": hits}
    assert [len(found[d]["hits"]) for d in found] == [1, 0, 1]
    assert found["19000625"]["hits"][0]["page_ocr"] == 6
    assert found["19000715"]["hits"][0]["page_ocr"] == 6
    return found


def search_ocr(key):
    # Only sequences with visible comma, dot, colon or semicolon separators.
    # Preserve all observed numbers, even if a number has no value in the key.
    numeric_run = re.compile(r"(?<!\d)\d{1,2}(?:\s*[,.:;]\s*\d{1,2}){5,}(?!\d)")
    anchors = ("ENCONTREI", "ESTOU", "IMMENSAMENTE", "TRISTE", "AMANHA", "NOMATIN")
    rows = 0
    counts = Counter()
    hits = []
    samples = [("7,5,7,2,21,7", "AMANHA"), ("5,7,17,4,2", "MATIN")]
    for nums, word in samples:
        assert decode((tuple(map(int, nums.split(","))),), key)[0] == word
    for line in (PROOFS / "ocr.jsonl").read_text().splitlines():
        item = json.loads(line)
        rows += 1
        name = Path(item["image"]).stem
        if name in EXPECTED_IMAGES:
            continue
        for match in numeric_run.finditer(item["ocr"]):
            codes = tuple(map(int, re.findall(r"\d+", match[0])))
            decoded, = decode((codes,), key)
            counts["numeric_runs"] += 1
            if all(c in key for c in codes):
                counts["fully_mapped_runs"] += 1
            if any(anchor in decoded for anchor in anchors):
                hits.append({"image": name, "ocr": match[0], "decoded": decoded})
    return {"ocr_rows": rows, "counts": dict(counts), "exact_strings": anchors, "hits": hits}


def main():
    scans = {}
    for name, expected in EXPECTED_IMAGES.items():
        scans[name] = sha((CORPUS / "01_Cryptogrammes" / "1900" / (name + ".jpg")).read_bytes())
        assert scans[name] == expected

    # The two June lines are used in stages. No July text supplies these values.
    seed = align({}, JUNE[-2:], ("IMMENSAMENTE", "TRISTE"))
    june_words = ("E", "NCONTREI", "EST", "OU", "IMMENSAMENTE", "TRISTE")
    june_key = align(seed, JUNE[1:], june_words)
    assert encipher(june_words, june_key) == JUNE[1:]
    transfer = decode(JULY, june_key)
    assert transfer == ("?EIA", "CARTA", "AMAN?A", "NO", "MATIN")

    # Values deduced contextually in July. Literal I retained everywhere;
    # reading J instead of I here and nasalising AMANHA are editorial choices.
    july_words = ("VEIA", "CARTA", "AMANHA", "NO", "MATIN")
    proposed = align(june_key, JULY, july_words)
    assert encipher(july_words, proposed) == JULY
    print(json.dumps({
        "image_sha256": scans,
        "groups": {"19000625-2": JUNE, "19000715": JULY},
        "june_seed_key": seed,
        "june_key": june_key,
        "june_seed_projection": decode(JUNE, seed),
        "june_literal": decode(JUNE, june_key),
        "june_first_1_variant": decode(((1, 15, 7), *JUNE[1:]), june_key)[0],
        "june_known_tokens": sum(map(len, JUNE[1:])),
        "july_transfer": transfer,
        "july_transfer_known_tokens": sum(sum(c != "?" for c in w) for w in transfer),
        "july_literal_proposed": decode(JULY, proposed),
        "proposed_july_values": {n: c for n, c in proposed.items() if n not in june_key},
        "july_reenciphered": encipher(july_words, proposed),
        "bnf_ocr": bnf_evidence(),
        "ocr_transfer": search_ocr(proposed),
    }, indent=2, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()
````

## `experiments/chatgpt_mix18_portuguese.py`

````python
"""Independent lexical review of NUM1900; train only on June, then freeze.
Uses three pre-1900 ELTeC Portuguese novels, no July crib in candidate search.
Historical spelling, accents removed, original tokenization preserved except
the two explicitly tested editorial joins in June.
"""
import csv, hashlib, json, re, random, unicodedata, collections
from pathlib import Path
import xml.etree.ElementTree as ET
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'
P=E/'mix18_portuguese'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.upper()) if not unicodedata.combining(c))
def pat(seq):
    d={}
    return tuple(d.setdefault(x,len(d)) for x in seq)
def extend(k,c,w):
    k=dict(k); rev={v:n for n,v in k.items()}
    for n,v in zip(c,w):
        if (n in k and k[n]!=v) or (v in rev and rev[v]!=n):return None
        k[n]=v;rev[v]=n
    return k
def decode(g,k):return ''.join(k.get(x,'?') for x in g)
# Independently re-read from the two scans. First damaged numeral alternatives.
J=((7,15,7),(9,),(2,1,8,2,17,10,9,4),(9,13,17),(8,6),(4,5,5,9,2,13,7,5,9,2,17,9),(17,10,4,13,17,9))
H=((23,9,4,7),(1,7,10,17,7),(7,5,7,2,21,7),(2,8),(5,7,17,4,2))
train=(J[1]+J[2],J[3]+J[4],J[5],J[6])
freq=collections.Counter(); docs={}; sources={}
ns={'t':'http://www.tei-c.org/ns/1.0'}
for row in json.loads((P/'eltec_manifest.json').read_text()):
    if 'file' not in row or not row['file'].startswith(('POR0001','POR0003','POR0009')):continue
    f=P/row['file'];assert sha(f)==row['sha256']
    body=ET.parse(f).find('.//t:body',ns)
    words=re.findall(r'[A-Z]+',norm(' '.join(body.itertext())))
    docs[f.name]=collections.Counter(words);freq.update(words);sources[f.name]=row
assert len(docs)==3
lex=collections.defaultdict(list)
for w in sorted(freq):lex[pat(w)].append(w)
candidates=[lex[pat(g)] for g in train]
def solve_from(cands):
    order=sorted(range(len(train)),key=lambda i:len(cands[i]))
    solutions=[]
    def solve(i,k,ws):
        if i==len(order):
            solutions.append((k,ws));return
        j=order[i]
        for w in cands[j]:
            z=extend(k,train[j],w)
            if z is not None:solve(i+1,z,{**ws,j:w})
    solve(0,{}, {})
    return solutions
solutions=solve_from(candidates)
# Bounded orthographic sensitivity: any one extra doubled consonant,
# in ANY word of one less letter. This is a separate exploratory pass after
# the strict lexicon gave no 12-letter match; it uses only June patterns.
historical=[set(c) for c in candidates]
for w in sorted(freq):
    for j,g in enumerate(train):
        if len(w)!=len(g)-1:continue
        for i,c in enumerate(w):
            if c in 'BCDFGHJKLMNPQRSTVWXZ':
                z=w[:i]+c+w[i:]
                if pat(z)==pat(g):historical[j].add(z)
historical=[sorted(c) for c in historical]
historical_solutions=solve_from(historical)
# Documentary seed isolated from the remaining June words: orthography
# attested in A Familia, 1890, OCR and Wikisource historical text, not
# independently selected by pattern search. Do not mix it into the null.
seeded_candidates=[list(c) for c in candidates]
seeded_candidates[2]=['IMMENSAMENTE']
seeded_solutions=solve_from(seeded_candidates)
# No July term participates above.
codex=json.loads((E/'codex_numbers_1900/result.json').read_text())
k={int(n):v for n,v in codex['june_key'].items()}
def compatible(g,k):
    return [w for w in lex[pat(g)] if extend(k,g,w) is not None]
def projected(k):
    return [decode(g,k) for g in H]
def reencipher_known(g,k):
    rev={v:n for n,v in k.items()}
    return all(rev[decode((n,),k)]==n for n in g if n in k)
assert all(reencipher_known(g,k) for g in J+H)
july_options=[]
for first in ('L','V','F','P'):
    candidate={**k,21:'H',23:first}
    assert len(set(candidate.values()))==len(candidate)
    assert all(reencipher_known(g,candidate) for g in H)
    july_options.append({'new_values':{21:'H',23:first},'literal':projected(candidate)})
def score(k):
    # Only complete words, no extension from July; counts dictionary membership.
    return sum(decode(g,k) in freq for g in H if all(x in k for x in g))
rng=random.Random(1801900);keys=sorted(k);vals=[k[n] for n in keys]
null=collections.Counter()
for i in range(20000):
    a=vals[:];rng.shuffle(a);null[score(dict(zip(keys,a)))]+=1
out={'sources':sources,'lexicon_size':len(freq),'tokens':sum(freq.values()),
     'june_pattern_candidates':[{'codes':g,'count':len(c),'candidates':c} for g,c in zip(train,candidates)],
     'solutions_june_only':[{'key':s,'words':[w[j] for j in range(len(train))],
         'july_projection':projected(s),'july_dictionary_score':score(s)} for s,w in solutions],
     'orthographic_sensitivity':{'rule':'at most one extra doubled consonant per word; exploratory after strict pass, no July in calibration',
       'candidate_counts':list(map(len,historical)),
       'long_word_candidates':historical[2],
       'solutions':[{'key':s,'words':[w[j] for j in range(len(train))],
          'july_projection':projected(s),'july_dictionary_score':score(s)} for s,w in historical_solutions]},
     'documentary_seed_only':{'attestation':'https://hemeroteca-pdf.bn.gov.br/379034/per379034_1890_00058.pdf (OCR only, image access 403); https://pt.wikisource.org/wiki/Contos_Tradicionaes_do_Povo_Portuguez/Advertencia_Preliminar',
       'seed':'IMMENSAMENTE', 'solutions':[{'key':s,'words':[w[j] for j in range(len(train))],
          'july_projection':projected(s),'july_dictionary_score':score(s)} for s,w in seeded_solutions]},
     'codex_key_review':{'key':k,'june': [decode(g,k) for g in J],
         'july':projected(k),'july_covered':sum(x in k for g in H for x in g),
         'july_total':sum(map(len,H)),'july_lexical_candidates':[compatible(g,k) for g in H],
         'complete_word_counts':{w:{f:d[w] for f,d in docs.items()} for w in projected(k) if '?' not in w},
         'first_group_candidates_7':compatible(J[0],k),'first_group_candidates_1':compatible((1,15,7),k),
         'july_options_same_reencipherment':july_options,
         'reenciphered_known_june':sum(n in k for g in J for n in g),
         'july_score':score(k),'null_histogram':null,
         'null_limit':'conditional shuffle of known letters, post-hoc diagnostic not an inferential p-value'},
     'sha256':{p.name:sha(p) for p in (R/'01_Cryptogrammes/1900/19000625-2.jpg',R/'01_Cryptogrammes/1900/19000715.jpg',E/'codex_numbers_1900/result.json')},
     'limits':'Retrospective independent analyst and lexicon, not blind discovery; joins selected from Codex hypothesis. Missing lexical item not evidence of impossibility. No new letter promoted; July conjectures separate. No catalogue edit.'}
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))

````

## `experiments/chatgpt_mix18_bazeries.py`

````python
"""Material comparison of the two original 1893 Bazeries tables.
Partial readings, documented original control entries, conditional tests.
No inferred value is written to the corpus.
"""
import csv, json, hashlib, re, collections
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes/preuves'
B=E/'mix18_bazeries'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=[]
for m in ('manifest.tsv','manifest_target.tsv'):
    for row in csv.DictReader((B/m).open(),delimiter='\t'):
        if row['sha256']:
            assert sha(B/row['fichier'])==row['sha256'];manifest.append(row)
front=json.loads((B/'front_manifest.json').read_text())
for row in front:
    if 'file' in row:assert sha(B/row['file'])==row['sha256']
# Table 2, printed p00, PP6. Table 1 page 00 is a different list.
control={9:'change to ordinary key',10:'change to reserved key',11:'change to special key',
         12:'change to table 1',13:'change to table 3',14:'start number in clear',15:'end preceding number'}
# Identical unit test: transcribe every cell ending in 4 on page 55.
# A leading consonant other than h is incompatible with ordinary literal m'
# elision. Private cells would be unknown, not automatically a failure.
ending4={
1:['las, se, ser, situde','le cabinet de','le duc, de','le mieux','le plus promptement possible','le succès est','légion de gendarmerie','les cours','les uns, unes et les autres','lettre particulière, s.'],
2:['laisse, r échapper l’occasion','landgrave','laps de temps','le','le décret, de, du','le lui','le nôtre','le roi, de, du, des','légal, e, ement, ité','lendemain']}
# Correct rank 84 in table 2: légal, e, ement, ité; all cells are printed.
assert all(len(a)==10 for a in ending4.values())
def elision(entry):
    if not entry:return 'unknown'
    return 'possible' if entry[0].lower() in 'aàâäeéèêëiîïoôöuùûüyhœ' else 'incompatible'
affix_checks={}
for v,a in ending4.items():
    affix_checks[v]={'code':'5594','page':55,'possibilities':[
        {'rank':10*i+4,'entry':w,'elision':elision(w)} for i,w in enumerate(a)]}
# Exact printed coordinates, no page/row change. Not word-level translations.
direct=[
('5594',"m’", 'lettre particulière, s.', 'lendemain'),
('8972','ont','supplanter','supplanter'),
('5704',"m’",'lucr. atif, e.','LORRAIN, E.'),
('3433','s','enrichi, r, ssement.','enrichi, r, ssement.'),
('1584','e','cérémoni. al, e, eux.','cérémoni. al, e, eux.')]
# Material counterpart readings between volumes. Calibration p55;
# p57 and pages 34/89/99 held out of the offset choice.
# A counterpart can share an entry label despite different affixes.
variants=[
(55,'laps de temps',0,24),(55,'le jour',27,50),(55,'le lendemain',28,52),
(55,'le leur',29,53),(55,'le roi',50,74),(55,'les autres',73,99),
(57,'lundi',19,43),(57,'lundi dernier',20,44),(57,'lundi prochain',21,45),
(57,'lui',7,31),(57,'m’a fait',50,73),(57,'m’est',59,82),
(34,'enrichir',33,33),(34,'ensemble',36,36),(89,'supplanter',72,72),
(89,'supplication',75,75),(99,'vous pourrez',1,1),(99,'zone',91,91)]
train=[(p,w,a,b) for p,w,a,b in variants if p==55]
hold=[(p,w,a,b) for p,w,a,b in variants if p!=55]
hist=collections.Counter((b-a)%100 for p,w,a,b in train)
mode=sorted(hist,key=lambda n:(-hist[n],n))[0]
# Range/structure: a standard four-digit code has at most 100 page labels.
families={}
for f in ('livre-1892-1893.tsv','5225-444-transcriptions.tsv','77-90-transcriptions.tsv','groupes-quatre-chiffres.tsv'):
    rs=list(csv.DictReader((P/f).open(),delimiter='\t')); values=[]; examples=[]
    for r in rs:
        im=r['image'];assert sha(R/'01_Cryptogrammes'/im[:4]/(im+'.jpg'))==r['sha256']
        s=r['chiffre']
        vv=[(int(a),int(b)) for a,b in re.findall(r'(?<!\d)(\d+),(\d+)(?!\d)',s)] if f.startswith('livre-') else [divmod(int(x),100) for x in re.findall(r'(?<![\d?])\d{4,5}(?![\d?])',s)]
        values+=vv;examples.extend((im,a,b) for a,b in vv if a>99)
    families[f]={'ads':len(rs),'groups':len(values),'distinct_pages':len(set(a for a,b in values)),
                 'outside_page_range':len(examples),'first_examples':examples[:8],
                 'source_sha256':sha(P/f)}
# A direct page renumbering (with no row-tens change) maps the p00
# number-start and number-end control entries to XX14 / XX15.
# Learn candidate page labels only from 11-13 May (not older ads).
# Require at least one ordered pair in the same ad; then test on 14-15.
# This is a necessary signature of such controls IF they occur, not
# a necessary condition of using Bazeries at all.
ads=list(csv.DictReader((P/'groupes-quatre-chiffres.tsv').open(),delimiter='\t'))
def groups(s):
    # Explicit, standalone 4 digit groups only. Do not repair concatenations.
    return re.findall(r'(?<![\d?])\d{4}(?![\d?])',s)
def bracket_hits(rs,starts='14',ends='15'):
    out=[]
    for r in rs:
        g=groups(r['chiffre'])
        for i,a in enumerate(g):
            if a[2:]!=starts:continue
            for j,b in enumerate(g[i+1:],i+1):
                if b==a[:2]+ends:
                    out.append({'image':r['image'],'page':a[:2],'start_index':i,'end_index':j,'between':g[i+1:j]});break
    return out
cal=ads[2:5]; test=ads[5:]; hits=bracket_hits(cal); pages={h['page'] for h in hits}
# Matched negative control: adjacent unit numbers in same decade, excluding 14/15.
neg=[]
for d in range(10):
    for u in range(9):
        a,b=f'{d}{u}',f'{d}{u+1}'
        if (a,b)==('14','15'):continue
        z=bracket_hits(cal,a,b); labels={h['page'] for h in z}
        zz=bracket_hits(test,a,b)
        neg.append({'ranks':[a,b],'training':len(z),'heldout_same_page':sum(h['page'] in labels for h in zz)})
out={'sources':{'table1':'https://books.google.fr/books?id=l3MxAQAAMAAJ','table2':'https://books.google.fr/books?id=i3MxAQAAMAAJ',
                'numbered_scans':len(manifest),'front_scans':sum('file' in x for x in front),
                'manifest_sha256':{m:sha(B/m) for m in ['manifest.tsv','manifest_target.tsv','front_manifest.json']}},
     'control_entries_table2_p00':control,'control_source_sha256':sha(B/'Bazeries2-PP6.png'),
     'direct_affixes':direct,'same_page_free_tens':affix_checks,
     'volume_counterparts':{'entries':variants,'training_offsets':hist,'chosen_offset':mode,
         'heldout_equal':sum((b-a)%100==mode for p,w,a,b in hold),'heldout_n':len(hold),
         'limit':'Retrospective sample of identical labels, not random nor exhaustive; no universal offset.'},
     'families':families,'number_controls':{'training':hits,'pages':sorted(pages),
         'heldout':bracket_hits(test),'heldout_same_page':[h for h in bracket_hits(test) if h['page'] in pages],
         'negative_control_adjacent_pairs':neg},
     'mailhol_capacity':{'pages_catalogue':544,'minimum_units_secondary_source':13001,
       'mean_minimum_units_per_page':13001/544,'limit':'Only average, not max or printed ranks; unknown whether every page is a table. No rejection of Mailhol.'},
     'limits':'No free page permutation or private-entry rejection. 1893 edition postdates earlier witnesses. Standard four-digit representation, not all transformations. No new plaintext.'}
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))

````

## `experiments/chatgpt_mix18_ocr1900.py`

````python
"""Frozen NUM1900 key, bounded targeted full-issue OCR transfer.
No downloading the Matin archive; Codex owns that work.
Look for >=2 distinct anchor groups in one 140-char window or the
12-letter anchor alone; keep training and validation controls visible.
OCR-only matches require later facsimile review.
"""
import json,re,hashlib,collections
from pathlib import Path
from zipfile import ZipFile
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro';Z=R/'Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip'
source=E/'codex_numbers_1900/result.json'
key={int(k):v for k,v in json.loads(source.read_text())['june_key'].items()}
inverse={v:k for k,v in key.items()}
anchors=('ENCONTREI','ESTOU','IMMENSAMENTE','TRISTE','CARTA','MATIN')
# Broad separator allows spaces/newlines and common OCR punctuation, but
# no substitution of digits or arbitrary gap insertion. Bound each numeral.
sep=r'[\s,.;:\-]+'
patterns={w:re.compile(r'(?<!\d)'+sep.join(str(inverse[c]) for c in w)+r'(?!\d)') for w in anchors}
# Also test actual frozen key projection with printed spacing on local OCR.
# Restrict full-issue search to June–August, plus May and September as
# pre/post controls if present; 5 months maximum, no parallel OCR.
hits=[];coverage=collections.Counter();dates=[]
with ZipFile(Z) as z:
    for m in z.infolist():
        d=m.filename.split('/')
        if len(d)<3 or not m.filename.endswith('.metadata.fulltext.json'):continue
        day=d[1]
        if not re.fullmatch(r'19000[5-9]\d\d',day):continue
        raw=z.read(m);doc=json.loads(raw);dates.append(day);coverage['issues']+=1
        for p,s in enumerate(doc.get('contentAsText',[]),1):
            if not isinstance(s,str):continue
            coverage['pages']+=1
            ms=sorted((a.start(),a.end(),w,a.group()) for w,pat in patterns.items() for a in pat.finditer(s))
            if not ms:continue
            coverage['pages_with_anchor']+=1
            for i,(a,b,w,lit) in enumerate(ms):
                cluster=[x for x in ms[i:] if x[0]-a<=140]
                words=sorted(set(x[2] for x in cluster))
                if len(words)>=2 or w=='IMMENSAMENTE':
                    hits.append({'date':day,'page':p,'anchors':words,'matches':cluster,
                       'excerpt':' '.join(s[max(0,a-60):min(len(s),max(x[1] for x in cluster)+60)].split()),
                       'member':m.filename,'sha256':hashlib.sha256(raw).hexdigest(),
                       'known_control':day in ('19000625','19000715')})
            # Record isolated exact anchors for sensitivity.
            if day in ('19000625','19000715'):
                hits.append({'date':day,'page':p,'control_only':True,'anchors':sorted(set(x[2] for x in ms)),'matches':ms})
out={'coverage':dict(coverage),'available_dates':sorted(dates),'key':key,'anchor_codes':{w:[inverse[c] for c in w] for w in anchors},
     'hits':hits,'new_high_threshold':sum(not h.get('known_control',False) and not h.get('control_only',False) for h in hits),
     'key_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'limits':'Retrospective anchor search, missing issues and OCR damage reduce sensitivity. July controls are independent of June key fitting but known from discovery. No exact claim for other dates or foreign newspapers.'}
print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))

````

## `experiments/mix18_bazeries/manifest.tsv`

````text
edition	page	lecteur	source_image	fichier	sha256
Bazeries1	1	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA1	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA1&img=1&zoom=3&sig=ACfU3U1C90hzN0J9811W2ZtXBJNByO7HXg	Bazeries1-1.png	d32d1011d0ee134fddce637e8d8d5b9f27bfa0f82e2c7682ddd843d7fd25eda1
Bazeries1	2	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA2	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA2&img=1&zoom=3&sig=ACfU3U3pmrXE7L5ss9YJsjU0gV15l33xlw	Bazeries1-2.png	589dfd9724849a2e509c06fbfd34c8caa200bd706230bedb6190a996ffcde73b
Bazeries1	5	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA5	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA5&img=1&zoom=3&sig=ACfU3U1iKOyUWsQuMYfDiGZIOWVR7u7FFA	Bazeries1-5.png	4ce03b73ff26fbb34a02b9b0ccbe264f879c9c43e90779db19990e4fdabc0d10
Bazeries2	1	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA1	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA1&img=1&zoom=3&sig=ACfU3U0PY3FtpL3oBSdHSoy4TmIIF3YPDg	Bazeries2-1.png	f5d0c1acfd38f0cb4cab5905f181ee5067aa4231505c6f7c3f55971c971f8d2a
Bazeries2	2	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA2	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA2&img=1&zoom=3&sig=ACfU3U0lXyeBijELRa404Rs_c3Oo6pUH5w	Bazeries2-2.png	b85f5f25f295247b2380f031e53f74d896eca0b05442b25d7b2ec8b1e7a98228
Bazeries2	5	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA5	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA5&img=1&zoom=3&sig=ACfU3U0hOAQmWzO9CXwEUYPs8f3vNel68g	Bazeries2-5.png	494e323440f238516783a45f24a52aac1535073c87614e60b7962bad2355de3f
````

## `experiments/mix18_bazeries/manifest_target.tsv`

````text
edition	page	lecteur	source_image	fichier	sha256
Bazeries1	15	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA15	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA15&img=1&zoom=3&sig=ACfU3U0Jwyls2J5rAmHG731mGTfqVDN2dw	Bazeries1-15.png	b013534c3035c2393cccaa1300e97bdc84e6346dd4da54441846c4f57c6b6a86
Bazeries1	34	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA34	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA34&img=1&zoom=3&sig=ACfU3U0yV0qYlzugTqwUibTlwQoamDE0yQ	Bazeries1-34.png	751fb36051091114ae671e9928ca218aaa85e3d54969488d4f9ee50fe0129e5d
Bazeries1	55	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA55	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA55&img=1&zoom=3&sig=ACfU3U0CG_J6CdB02yQ2h6CR9cM0BGu1QQ	Bazeries1-55.png	febf431dd0408cefd79689712646a908e465fb95ed939a965a4fecb6781af64e
Bazeries1	57	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA57	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA57&img=1&zoom=3&sig=ACfU3U2sUiuIom6JsS3V_okNGH_qY0filA	Bazeries1-57.png	ab77296a15131356026a96ad2dcf825100155bf7656be8061e7685806d885d8a
Bazeries1	89	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA89	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA89&img=1&zoom=3&sig=ACfU3U1c1WkWlPzVEOe1zetMCmNS3ExIhg	Bazeries1-89.jpeg	45552dc67bfef8e43a98d175159dc6049712115982208d34e05922a591a50fac
Bazeries1	99	https://books.google.fr/books?id=l3MxAQAAMAAJ&pg=PA99	https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PA99&img=1&zoom=3&sig=ACfU3U101bDLc6qe_ZptSDIYKOTKzL1j8g	Bazeries1-99.png	4c4f793cdf5b6e06e654285a5a94fc8e00c0ed1d726a24888a01e659924fb8b7
Bazeries1	100	ERROR			
Bazeries2	15	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA15	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA15&img=1&zoom=3&sig=ACfU3U1AV4SxN5dh2dC23zsmcSfjAb7vTg	Bazeries2-15.png	4a01426d0ea799bb38f0f4c562d711945601dfd142fc9aa3c06075944d6c7e35
Bazeries2	34	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA34	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA34&img=1&zoom=3&sig=ACfU3U0KECjTUlvQUczNU6yVG5EcELsXxQ	Bazeries2-34.png	f1990dbe903ed773501c906bd9e25a27b6a9f6d664120d1c69b6dee7ce1faa4c
Bazeries2	55	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA55	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA55&img=1&zoom=3&sig=ACfU3U0b2YoHwTFw-cbhCsCMZMHFuUYuBQ	Bazeries2-55.jpeg	b0fd934a21fa593f50216c51f7e2c77dd1779adf27f10e11fc2b08a92e9ad10a
Bazeries2	57	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA57	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA57&img=1&zoom=3&sig=ACfU3U16P7P4NDUnSsswkHpSD-peCn0ntQ	Bazeries2-57.png	8b9d65aa500f70dcc5655b248bce5282d564b95d47e98f63548b667d5afe1248
Bazeries2	89	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA89	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA89&img=1&zoom=3&sig=ACfU3U1Df_DiQkoI2RCN8v95g_7qeLw3fQ	Bazeries2-89.png	6e2301b93aef6a7f9022a619572b05e0d3ef908585dbacb793d5343fc08ba617
Bazeries2	99	https://books.google.fr/books?id=i3MxAQAAMAAJ&pg=PA99	https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PA99&img=1&zoom=3&sig=ACfU3U2yKZCGfQ1VPdpjNwkipG9nhQDAGg	Bazeries2-99.png	b3bf64261254f34309836aa383b0cbb82806cc80f9219304b63d31f77f5abc36
Bazeries2	100	ERROR
````

## `experiments/mix18_bazeries/front_manifest.json`

````json
[
  {
    "name": "Bazeries1",
    "pid": "PP3",
    "file": "Bazeries1-PP3.png",
    "sha256": "29b46f8f068e5476a9c40389e2259053712568163480f7d27bf3e31c98389ef1",
    "url": "https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PP3&img=1&zoom=3&sig=ACfU3U0ZfbMzDYFQ7Cox_4XHClSX6y182Q"
  },
  {
    "name": "Bazeries1",
    "pid": "PP5",
    "file": "Bazeries1-PP5.png",
    "sha256": "2c8c474a25c18215c1a630672ecc05051056c7a234e440e30515150e82b87a26",
    "url": "https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PP5&img=1&zoom=3&sig=ACfU3U1tXtTOXd2fQ9XYKBZFDJwJVoeRaA"
  },
  {
    "name": "Bazeries1",
    "pid": "PP6",
    "file": "Bazeries1-PP6.png",
    "sha256": "c8b62f8dbadde0f203e508f946845a9d30004aa219f6037a6d1ee7aed17ac001",
    "url": "https://books.google.fr/books/content?id=l3MxAQAAMAAJ&hl=fr&pg=PP6&img=1&zoom=3&sig=ACfU3U3b2FiOiolLuPYNBFt8SQlH9W_Cow"
  },
  {
    "name": "Bazeries2",
    "pid": "PP3",
    "file": "Bazeries2-PP3.jpeg",
    "sha256": "1cb39d235c8a54255f8f4667eb8163e92ec8811a8741781853a8d3db6c32abfc",
    "url": "https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PP3&img=1&zoom=3&sig=ACfU3U2xDvuHfPeNRu6_ExtGhN9zR1YcwQ"
  },
  {
    "name": "Bazeries2",
    "pid": "PP5",
    "file": "Bazeries2-PP5.png",
    "sha256": "e9b736b79ab7e89c13af09c9bddbce70f7d27857e505b657bf1088de2a1f4954",
    "url": "https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PP5&img=1&zoom=3&sig=ACfU3U2zFZZPTcvjfYmRPu5QdKDqMmoxcA"
  },
  {
    "name": "Bazeries2",
    "pid": "PP6",
    "file": "Bazeries2-PP6.png",
    "sha256": "07ced2ddea8979dfb27a9d1a20c2bd9311b8b00cc7abc7b57a8f11d4b21f4463",
    "url": "https://books.google.fr/books/content?id=i3MxAQAAMAAJ&hl=fr&pg=PP6&img=1&zoom=3&sig=ACfU3U08g_127nZkda4p1_upSu5LrpVosw"
  }
]
````

## `experiments/mix18_portuguese/eltec_manifest.json`

````json
[
  {
    "file": "POR0001_JulDin_Morgadinha.xml",
    "url": "https://raw.githubusercontent.com/COST-ELTeC/ELTeC-por/v2.0.0/level1/POR0001_JulDin_Morgadinha.xml",
    "sha256": "2fa31405cae540ce49613d633e01f3b4a6ef9632a831517980daf4cf5d6ebcf9",
    "bytes": 955198,
    "dates": [
      {},
      {},
      {}
    ]
  },
  {
    "file": "POR0002_AnaCO_Sacrificada.xml",
    "url": "https://raw.githubusercontent.com/COST-ELTeC/ELTeC-por/v2.0.0/level1/POR0002_AnaCO_Sacrificada.xml",
    "sha256": "235da90954ea1636ffa902efcfb36bf062662314d86f8a08afef75f737f257e6",
    "bytes": 110418,
    "dates": [
      {}
    ]
  },
  {
    "file": "POR0003_AleHer_Cister.xml",
    "url": "https://raw.githubusercontent.com/COST-ELTeC/ELTeC-por/v2.0.0/level1/POR0003_AleHer_Cister.xml",
    "sha256": "0e8d60137a323628874b62ecbf7034d98beb021917d45071ed4cd62b0ac320c9",
    "bytes": 811165,
    "dates": [
      {},
      {}
    ]
  },
  {
    "file": "POR0009_EcaQue_Amaro.xml",
    "url": "https://raw.githubusercontent.com/COST-ELTeC/ELTeC-por/v2.0.0/level1/POR0009_EcaQue_Amaro.xml",
    "sha256": "8e0d770e6b3cd7b9c06bcedab21e68981b6dcd69a8da19170268cbe12b25b025",
    "bytes": 889850,
    "dates": [
      {},
      {},
      {}
    ]
  }
]
````
