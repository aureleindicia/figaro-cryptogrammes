# Campagne 028 — quatre triples de correspondances Brachet historiques, mais aucune clé confirmée

**Date : 28 novembre 2026.** Étude des deux véritables annonces `18860721-90.jpg` et `18860731-90.jpg` et des entrées du *Dictionnaire chiffré* de Brachet, édition originale **Garnier 1851**, Google Books volume **`b6NAAAAAcAAJ`**. Ce rapport est append-only, ne modifie aucun des 295 déchiffrements confirmés.

## Provenance et préenregistrement

- La sélection `21 juillet → 9 derniers groupes significatifs` provient d'une optimisation **rétrospective** de la segmentation des codes. Le script `numeric_change_points.py`, CI `46160107572`, trouve **deux segments** pour cette annonce : `28211` seul, puis neuf codes à cinq chiffres sur une clé additive constante, sous le surensemble très permissif de numéros Brachet imprimables dans `12111..51851` sans chiffre zéro. **270 clés** restent, aucune entrée lexicale n'est utilisée à ce stade. JSON `numeric-change-points-results-46160107572.json`, commit `cfa2160e8176f9d6e03c3adaef53db671bc0a590`.
- Test de transfert gelé : exiger que la même clé décode **deux codes chiffrés distincts** `69536` et `69521` du **31 juillet 1886**, en respectant le domaine numérique de l'édition physique. `numeric_segment_transfer.py`, CI `46160212338` réussi, **264/270** clés survivent. JSON `numeric-segment-transfer-results-46160212338.json`, commit `9ce00013526686b459ea67723fb17bec1bf2147f`.
- Parmi les 264 clés, **quatre** donnent des **paires de mots complets tous deux présents** dans le TSV matériel Brachet gelé, pages 276–277. Ce choix est déjà influencé par la sélection ancienne des pages `SUPPLIER/SURANNÉE` ; il ne constitue donc **pas une sélection aveugle**.
- **Avant la nouvelle inspection de page 281**, les quatre clés et trois nouveaux codes à tester ont été gelés au commit **`fa49e2fe53c22b4757a66a7f280f4083a47370e6`** dans `PREREGISTER-1886-JUL21-BRACHET-4KEYS-20261128.md`.

## Quatre paires connues et une troisième lecture matérielle nouvelle

| Clé additive k | Code 69521 : entrée réelle préexistante | Code 69536 : entrée réelle préexistante | Numéro de source prédit pour 70119 | Lecture effectivement contrôlée sur page 281 |
|---:|---|---|---:|---|
| **21543** | 47978 SUPPOSITION | 47993 SURANNÉE | **48576** | **TIÈDE**, adjectif |
| **21544** | 47977 SUPPOSER | 47992 SURANNÉ | **48575** | **TIC**, masculin |
| **21547** | 47974 SUPPORTABLEMENT | 47989 SURABONDANT | **48572** | **THÈSE**, féminin |
| **21550** | 47971 SUPPLIQUE | 47986 SUPRÊME | **48569** | **THÉSAURIS-**, préfixe imprimé, **non mot complet** |

L'image originale `/download/Figaro_collab/experiments/book11_brachet_extra/Brachet1851-281.png` a été ouverte et inspectée visuellement **après** ce gel, sans utiliser de lecture OCR comme preuve. **75 949 octets**, SHA-256 `2f2c218c2a8796540a859d1da35ebaefb70d4270aa0fe57788d073b78c2ce274`. La page 280 contiguë a également été ouverte pour contrôler la continuité de la numérotation : **81 381 octets**, SHA-256 `b28d3344b4b6e220ddbcf4c470a0987a805501257174fb055ac4525a2deeec6a`. Source originale : `https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA281`.

**Trois correspondances de noms complets, plus une entrée tronquée, sont donc matériellement constatées** au nouveau code `70119`. Les correspondances ne deviennent pas des déchiffrements, même si les égalités `(S+k)%100000=C` s'appliquent exactement : l'ouvrage est dense en entrées alphabétiques, et les quatre valeurs sont sélectionnées après recherche parmi 264 clés en utilisant des pages du **même dictionnaire**.

## Contrôles diplomatiques et contradictions contextuelles

Le fac-similé du **21 juillet** montre réellement : `... j 69536 qu. 3019. v 9129 1023 d m. 70119.` L'image a été ouverte à nouveau uniquement pour confronter les quatre nouveaux candidats à la ponctuation. SHA-256 ancien et inchangé `02f53b96038ce346d8986b7760e03332bcd333277308e2bbcafbca6c5744409e`.

Le fac-similé du **31 juillet** montre `... si v. pas 69536 38101 j. 4513 anc 69521 et part.s ...`, source SHA-256 `13dd691fbb65b325958b6effbffdc83787449482089cc8d3ce277dbaa5558780`. La proximité des deux codes est **relative** : `38101 j.4513 anc` les sépare. On ne peut pas inférer un lien grammatical direct sans respecter les champs non chiffrés.

Dans le texte du 21 juillet, `j 69536 qu.` ne s'accorde **pas naturellement** avec SURANNÉE, SURANNÉ, SURABONDANT ou SUPRÊME si `j` est une abréviation de *je* et si `69536` représente un seul mot grammatical autonome. Cependant, le télégramme emploie des abréviations et peut omettre des auxiliaires, de sorte que cette incompatibilité est un **contre-indice contextuel, pas une réfutation mathématique**.

À la fin, `d m. 70119` ne distingue pas TIÈDE, TIC, THÈSE et THÉSAURIS- de façon rigoureuse. En particulier `THÉSAURIS-` est un **préfixe de dictionnaire** et ne doit pas être publié comme mot entier.

Deux autres nouvelles valeurs **préenregistrées mais pas encore inspectées matériellement** restent `64835 → 43292/43291/43288/43285` et `43802 → 22259/22258/22255/22252` selon les clés respectives. Il est interdit de sélectionner après coup leur meilleure signification.

## Contrôles numériques, mesure et décision

Le schéma applique une clé additive fixe pour les neuf derniers groupes significatifs du 21 juillet, puis exige la même clé pour le couple du 31 juillet. La vérification est déterministe et exacte sur les étiquettes numériques avec chiffres 1..9, mais l'identification aux **entrées imprimées** n'est complète que pour les cinq groupes historiques matérialisés dans les fenêtres déjà disponibles. Des numéros transformés peuvent être de faux emplacements faute de contrôle des pages entières, et la date du changement de clé n'est pas établie historiquement.

- CI `46160107572` : CPU utilisateur **2,12 s**, RSS maximale **22 296 Kio** ; **32 annonces**, **253 tokens significatifs**, **87 segments minimaux** au total sous la convention retenue. La segmentation n'est pas unique.
- CI `46160212338` : CPU utilisateur **0,07 s**, RSS maximale **20 540 Kio** ; **264 clés** restent au contrôle par deux codes distincts.
- Contrôle périodique antérieur `46159496155` : périodes fixes **1–4** impossibles sous les bornes numériques Brachet, CPU **0,43 s** / RSS **147 560 Kio** ; aucune inférence sur les clés changeant librement.

**Décision : nouvelles valeurs littérales *candidates et conditionnelles*, aucune clé identifiée, aucun clair confirmé.** Le test possède maintenant de vrais mots-source matériels supplémentaires mais manque d'un lien indépendant entre le sens des mots et les annonces ainsi que d'un rechiffrement de toutes les entrées réellement attestées. L'objectif prochain doit être un témoin lexical ou physique **hors des pages déjà sélectionnées**, plutôt que la maximisation rétrospective des correspondances.
