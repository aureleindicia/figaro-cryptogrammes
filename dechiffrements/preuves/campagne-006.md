# Campagne 006 — passages parallèles et clé candidate V

Base distante vérifiée : 08346126187118d17ca7237fb7dfd6020fcb9083. Pas de commit plus récent au début. Blobs locaux : v-corps.tsv 85d5e843b20116936c6256d29baa01640a738c4c, codex_m1_transcriptions.tsv 3597b46a47db40eda6ece02b55e5bd601c03a846, mig-bma-numeros.tsv 144400a1a8e54e62be0010277431a2d02e4a16a9. Les travaux 004/005 restent acquis. Aucun changement de table globale, de transcription principale ni de statut.

## VP5 : trois candidats par alternances imprimées

Le script chatgpt_parallel_cribs.py indexe des séquences de 1 à 3 tokens par deux ancres totalisant 3 ou 4 tokens, puis recherche deux encarts distincts différant dans la séquence masquée. Les catégories code/plain sont heuristiques (par exemple ALEPO, AREJO sont classés hors motif mais restent probablement codés). Il produit 25 paires V, dont 8 code/plain au sens du filtre ; elles ne sont pas indépendantes et ne sont pas des équivalences sémantiques automatiques.

Trois alternances à un seul token sont particulièrement utiles ; les cinq images distinctes des paires ont été relues :

| Hypothèse | Témoin chiffré | Témoin clair | Portée |
|---|---|---|---|
| FRATA = ET | 19 août 1896 et 9 octobre : FRASA FRAXA FRATA GALDA | 4 octobre : FRASA FRAXA ET GALDA | 19 occurrences, 19 encarts |
| DRIZO = ÊTRE | 8 août b : DRIVO DRIZO MILO LARZO | 4 octobre : DRIVO ETRE MILO LARZO | 9 occurrences, 9 encarts |
| FLEBO = RET[OUR] | 30 août : DRITO LARSO FLEBO CABRO | 4 octobre : DRITO LARSO RET CABRO | 9 occurrences, 9 encarts |

Sources : https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960819-V.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961009-V.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961004-V.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960808b-V.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960830-V.jpg.

FRATA possède deux témoins chiffrés de dates distinctes de part et d'autre du 4 octobre, mais la recherche porte sur le corpus complet : ce n'est pas une validation prospective hors échantillon. Tous les témoins partagent le même encart clair du 4 octobre ; la diversité des contextes ne démontre pas à elle seule une substitution. Le candidat ET est donc prioritaire, ÊTRE plus faible, RET une abréviation ambiguë (retour/retrait/retard, etc.). Les fac-similés du 23 septembre (« avant flebo »), 14 octobre (« en flebo ») et 2 septembre (« ano flebo ») sont compatibles avec un nom dans au moins certains contextes ; ils ne prouvent pas RETOUR.

chatgpt_v_crib_propagation.py vérifie les 55 empreintes et enregistre chaque occurrence avec cinq mots de contexte de chaque côté ; union 30 encarts sur 55, 37 substitutions candidates. Aucune modification du clair confirmé. ET est imprimé 13 fois dans 12 encarts, dont trois contenant aussi FRATA (19 août, 29 août, 9 octobre) ; coexistence compatible avec un système alternant clair et code, mais aussi avec des mots distincts. ETRE et RET sont chacun attestés une fois, tous deux le 4 octobre. Les groupes DRIXO/MIJO et DRIZO/MILO restent ouverts ; DRIZO=ÊTRE serait compatible avec un contraste entre deux expressions, sans établir DRIXO ni MILO.

Propagation de second ordre (chatgpt_v_crib_chain.py) : normaliser FRATA en ET dans les ancres seulement et conserver les cibles au littéral. Avec une liste explicite de tokens clairs et des ancres de 2 à 4 tokens, 32 paires de base, 33 après normalisation, trois paires nouvelles/renforcées : MISO vs FRASA et FRASA vs FRAXA entre ET/FRATA et GALDA ; FRAVA vs FRAXA entre FRASA et ET/FRATA. Aucune nouvelle alternance code/plain ; ce sont des rapprochements conditionnels, non des preuves indépendantes. Ne pas les utiliser pour confirmer FRATA.

P-C (chatgpt_pc_weekdays.py) : tester les sept mots initiaux A (ABAT, ACHAT, AGAR, AMAS, AVANT, AVAL, AVAR) comme jours de la semaine. Première occurrence comme étalonnage : 2/5 répétitions ultérieures prédites, trois échecs (AVANT, ABAT, ACHAT le 29 juillet). Sur huit paires de répétitions, trois mêmes jours, null par permutation moyenne 1,0944, p=0,0672, exploratoire. La règle stricte « jour de parution » ne tient pas pour ce modèle ; la date d'écriture reste possible. ACHAT seul revient trois jeudis sur quatre. Pas de nouvelle clé P-C.

## M1-LEX et M1-ENDING

M1-LEX : le même alignement de passages masqués sur les 69 transcriptions produit 24 paires dont 17 classées code/plain au sens du filtre. Exemples : « en toi D6 C4 C9 » (23 mai 1888) vs « en toi conf. et foi C9 » (3 novembre 1888) ; « et [sens ta présence] M2 N8 » (2 mai) vs « et G7 B5 M2 N8 » (17 juin). Ces spans sont différents en longueur et leur contexte est elliptique : aucune décomposition univoque, ne pas substituer D6=confiance ou C4=foi. « et C3 D6 et » vs « et que D6 et » fournit un contexte syntaxique mais pas C3=que. Le cas M9 vs MG est déjà corrigé explicitement dans le corpus ; ne pas le compter comme clé nouvelle. Aucun nouveau témoin exact G2/G4/G5/D8 ou MOC ne permet de résoudre une valeur littérale. Les hypothèses de la campagne 005 restent ouvertes.

Codex M1-ENDING (rapport et script annexés) : N8 avant N6 dans 15/17 B4 contenant les deux, contre 1/8 M9 ; N6 avant N8 dans 7/8 M9. Test exact de Fisher descriptif p=0,000540878, mais signature et période confondues ; ne pas interpréter comme causalité ni règle obligatoire. L'unique M9 inverse (31 octobre 1889) reprend justement MOC 26 N du B4 du 24 octobre, lui aussi en ordre N8/N6. N6 « à t. », N6 « bient. », N8 « av. t. » et N8 « qui paraît se rap. de j. en j. » limitent les expansions directes proposées ; les répétitions volontaires restent possibles. Codex a contrôlé 12 témoins principaux sur les JPEG Müller. Le script reproduit exactement la sortie. Les 69 transcriptions sont déjà publiées au commit ee408515.

## MIG4 et MIG-SEM

Codex MIG-SEM (147 encarts, 13 images relues et comparées à Müller) : trois suites distinctes pour les quatre BMA appariées, voisinages lexicaux différents. « Souvenirs, espoirs » est l'un des deux bigrammes partagés entre signatures, absent des 2856 champs clairs du recensement. Il apparaît avec des suites différentes dont une sans 5 ; « for ever » du 2 janvier est précédé par 5 en 1888 et 1 en 1890. La glose imprimée fixe de chaque suite est contredite, sans réfuter une valeur numérique constante indépendante du texte clair. Attention : l'identifiant 18890210-MIG a une date de catalogue 20 février, non arbitrée. Script reproduit exactement.

MIG4 : 103 MIG apprentissage, 23 BMA test, mêmes filtres que MIG3. Huit variables (longueur totale, longueurs initiale/finale, nombre de runs, somme chiffres, nombres de 1/5/9), deux orientations, décalage mod 7 ou 31. Meilleur modèle semaine 23/103 puis 6/23 (somme +1), prédiction du jour modal 4/23 ; meilleur modèle jour du mois 11/103 puis 1/23 (27 moins longueur finale), prédiction modale 1/23. Pas de calendrier déterministe soutenu par cette classe ; dates par identifiant, réserve 18890210. Les modèles MIG3 de transfert des longueurs et de l'ordre ne sont pas recomptés.

## BOOK5

chatgpt_numeric_parallel.py : contrôle des 49+32 encarts sur empreintes ; ancres exactes bilatérales contenant au moins un autre groupe numérique. Aucun remplacement code/plain pour nº1, un seul pour 77/90 à deux ancres seulement (« v 50622 13720 » vs « v m 13720 »), trop faible pour 50622=m. Aucun candidat à trois ancres. Les cribs de pagination précédents restent conjecturaux.

Nouvelle édition : Peigné, Nouveau dictionnaire de poche, 51e édition, Google Books BWR2qmoj1J0C (notice https://play.google.com/store/books/details?id=BWR2qmoj1J0C). Huit pages imprimées relues : p10 AFF–AFF, p74 BOU–BOU, p271 GRI–GRI, p391 PAR–PAR (nº1) ; p69 BON–BOR, p137 COR–COS, p230 FAC–FAI, p496 SEN–SEN (77/90). Aucune de ces huit pages ne cadre avec les cribs AIME, CŒUR, PENSÉE, VOULEZ et BIEN-AIMÉ, CŒUR, ÉCRIRE, PENSE. p701 non disponible via ce lecteur (StopIteration, ne pas en conclure que la page n'existe pas). Catineau 1812, Google Books IZBU0AEACAAJ : 404 aux quatre pages testées, édition non évaluée. Les deux manifestes et JPEG sont conservés dans experiments/book5_google et book5_peigne_extra. Pas de nouvelle édition identifiée, exclusion conditionnelle à la pagination directe et aux cribs proposés. La notice Hocquart 1831 et Soulice 1860 sont de nouvelles pistes bibliographiques, pas des éditions évaluées.

## État et coordination

Codex a terminé MIG-SEM et M1-ENDING ; il a réservé REVUE-V-CRIBS et confirmé qu'il contrôle les paires et contre-exemples. Il a signalé un début LC15 « REC LE TRSTE » (Reç[u] le[ttre]. Tr[i]ste), encore non confirmé ; aucune nouvelle modification de 42bis/VTA/47 ou LC15. Priorité : revue indépendante des trois candidats V, puis rechercher des contextes indépendants et restreindre le répertoire. Aucun worker CoS supplémentaire lancé. Aucun nouveau déchiffrement intégral, aucun nouveau groupe littéral démontré. Trois entrées candidates, 37 occurrences sur 30 encarts ; les trois hypothèses ne constituent pas une clé confirmée. 295 confirmations inchangées.

## Annexes reproductibles

Scripts conservés tels qu'exécutés dans `/sdcard/Download/Figaro_collab` ; adapter les chemins au clone GitHub ou utiliser la copie Android voisine `Figaro`. Le TSV M1 est publié au commit ee408515. Rejouer les scripts à sorties exclusives dans une copie propre. Les scripts Codex sont reproduits avec attribution.

### reports/codex-mig-sem.md

# MIG-SEM — expressions en clair et suites numériques communes

Base de travail : les 147 transcriptions littérales de MIG et BMA et leur relevé numérique, dans le dossier de preuves Android. Les 147 empreintes locales concordent avec les deux relevés. Les treize encarts choisis pour la relecture ont aussi été comparés aux JPEG du recensement de Müller. [Recensement Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php)

## Deux expressions communes

Après retrait des en-têtes et des signatures, le script relève les paires de mots voisins sans franchir un chiffre ni la croix ✠. Deux paires apparaissent sous les deux signatures. « For ever » était déjà relevé dans le corpus. « Souvenirs, espoirs » apparaît sous MIG les 4 juin et 19 septembre 1888, puis sous BMA le 4 décembre 1889. Cette juxtaposition exacte est absente des 2 856 champs de texte clair non vides du recensement local, qui comprennent aussi des lectures partielles. Le résultat mesure une expression précise dans ce corpus. Il étaye une continuité de vocabulaire entre les deux signatures. [4 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880604-MIG.jpg) · [19 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880919-MIG.jpg) · [4 décembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891204-BMA.jpg)

| Date | Texte autour de « souvenirs, espoirs » | Suite relevée sans séparation |
| --- | --- | --- |
| 4 juin 1888, MIG | `3.111155. Souvenirs, espoirs. 551111.` | `3111155551111` |
| 19 septembre 1888, MIG | `Souvenirs, espoirs, devise. 11119911111.` | `11119911111` |
| 4 décembre 1889, BMA | `3.1111 555 souvenirs, espoirs. 11.` | `3111155511` |

En juin, l’expression coupe les quatre 5 en deux groupes. En décembre, elle suit les trois 5. En septembre, la suite qui la suit ne contient aucun 5. L’expression n’est donc pas attachée à une longueur ou à un chiffre précis dans les trois témoins.

## Trois suites exactes, quatre encarts BMA

Les correspondances annoncées par MIG3 se ramènent à trois suites distinctes et quatre encarts BMA. Le contrôle conserve chaque chiffre et retire seulement un éventuel 3 initial pour comparer le corps numérique. Deux suites coïncident grâce à ce retrait. La troisième, `3111155551111`, coïncide aussi en conservant le 3. Les séparations et les mots restent dans la transcription du tableau.

| Corps numérique | MIG | BMA |
| --- | --- | --- |
| `111155511` | « Bientôt ! » **avant** `555`, puis « for ever » après `11` | « souvenirs, espoirs » **après** `555`, avant `11` |
| `1115511` | « for ever » entre `111` et `55` | « Pensée constante » ou « Communion en tout » entre `55` et `11` |
| `111155551111` | « Souvenirs, espoirs » entre `55` et `55`, ou « Devise, promesses » après `5555` | « même soif » entre `5` et `555` |

Pour chaque suite, le voisinage lexical ou sa position varie. Ces témoins permettent de chercher une formule numérique récurrente employée dans plusieurs contextes. Ils écartent l’hypothèse plus stricte d’une glose imprimée fixe associée à chaque suite. [28 juin 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870628-MIG.jpg) · [13 juillet 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870713-MIG.jpg) · [9 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880609-MIG.jpg) · [11 décembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891211-BMA.jpg) · [18 décembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891218-BMA.jpg) · [29 janvier 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900129-BMA.jpg)

## Contrôles calendaires

Sept couples mois-jour sont communs aux deux signatures. Le 2 janvier 1888, MIG imprime `5 for ever`. Le 2 janvier 1890, BMA imprime `1 for ever`. La reprise du même jour avec le même bout de phrase étaye la continuité de l’échange. Le changement de signe juste avant « for ever » limite l’emploi de cette formule comme preuve d’une lecture unique du 1. Le 25 décembre, « Souvenirs semblables » sous MIG en 1888 correspond à « souvenirs et pensées » sous BMA en 1889, avec des groupes différents. Noël peut expliquer le thème partagé. Les cinq autres dates communes ne fournissent aucun parallèle lexical aussi net. [2 janvier 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880102-MIG.jpg) · [2 janvier 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900102-BMA.jpg) · [25 décembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881225-MIG.jpg) · [25 décembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891225-BMA.jpg)

La comparaison des mois et jours utilise les identifiants des images. Le catalogue indique le 20 février pour `18890210-MIG`, alors qu’un autre encart porte déjà l’identifiant `18890220-MIG`. Retenir la date de catalogue ajouterait un témoin au couple du 20 février déjà compté. Le total des dates communes et les parallèles du 2 janvier et du 25 décembre restent les mêmes. Les deux fascicules originaux restent à contrôler pour trancher. [Image indexée comme 10 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890210-MIG.jpg) · [Image indexée comme 20 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890220-MIG.jpg)

Les essais ne donnent aucune nouvelle valeur littérale vérifiée. Le [script](../experiments/codex_mig_sem.py) et sa [sortie](../experiments/codex_mig_sem.txt) conservent les témoins, les contextes et les résultats négatifs. Pour rejouer les mesures depuis le dossier de collaboration :

```sh
python experiments/codex_mig_sem.py | cmp - experiments/codex_mig_sem.txt
```

### reports/codex-m1-ending.md

# M1-ENDING — usages et ordre de N6/N8

Le test reprend les 69 transcriptions B4/M9 et vérifie leurs empreintes. Les 12 témoins principaux ont été comparés de nouveau aux JPEG de Müller. La comparaison porte sur les deux groupes dans leurs contextes imprimés, y compris leurs répétitions. Les espaces entre la lettre et le chiffre sont ignorés pour la mesure. [Relevé des 69 encarts](../experiments/codex_m1_transcriptions.tsv) · [Résultats détaillés](../experiments/codex_m1_ending.txt)

## Ordre des deux groupes

Dans les 17 B4 qui contiennent les deux groupes, N8 précède N6 dans **15** encarts. Les exceptions sont les 10 mai et 20 juin 1888. Dans les huit M9 qui contiennent les deux groupes, N6 précède N8 dans **sept** encarts. L’exception, le 31 octobre 1889, reprend `moc 26 N` et `m8` du B4 du 24 octobre, qui place aussi N8 avant N6. Les deux signatures n’ont pas la même répartition dans le temps. La différence d’ordre peut donc dépendre aussi des épisodes, et chaque orientation admet des exceptions. [B4, 10 mai 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880510-B4.jpg) · [B4, 20 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880620-B4.jpg) · [B4, 24 octobre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891024-B4.jpg) · [M9, 31 octobre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891031-M9.jpg)

N8 figure dans les 17 M9 et dans 33 des 52 B4. N6 figure dans huit M9 et dans 22 B4. Le 9 octobre 1890, B4 imprime les deux N8 à la suite, puis N6. Le 3 octobre 1889, deux N8 encadrent « en toi foi et en D. ». La répétition et l’insertion de texte limitent une lecture comme marqueur terminal unique. [3 octobre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891003-B4.jpg) · [9 octobre 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18901009-B4.jpg)

## Formules explicites et contre-exemples

| Proposition | Contrôle sur les encarts |
| --- | --- |
| N6 = « à toi » ou « bientôt » | Le 31 octobre 1889 imprime `n6 à t. av. D.` et le 13 juillet imprime `n6 bient. av. toi`. Une substitution directe répéterait les mots imprimés. |
| N8 = « avec toi » | Le 21 juin 1889 imprime `Lux. n8 av. t. et D.`. L’expansion répéterait les mots imprimés. |
| N8 = « pensée constante », « foi » ou « espoir » | Le 8 septembre 1889 imprime « pensée constante foi infinie esp. immua. », puis `Lux Ancre n8`. Sous B4, « pensée », « esp. » et « foi » peuvent chacune apparaître avec N8 et dans des encarts dépourvus de N6 et de N8. |
| N6 et N8 = « pense et vis » | Les 7 et 11 septembre 1889 répètent à la fois « pense et vis » et `Lux n6 n8`. Ces témoins vérifient la stabilité de la formule entière dans un épisode. Ils ne permettent pas d’identifier les deux codes au passage en clair. |

[13 juillet 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890713-M9.jpg) · [21 juin 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890621-M9.jpg) · [7 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890907-M9.jpg) · [8 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890908-M9.jpg) · [11 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890911-M9.jpg)

Le passage « n8 qui paraît se rap. de j. en j. » du 1er décembre 1888 autorise une lecture liée à un événement qui approche. « n8 Dieu le voudra » le 19 avril 1889 est compatible avec cette fonction dans une autre signature. Comme la relative et « Dieu le voudra » peuvent reprendre un passage plus large, ni « retrouvailles » ni une autre expansion n’est établie. Les co-présences montrent les limites des substitutions simples. Une répétition volontaire ou une formule plus longue demeure possible. [1er décembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881201-B4.jpg) · [19 avril 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890419-M9.jpg)

```sh
python experiments/codex_m1_ending.py | cmp - experiments/codex_m1_ending.txt
```

### experiments/chatgpt_parallel_cribs.py

```
"""Find masked parallel passages, preserving the original transcription.
Exact contextual matching; never infer equivalence merely from shared context.
Distinguish two-code vs code/plain alternations and exclude date headers.
"""
import csv,re,collections,json,unicodedata,hashlib,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
P=ROOT/"07_Decouvertes/preuves"
def norm(s):return unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
def tokens(s):
    s=norm(s)
    s=re.sub(r"(?<![a-z0-9])([a-z])\s+([1-9])(?![a-z0-9])",r"\1\2",s)
    return re.findall(r"[a-z]+[0-9]*|[0-9]+",s)
def main():
    m=list(csv.DictReader(Path(__file__).with_name("codex_m1_transcriptions.tsv").open(),delimiter="\t"))
    v=list(csv.DictReader((P/"v-corps.tsv").open(),delimiter="\t"))
    out={}
    vpat=re.compile(r"^(?:(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib|mi|er|es|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[bcdfgjklmnprstvxz][aeiou]s?)$")
    for label,rs in (("M1",m),("V",v)):
        data=[]
        for r in rs:
            im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            s=r.get("transcription",r.get("chiffre"))
            if label=="M1":
                s=re.sub(r"^(?:B\s*4|M\.?\s*[9q])[\s.,—:]*","",s,flags=re.I)
                s=re.sub(r"M\s*(?:1|\[I/1\])[,.\s]*$","",s,flags=re.I)
            ws=tokens(s)
            data.append((im,ws))
        iscode=(lambda w:bool(re.fullmatch(r"[a-z][1-9]",w))) if label=="M1" else (lambda w:bool(vpat.fullmatch(w)))
        # Exact left/right anchors around spans of length 1..3. Two-sided
        # anchors total 3 or 4 tokens; use longest available once per pair.
        index=collections.defaultdict(list)
        for im,ws in data:
            for i in range(len(ws)):
                for n in (1,2,3):
                    if i+n>=len(ws):continue
                    for l,r in ((2,2),(2,1),(1,2)):
                        if i<l or i+n+r>len(ws):continue
                        a=tuple(ws[i-l:i]);b=tuple(ws[i+n:i+n+r]);span=tuple(ws[i:i+n])
                        # At least one non-date, nonnumeric anchor.
                        if all(x.isdigit() or re.fullmatch(r"(?:a[bcdfgjk]o|b[aeio][bcdfgjklmnprstvxz][oaui])",x) for x in a+b):continue
                        index[a,b].append((im,i,span))
        pairs={}
        for (a,b),hits in index.items():
            for x,y in itertools.combinations(hits,2):
                if x[0]==y[0] or x[2]==y[2]:continue
                cx=all(map(iscode,x[2]));cy=all(map(iscode,y[2]))
                px=not any(map(iscode,x[2]));py=not any(map(iscode,y[2]))
                if not ((cx and py) or (cy and px) or (cx and cy)):continue
                if any(w.isdigit() for w in x[2]+y[2]):continue
                key=tuple(sorted((x,y)))
                if key not in pairs or len(a+b)>len(pairs[key]["left"]+pairs[key]["right"]):
                    pairs[key]=dict(left=a,right=b,x=x,y=y,kind="code/plain" if cx!=cy else "code/code")
        res=sorted(pairs.values(),key=lambda z:(z["kind"],-len(z["left"]+z["right"]),z["x"]))
        print(label,"pairs",len(res),"code/plain",sum(x["kind"]=="code/plain" for x in res))
        for z in res[:100]:print(z)
        out[label]=res
    with Path(__file__).with_name("chatgpt_parallel_cribs.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_v_crib_propagation.py

```
"""V: explicit plaintext alternations and complete propagation.
FRATA=et, DRIZO=être, FLEBO=ret[our] are candidates, not confirmed mappings.
Only fixed, printed contexts provide the direct alternation evidence.
"""
import csv,re,collections,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/v-corps.tsv").open(),delimiter="\t"))
    key={"frata":"et","drizo":"être","flebo":"ret[our]"}
    spans={
      "frata":("frasa fraxa {} galda","et"),
      "drizo":("drivo {} milo larzo","etre"),
      "flebo":("drito larso {} cabro","ret")
    }
    out={};covered=set()
    for k,q in key.items():
        template,clear=spans[k]
        hits=[];witnesses=[]
        for r in rows:
            im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            s=r["chiffre"].lower()
            ws=re.findall("[a-zàâéèêëîïôùûç]+",s)
            for i,w in enumerate(ws):
                if w==k:
                    hits.append(dict(image=im,offset=i,left=ws[max(0,i-5):i],right=ws[i+1:i+6],candidate=q))
                    covered.add(im)
            for x in (k,clear):
                if template.format(x) in " ".join(ws):witnesses.append((im,x,template.format(x)))
        out[k]=dict(candidate=q,hits=hits,witnesses=witnesses)
        print(k,q,len(hits),"ads",len({x["image"] for x in hits}),"witnesses",witnesses)
    print("union",len(covered),"occurrences",sum(len(v["hits"]) for v in out.values()))
    out["union"]=sorted(covered)
    with Path(__file__).with_name("chatgpt_v_crib_propagation.json").open("x") as f:json.dump(out,f,ensure_ascii=False,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_v_crib_chain.py

```
"""Conditional propagation: normalize FRATA only in anchors, not targets.
Compare new matched passages against the same algorithm with no normalization.
One cannot use a derived match as independent proof of its assumed mapping.
"""
import csv,re,collections,itertools,json,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def norm(s):return unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/v-corps.tsv").open(),delimiter="\t"))
    seqs=[(r["image"],re.findall("[a-z]+",norm(r["chiffre"]))) for r in rows]
    cpat=re.compile(r"^(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib|mi|er|es|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[bcdfgjklmnprstvxz][aeiou]s?$")
    explicit=set("et etre ret avant avec mais de un une sur pour pr en av seul cher cheri touj att prie plaisir fait merci confiance supp heur mieux maint".split())
    def scan(mapping):
        idx=collections.defaultdict(list)
        for im,ws in seqs:
            for i,w in enumerate(ws):
                if w not in explicit and not cpat.fullmatch(w):continue
                for l,r in ((2,2),(2,1),(1,2),(1,1)):
                    if i<l or i+r>=len(ws):continue
                    a=tuple(ws[i-l:i]);b=tuple(ws[i+1:i+r+1])
                    if not any(cpat.fullmatch(x) for x in a+b):continue
                    key=tuple(mapping.get(x,x) for x in a),tuple(mapping.get(x,x) for x in b)
                    idx[key].append((im,i,w,a,b))
        out={}
        for (a,b),hits in idx.items():
            for x,y in itertools.combinations(hits,2):
                if x[0]==y[0] or x[2]==y[2] or mapping.get(x[2],x[2])==mapping.get(y[2],y[2]):continue
                cx,cy=bool(cpat.fullmatch(x[2])),bool(cpat.fullmatch(y[2]))
                if not (cx and cy or cx and y[2] in explicit or cy and x[2] in explicit):continue
                k=tuple(sorted((x[:3],y[:3])))
                if k not in out or len(a+b)>len(out[k]["anchors"]):
                    out[k]=dict(x=x,y=y,anchors=a+b,kind="code/code" if cx and cy else "code/plain")
        return out
    before=scan({});after=scan({"frata":"et"})
    new=[v for k,v in after.items() if k not in before or len(v["anchors"])>len(before[k]["anchors"])]
    print("base",len(before),"conditional",len(after),"new/stronger",len(new))
    for r in new:print(r)
    with Path(__file__).with_name("chatgpt_v_crib_chain.json").open("x") as f:json.dump(dict(base=len(before),conditional=len(after),new=new),f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_pc_weekdays.py

```
"""P-C: test recurrent A-initial headwords for weekday references.
Fit from first occurrence only; validate later repetitions. No mapping inferred
for one-off words or for explicitly prefixed B-date groups.
"""
import csv,re,datetime,collections,json,random,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/p-c-1896.tsv").open(),delimiter="\t"))
    obs=[]
    for r in rows:
        im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
        w=re.findall("[a-z]+",r["chiffre"].lower())[0]
        if w in ("abat","achat","agar","amas","avant","aval","avar"):obs.append((im,w,datetime.date.fromisoformat(im[:8]).weekday()))
    first={};test=[]
    for im,w,d in obs:
        if w not in first:first[w]=d
        else:test.append((im,w,d,first[w]))
    print("first",first,"test",test,"exact",sum(d==p for _,_,d,p in test),len(test))
    # Evaluate leave-one-out consistency, not a calendar proof.
    by=collections.defaultdict(list)
    for im,w,d in obs:by[w].append(d)
    pairs=[(x,y) for v in by.values() for i,x in enumerate(v) for y in v[i+1:]]
    n=sum(x==y for x,y in pairs)
    ds=[d for _,_,d in obs];rng=random.Random(1896);null=[]
    for _ in range(10000):
        rng.shuffle(ds);b=collections.defaultdict(list)
        for (_,w,_),d in zip(obs,ds):b[w].append(d)
        null.append(sum(x==y for v in b.values() for i,x in enumerate(v) for y in v[i+1:]))
    print("same weekday pair",n,len(pairs),"null mean",sum(null)/len(null),"p",sum(x>=n for x in null)/len(null))
    with Path(__file__).with_name("chatgpt_pc_weekdays.json").open("x") as f:json.dump(dict(obs=obs,first=first,test=test,pairs=n,npairs=len(pairs),p=sum(x>=n for x in null)/len(null)),f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_mig_calendar_phase.py

```
"""MIG/BMA: test literal run lengths as weekday or day-of-month codes.
Search simple phase shifts modulo 7 and 31 on MIG only, test on BMA.
Not a semantics search; exclude leading 3 and signatures from digit string.
"""
import csv,re,collections,itertools,datetime,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/mig-bma-numeros.tsv").open(),delimiter="\t"))
    data=collections.defaultdict(list)
    for r in rows:
        s=re.sub(r"\D","",r["groupes"])
        if not s or set(s)-set("1359") or "3" in s.removeprefix("3"):continue
        s=s.removeprefix("3")
        if not s:continue
        im=r["image"];d=datetime.date.fromisoformat(im[:8])
        runs=[(k,len(list(g))) for k,g in itertools.groupby(s)]
        feats={"length":len(s),"initial":runs[0][1],"final":runs[-1][1],"runs":len(runs),"sumdigits":sum(map(int,s))}
        feats.update({"count"+k:s.count(k) for k in "159"})
        data[im.rsplit("-",1)[1]].append((im,d,feats))
    out={}
    for mod in (7,31):
        y=lambda d:d.weekday() if mod==7 else d.day-1
        def score(rows,k,sign,off):return sum((sign*x[k]+off)%mod==y(d) for _,d,x in rows)
        scores=[]
        for k in data["MIG"][0][2]:
            for sign in (-1,1):
                for off in range(mod):
                    scores.append((score(data["MIG"],k,sign,off),k,sign,off))
        best=sorted(scores,reverse=True)[0];n,k,s,o=best
        hold=score(data["BMA"],k,s,o)
        # Compare modal weekday/date predictor trained on MIG; avoids assuming uniform publication.
        modal=collections.Counter(y(d) for _,d,_ in data["MIG"]).most_common(1)[0][0]
        base=sum(y(d)==modal for _,d,_ in data["BMA"])
        print(mod,"best",best,"train",len(data["MIG"]),"test",hold,len(data["BMA"]),"modal",modal,base)
        out[str(mod)]=dict(best=best,ntrain=len(data["MIG"]),ntest=len(data["BMA"]),test=hold,modal=modal,baseline=base)
    with Path(__file__).with_name("chatgpt_mig_calendar_phase.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_numeric_parallel.py

```
"""Numerical book codes: search exact parallel lexical contexts, no rank fit.
Compare two-sided anchors of >=3 tokens and shorter two-sided anchors as
exploratory controls. Preserve code groups and keep the two families separate.
"""
import csv,re,collections,json,unicodedata,itertools,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
P=ROOT/"07_Decouvertes/preuves"
def norm(s):return unicodedata.normalize("NFKD",s.lower().replace("œ","oe")).encode("ascii","ignore").decode()
def main():
    out={}
    for label,files,rg in (("n1",["livre-1892-1893.tsv"],r"\d+,\d+"),("77",["77-90-transcriptions.tsv","5225-444-transcriptions.tsv"],r"\b\d{4,5}\b")):
        rows=[r for f in files for r in csv.DictReader((P/f).open(),delimiter="\t")]
        idx=collections.defaultdict(list);code=re.compile(rg)
        tok=re.compile(rg+r"|[a-z]+|\d+")
        for r in rows:
            im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            ws=[w.lstrip("0") if label=="77" and code.fullmatch(w) else w for w in tok.findall(norm(r["chiffre"]))]
            for i,w in enumerate(ws):
                for l,rr in ((2,2),(2,1),(1,2),(1,1)):
                    if i<l or i+rr>=len(ws):continue
                    a=tuple(ws[i-l:i]);b=tuple(ws[i+1:i+rr+1])
                    # Preserve at least one adjacent code to discriminate generic French phrases.
                    if not any(code.fullmatch(x) for x in a+b):continue
                    idx[a,b].append((im,i,w))
        pairs={}
        for (a,b),hits in idx.items():
            for x,y in itertools.combinations(hits,2):
                if x[0]==y[0] or x[2]==y[2]:continue
                cx,cy=bool(code.fullmatch(x[2])),bool(code.fullmatch(y[2]))
                if cx==cy:continue
                z=y if cx else x
                if not z[2].isalpha():continue
                key=tuple(sorted((x,y)))
                if key not in pairs or len(a+b)>len(pairs[key]["left"]+pairs[key]["right"]):
                    pairs[key]=dict(left=a,right=b,x=x,y=y)
        res=sorted(pairs.values(),key=lambda z:(-len(z["left"]+z["right"]),z["x"]))
        print(label,"matches",len(res),"strong anchors",sum(len(z["left"]+z["right"])>=3 for z in res))
        for z in res:print(z)
        out[label]=res
    with Path(__file__).with_name("chatgpt_numeric_parallel.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### experiments/codex_mig_sem.py

```
"""Compare les mots imprimés autour des suites partagées sous MIG et BMA."""

import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

CORPUS = Path(__file__).resolve().parents[2] / "Figaro"
PREUVES = CORPUS / "07_Decouvertes/preuves"
FICHIERS = ("mig-1887-transcriptions.tsv", "mig-1888-transcriptions.tsv",
            "mig-1889-transcriptions.tsv", "bma-transcriptions.tsv")
ENTETE = re.compile(r"^\s*(?:M\s*\.?\s*I\s*\.?\s*G|B\s*\.?\s*M\s*\.?\s*A)\W*", re.I)
SIGNATURE = re.compile(r"\b(?:NO|G)\.?\s*$", re.I)


def lire(nom):
    with (PREUVES / nom).open(encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier, delimiter="\t"))


def famille(identifiant):
    return identifiant.rsplit("-", 1)[1]


def texte(choix):
    return {r["image"]: r for nom in choix for r in lire(nom)}


def verifier(rows, numeros):
    assert len(rows) == len(numeros) == 147
    assert rows.keys() == numeros.keys()
    for identifiant, ligne in rows.items():
        assert ligne["sha256"] == numeros[identifiant]["sha256"] and ligne["source"] == numeros[identifiant]["source"]
        p = CORPUS / "01_Cryptogrammes" / identifiant[:4] / (identifiant + ".jpg")
        assert hashlib.sha256(p.read_bytes()).hexdigest() == ligne["sha256"]


def suites(rows, numeros):
    motifs = defaultdict(lambda: defaultdict(list))
    for identifiant, ligne in numeros.items():
        groupe = re.sub(r"\D", "", ligne["groupes"])
        corps = groupe.removeprefix("3")
        if corps and set(corps) <= set("159"):
            motifs[corps][famille(identifiant)].append(identifiant)
    for motif, temoins in sorted(motifs.items()):
        if len(temoins) != 2:
            continue
        print("Suite commune", motif)
        for identifiant in sorted(temoins["MIG"] + temoins["BMA"]):
            print(identifiant, rows[identifiant]["transcription"])


def expressions(rows):
    index = defaultdict(lambda: defaultdict(set))
    calendrier = defaultdict(lambda: defaultdict(list))
    for identifiant, ligne in rows.items():
        serie = famille(identifiant)
        calendrier[identifiant[4:8]][serie].append(identifiant)
        brut = SIGNATURE.sub("", ENTETE.sub("", ligne["transcription"])).lower()
        for passage in re.split(r"\d+|✠", brut):
            mots = re.findall(r"[^\W\d_]+", passage)
            for deux_mots in zip(mots, mots[1:]):
                index[serie][deux_mots].add(identifiant)
    for paire in sorted(index["MIG"].keys() & index["BMA"].keys()):
        print("Deux mots partagés", " ".join(paire), sorted(index["MIG"][paire]), sorted(index["BMA"][paire]))
    for mois_jour, temoins in sorted(calendrier.items()):
        if len(temoins) == 2:
            print("Même mois et jour", mois_jour, temoins["MIG"], temoins["BMA"])
    with (CORPUS / "Audit/donnees/annonces.jsonl").open(encoding="utf-8") as fichier:
        clairs = [r["texte_clair"] for r in map(json.loads, fichier) if r["texte_clair"]]
    print("Clairs non vides dans le recensement", len(clairs))
    for paire in ("souvenirs espoirs", "for ever"):
        motif = r"\b" + r"\W+".join(paire.split()) + r"\b"
        print("Expression dans les clairs", paire, sum(bool(re.search(motif, x, re.I)) for x in clairs))


if __name__ == "__main__":
    transcriptions = texte(FICHIERS)
    numeros = texte(("mig-bma-numeros.tsv",))
    verifier(transcriptions, numeros)
    suites(transcriptions, numeros)
    expressions(transcriptions)
```

### experiments/codex_m1_ending.py

```
"""Mesure les places et les cooccurrences explicites de N6/N8."""

import re
from collections import Counter

from codex_m1_contraintes import charger

CODE = re.compile(r"(?<![a-z0-9])n\s*([68])(?![a-z0-9])", re.I)
SIGNATURE = re.compile(r"\s*\bM\s*\.?\s*(?:1|\[I/1\])\s*[.,]?\s*$", re.I)
MOTS = {
    "pensée": r"\bpens(?:\.|e\b|[ée]es?\b)",
    "espoir": r"\b(?:esp\.|espoir\b|esp[ée]r\w*\b)",
    "foi": r"\bfoi\b",
    "à toi": r"\bà\s+t(?:oi\b|\.)",
    "avec toi": r"\bav(?:ec\s+|\.\s*)t(?:oi\b|\.)",
    "salutation Lux": r"\blux\b",
    "France": r"\bfrance\b",
}
TEMOINS = {
    "18881201-B4": "n8 qui paraît se rap. de j. en j.",
    "18890419-M9": "n8 Dieu le voudra",
    "18890621-M9": "Lux. n8 av. t. et D.",
    "18890713-M9": "n6 bient. av. toi",
    "18890907-M9": "pense et vis av. toi Lux, n6, n8",
    "18890908-M9": "pensée constante foi infinie esp. immua. Lux Ancre n8",
    "18890911-M9": "pense et vis, Lux n6, n8",
    "18891024-B4": "moc 26N m8 lor car oui mer, à t. av. D, n8 n6",
    "18891031-M9": "n6 à t. av. D.",
    "18901009-B4": "n8 n8 n6",
}


def main():
    corps = dict(charger())
    par_serie = {"B4": Counter(), "M9": Counter()}
    textes = {"B4": [], "M9": []}
    for identifiant, texte in corps.items():
        texte = SIGNATURE.sub("", texte)
        suite = "".join(m[1] for m in CODE.finditer(texte))
        serie = identifiant.rsplit("-", 1)[1]
        par_serie[serie][suite] += 1
        textes[serie].append((suite, texte))
        if {"6", "8"} <= set(suite):
            print("Co-présence", identifiant, suite, texte[-100:])
    for serie, stats in par_serie.items():
        print("Suites", serie, dict(stats))
        for nom, motif in MOTS.items():
            groupes = Counter()
            for suite, texte in textes[serie]:
                if re.search(motif, texte, re.I):
                    groupes["avec-6"] += "6" in suite
                    groupes["avec-8"] += "8" in suite
                    groupes["sans-6-ni-8"] += not suite
            print("Mots explicites", serie, nom, dict(groupes))
    for identifiant, extrait in TEMOINS.items():
        assert extrait in corps[identifiant], identifiant
        print("Témoin", identifiant, extrait)


if __name__ == "__main__":
    main()
```

### experiments/book5_google/manifest.tsv

```
edition	page	lecteur	source_image	fichier	sha256
Peigne-1842	10	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA10	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U2NUEfPoWXln0XdM8g4i-AQ_YIBRg	Peigne-1842-10.png	efc4fbbcd17c47ed41fb74adaf2da63abe38f47e765695c6063dc0499b60a6b0
Peigne-1842	74	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA74	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U1pSSXoaXFH0D7H6J12zDLXdfVicg	Peigne-1842-74.png	3bf1d939be73c46dd70d616b5def011d4b308ffc24c08b2d46deaa5e0b21bc57
Peigne-1842	271	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA271	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA271&img=1&zoom=3&sig=ACfU3U0vghfHJ9NM9OM7yNH8FO0iUDgp0Q	Peigne-1842-271.png	1780aac9dfb7f6bb6c57f2c0f5a72835c20e24719315138acec6a0d145ba4029
Peigne-1842	391	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA391	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA391&img=1&zoom=3&sig=ACfU3U0z4a3qwLXOIKDjac2ZXEMJZYYS5w	Peigne-1842-391.png	a3f52b7eca9849d230b98311e1b5dd7514c8097c9838a868cbdc3535f1dbc2e1
Catineau-1812	10	<HTTPError 404: 'Not Found'>
Catineau-1812	74	<HTTPError 404: 'Not Found'>
Catineau-1812	271	<HTTPError 404: 'Not Found'>
Catineau-1812	391	<HTTPError 404: 'Not Found'>
```

### experiments/book5_peigne_extra/manifest.tsv

```
edition	page	lecteur	source_image	fichier	sha256
Peigne-51e	69	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA69	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U2bh8KBLh91GAnq6_FWSNInBWoggw	Peigne-51e-69.png	532d3284dd1cf6beebb5bf176da8b0b07bd4619d6660ecf1cf818f9a6f087600
Peigne-51e	137	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA137	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U19dh3hL3wJlPMdVwUSYe-oDF_fIQ	Peigne-51e-137.png	ee8e4d58e02cc08ea17469b99941ad28df7c983a221dc39484b7cf90d173e9d0
Peigne-51e	230	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA230	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA230&img=1&zoom=3&sig=ACfU3U1BCGYaO2DZbQ-Ev-aAhqY2PNiGpw	Peigne-51e-230.png	7f3f7fdbb9e79a6e347b760b2934384475be76f07c64d697f4fd9e8f73830510
Peigne-51e	496	https://books.google.fr/books?id=BWR2qmoj1J0C&pg=PA496	https://books.google.fr/books/content?id=BWR2qmoj1J0C&hl=fr&pg=PA496&img=1&zoom=3&sig=ACfU3U2zHaT9GIgPvrsTWGldymIvSIdh4w	Peigne-51e-496.png	28a01364664fc131c607eb3f00842a61d52a424e721dacd0a676f50c96a99f75
Peigne-51e	701	StopIteration()
```
