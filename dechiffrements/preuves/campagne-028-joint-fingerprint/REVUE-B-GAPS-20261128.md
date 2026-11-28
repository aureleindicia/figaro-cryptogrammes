# V 1896 — les seconds codes B comblent les lacunes d'en-tête (certificat matériel)

Revue du 28 novembre 2026. **Résultat de mécanisme structurel**, sans nouveau clair lexical ni validation de BODI. Run GitHub Actions `46156151020` **réussi** ; script `v_gap_references.py`, résultat JSON `v-gap-results-46156151020.json` archivé sur `main` au commit `ce4eae047099a0c85ac7e9038c00e425370e78cc`. Source originale `v-corps.tsv` / copie de travail, **12 965 octets**, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`. Toutes les observations statistiques viennent des **annotations déjà connues**, sans construction d'un crib français.

## Distinction contrôlable : premiers groupes et groupes secondaires

Sur les 48 mentions B annotées, il existe **37 premiers groupes** (36 rangs distincts) et **11 groupes secondaires** (11 rangs distincts). Neuf des 18 valeurs absentes de la succession des **rangs primaires** apparaissent comme groupes secondaires : **13, 20, 26, 27, 35, 42, 44, 47, 50**. Les deux autres rangs secondaires, **30 et 48**, existent aussi en tête d'une annonce. L'union des 48 occurrences B couvre 45 rangs distincts sur l'intervalle 3..56; les **neuf valeurs absentes après réunion** sont **29, 38, 39, 40, 45, 46, 49, 53 et 55**. Aucun groupe B secondaire n'a un rang inférieur au primaire de son propre avis.

### Cinq cas de fermeture immédiate, sans interpolation

Dans les cas suivants, tous les rangs sautés entre l'en-tête de l'annonce courante et celui de la suivante sont déjà **imprimés comme groupes secondaires dans l'annonce précédente** :

| Date précédente | En-tête et secondaires du premier avis | En-tête du suivant | Rang(s) sauté(s) mais effectivement imprimé(s) |
|---|---|---|---|
| 18 → 19 août 1896 | `BASO=12, BATO=13` | `BAVO=14` | 13 |
| 25 → 26 août | `BEDA=19, BEFA=20` | `BEGA=21` | 20 |
| 1 → 3 septembre | `BEMA=25, BENA=26, BEPA=27` | `BERA=28` | 26,27 |
| 9 → 10 septembre | `BIBU=34, BICU=35` | `BIDU=36` | 35 |
| 15 → 16 septembre | `BILU=41, BIVU=48, BIMU=42` | `BINU=43` | 42 |

Six autres écarts entre en-têtes ne sont **pas** entièrement expliqués par les secondaires de l'avis précédent (notamment 28→30 où manque 29, 37→41 où manquent 38–40, et 52→54 où manque 53). Il est interdit de prétendre à une série intégralement reconstituée.

## Contrôle diplomatique de huit fac-similés

Huit images ont été effectivement ouvertes et lues visuellement dans cette intervention; les tailles et SHA-256 ont été obtenus sur les originaux locaux avec `sha256sum`, sans OCR probant. Source des reproductions : `https://www.apprendre-en-ligne.net/crypto/Figaro/1896/`, suivie du nom exact du fichier.

| Fichier 1896 | Lecture diplomatique pertinente | Octets | SHA-256 |
|---|---|---:|---|
| `18960818-V.jpg` | « V Abo baso bato supp ... » | 41 923 | `cb4a2b9351339bdbca3b5826a09a59436870440ddde51e7981ffe924c7d8883d` |
| `18960819-V.jpg` | « V Aco bavo et flero ... » | 36 519 | `2a703b9da1ec146b85001b9fe76bff0fbb83d341ad187603cc579adf19f2c2d8` |
| `18960825-V.jpg` | « V Abo beda befa larpo ... » | 40 660 | `ac50f494f5717131271e6c43fca94258d69c2b095b230e7c522d5c85c4e34d0d` |
| `18960826-V.jpg` | « V Aco bega dribo ... » | 37 244 | `8caed7e371db664a30616574c2a448b33b4f7676d7665d717e61032a224cd46e` |
| `18960901-V.jpg` | « V Abo bema bena bepa et flero ... » | 37 175 | `7c9baa7c33032f8edabd962d9b38e6857b3745d32e5eb5dc30fac11f2ceb33e7` |
| `18960903-V.jpg` | « V Ado bera larpo ... » | 37 445 | `1cfacacecf02f1dfd16531640578dc98af2a6cd10c66fc2ac227cf95ca3332fb` |
| `18960909-V.jpg` | « V Aco bibu bicu larvo mais ... » | 39 425 | `b79a375c61bc249455074b673ad6b615c8376a9911e38d36563dda8811496457` |
| `18960910-V.jpg` | « V Ado bidu larto touj ... » | 42 722 | `05c009a4f8b34b34264096c03ec81b612aeeacddf54f92420e8e8c3079e8bced` |

Les quatre transitions ci-dessus sont donc **matériellement corroborées sur huit photos**, sans se fier uniquement aux rangs annotés. Les deux images des 15–16 septembre n'ont **pas été nouvellement contrôlées** lors de cette intervention : la cinquième transition est une contrainte du TSV préexistant.

## Interprétations concurrentes et prédiction extérieure

Le motif est compatible avec un **numérotage de plusieurs unités dans une même annonce** : le premier groupe B indiquerait le début du lot, les suivants des unités complémentaires, puis l'annonce suivante continuerait la séquence. Il reste compatible avec des références anticipées, un index privé et certains renvois, sans démontrer quelle unité est numérotée. Il est incompatible avec « **chaque annonce ne peut contenir qu'un seul numéro B** » puisque plusieurs en ont deux ou trois, et avec « **tout numéro B doit être strictement croissant à chaque occurrence** » (réfutation indépendante du run 46154763234).

Une valeur B secondaire peut apparaître avant de devenir en-tête : `BIVU=48` est imprimé le 15 septembre puis premier B le 20 septembre. Ce comportement impose de conserver les **références anticipées** comme mécanisme concurrent, et empêche l'identification automatique des secondaires à des notices exclusivement passées.

**Prédiction gelée préalablement** : `BODI→53` en position de premier groupe B dans une annonce du 25 septembre 1896, sous hypothèse d'appartenance, commits `df5c88d9b7cde99de2907611e1a1277341a3b2ba` et `6e84dc6424f93e170ca780fa577aec01c49f4774`. Le 53 reste absent des 45 rangs attestés dans le corpus. Une recherche de source officielle BnF/RetroNews/collections publiques ne nous a pas livré ici l'image BODI; le précédent accès ALTO avait renvoyé HTTP 403. Ce manque ne doit être ni comblé par interpolation fictive ni qualifié de réfutation de BODI.

## Validation et limites

CPU utilisateur GitHub Actions **0,01 s**, RSS maximale **17 444 Kio**, script de comptage déterministe; aucune nouvelle charge scientifique Android. Le protocole est rétrospectif sur le corpus déjà transcrit. Les 55 encarts V, l'image externe V/A16, les hypothèses FRATA/DRIZO/FLEBO et les 295 confirmations demeurent conservés. **Nouvelle clé de structure partielle sur les rangs B ; aucun clair littéral indépendant ni rechiffrement lexical.**
