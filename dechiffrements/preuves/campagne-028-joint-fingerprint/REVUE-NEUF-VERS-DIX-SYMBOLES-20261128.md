# Numérique 028 — exclusion des substitutions positionnelles à neuf chiffres dérivées du Brachet

**Nouvelle exclusion mathématique déterministe sur les 32 annonces numériques authentiques (316 occurrences)**, sans aucune conjecture de texte clair. Run GitHub Actions `46155328745` réussi; code `digit_symbol_rank.py`, résultat `digit-symbol-results-46155328745.json`, commit d'archive `cc3e58711e6bc4f505d0fff1126daa1856e77131`. Cela complète sans répéter la simple exclusion des codes Brachet imprimés non transformés `digit_alphabet_gate.py`.

## Modèle historique borné

Brachet 1851 (exemplaire `b6NAAAAAcAAJ`), pages matérielles 276–277 et autres fenêtres indexées, possède une numérotation sur chiffres 1 à 9, sans glyphe zéro. Les modèles testés ici transforment des **étiquettes sources de cinq chiffres** de cet alphabet par une permutation fixe des cinq positions et/ou une substitution déterministe fixe (éventuellement différente pour chaque position) : pour chaque position de sortie j,

`chiffre_j = f_j(chiffre_source_{permutation(j)})`

avec au plus **9 valeurs distinctes possibles** à l'entrée de `f_j`. L'ensemble de sortie de chaque `f_j` contient donc **au plus neuf symboles**, même si ses fonctions ne sont pas injectives. La même borne est valable si les clés changent entre 1879 et 1886 mais restent fixes *à l'intérieur de chaque période*. Il est inutile d'énumérer 5! permutations ou toutes les tables `f_j` : c'est une obstruction par le principe des tiroirs.

## Résultat matériel sur les codes observés

Sources authentiques `campagne-026-affine-historique/5225-444-transcriptions.tsv` (2572 octets, SHA-256 `07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a`) et `77-90-transcriptions.tsv` (6300 octets, SHA-256 `910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68`). La correction imprimée « Le 17 lis 64835, non 64325 » du 19 juillet 1886 est retirée des *tokens chiffrés*, mais conservée comme preuve d'erratum, et le 17 juillet est corrigé en `64835`. Aucun zéro de tête artificiel de 1879 n'est conservé dans les chiffres significatifs.

| Groupe chronologique | Tokens totaux | Codes comportant cinq chiffres significatifs | Nombre de symboles distincts, positions 1 à 5 |
|---|---:|---:|---|
| 1879, séries 5225/444 | 95 | **84** | **7, 10, 10, 4, 10** |
| 1886, séries 77/90 | 221 | **169** | **7, 10, 10, 5, 10** |

**Trois positions de sortie (2, 3 et 5) comportent chacun les dix chiffres décimaux 0–9 dans les DEUX sous-corpus historiques indépendants.** Toute transformation positionnelle fixe d'un alphabet source à neuf chiffres, même précédée d'une permutation constante des positions et même avec des substitutions différentes à chaque position, est donc impossible pour **l'ensemble de ces codes significatifs**, dans chaque période prise séparément. Ceci réfute une famille illimitée de clés sous ses hypothèses de forme, pas seulement 151 cas à zéro.

Il n'en résulte **pas** que Brachet a été identifié comme livre source. Sont explicitement non testées : addition modulo10, transformations dépendantes d'une clé variable, permutation changeant selon le mot, expansion/renumérotation de l'ouvrage, tableaux 2→1 ou 1→2 chiffres, coordonnées de pages/rangs/colonnes, homonymes, renvois et tout dictionnaire historiquement différent qui imprime déjà dix symboles. On ne transfère pas cette exclusion au corpus nº1 en coordonnées page,rang, ni au catalogue 295.

## Reproductibilité et limites

Unité du test : 84 codes à cinq chiffres significatifs pour 1879, 169 pour 1886. Script reproductible `digit_symbol_rank.py`, workflow `46155328745`, source JSON `digit-symbol-results-46155328745.json`. CPU utilisateur mesuré `0,01 s`, RSS maximal `17 340 Kio` sur runner distant. Les dates, transcriptions, erratum et bornes de domaine sont gelés; aucun OCR n'est utilisé pour confirmer des mots. Les quelques images des annonces clés 3 juillet 1879, 7 septembre 1886 et quatre occurrences 69536 ont déjà été vues et hachées dans `REVUE-SEPT-TEMOINS-69536-5521-20261128.md`; cette analyse n'affirme pas avoir revu les 32 images.

**Résultat scientifique : réfutation de toute transformation positionnelle fixe 9→10 sur le corpus déclaré; aucun nouveau mot français, aucun répertoire identifié.** La recherche de mécanismes à codebook renuméroté, chiffres ajoutés et coordonnées reste prioritaire.
