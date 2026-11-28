# Campagne 028 — contrôles stricts de clé additive, clauses imprimées, deux découpages minimaux du 31 juillet 1886

**28 novembre 2026. Résultat scientifique négatif reproductible, pas un nouveau texte clair.** Ces travaux reprennent les 264 clés du transfert 21/31 juillet, les quatre clés lexicales conditionnelles et la source matérielle Brachet 1851 sans modifier un seul acquis antérieur. Les règles ont été publiées AVANT chaque nouveau calcul : `PREREGISTER-JUL31-ALL-TOKENS-20261128.md` commit `01c51248`, `PREREGISTER-SEMICOLON-KEY-RESETS-20261128.md` commit `cbd6da52` et `PREREGISTER-JUL31-TWO-SIX-CUTS.md` commit `edbc78eb`.

## 1. Validation hors de la paire choisie : les 264 clés s'écroulent sur l'annonce entière

Le code `numeric_all_holdout_transfer.py` a été exécuté sur GitHub Actions `46163483799`, **succès**. L'annonce originale `18860731-90.jpg` comporte **15 occurrences de codes significatifs à cinq chiffres, dont 11 distincts**. Le modèle hypothétique conserve une seule clé `k` du segment de neuf nombres du 21 juillet vers **TOUS** les nombres significatifs du 31 juillet, avec `C=(S+k)%100000`, `S` une étiquette à cinq chiffres **1–9** dans le domaine original du Brachet `12111..51851` (borne basse inférée, borne haute matériellement démontrée).

- 264/264 clés réussissent `38101` initial, 132/264 réussissent aussi `34202`. Les autres `69536, 38101, 69521` ne réduisent pas davantage la liste.
- Le **sixième code** est `12128`, après la proposition imprimée `... et part. s ; serai 12128 ...`. **Aucune** des 132 clés jusque-là survivantes ne produit un numéro-source Brachet valable. Donc **0 clé sur 264** ne survit à la totalité de l'annonce.
- Les quatre offsets précédemment préselectionnés `21543,21544,21547,21550` transforment `12128` en **90585, 90584, 90581, 90578**, tous hors de l'édition physique (dernière entrée **51851**).
- Le contrôle négatif sur les 10 nombres significatifs de 24 juillet 1879 conserve **0** de ces 264 clés. Cette autre annonce n'est pas supposée partager la clé : le résultat n'est qu'un étalonnage.
- Les répétitions de `38101` et `34202` ne sont pas des témoins indépendants supplémentaires.

Archive `numeric-all-holdout-results-46163483799.json`, commit `78d744fd`. **CPU utilisateur 0,02 s ; RSS maximale 20 556 Kio**, runner GitHub Actions. Le contrôle arithmétique (source+clé)%100000=C est exact, mais n'identifie aucun mot véritable.

**Réfuté précisément :** même clé constante sur tout le 31 juillet avec les numéros originaux du Brachet 1851. **Non réfutés :** réinitialisations de clé au sein de l'annonce, autres répertoires, renumérotations ou encodages page/rang/colonne.

## 2. Hypothèse physique : la clé change seulement au point-virgule

L'échec survient juste après un `;`, un indice contextuel séduisant mais déjà connu avant de définir le modèle. Le nouveau test a donc imposé **a priori une clé constante pour chaque clause délimitée par le caractère imprimé point-virgule**, indépendamment des mots. Les autres points abréviatifs ne déclenchent pas de réinitialisation. Programme `numeric_semicolon_clause_keys.py`, GitHub Actions **`46163619674` réussi**.

- Sur les **32 annonces numériques**, **253 codes significatifs**, seulement **13 annonces** sont compatibles avec une clé par clause; **19** ont au moins une clause arithmétiquement impossible dans le domaine original Brachet.
- Le **21 juillet** devient morphologiquement compatible avec le point-virgule imprimé : 3 codes puis 7 codes, avec **521** et **524** clés possibles respectivement. Ceci ne confirme aucun mot, aucune date de changement et aucune identité de clé.
- Le **31 juillet** comporte **six clauses non vides** de tailles **2, 3, 2, 2, 2, 4**. Les nombres de clés par clause sont **16665, 3108, 7780, 0, 18912, 0**. Deux clauses restent impossibles malgré la segmentation fixe selon la ponctuation.
- Les **deux premières clauses ensemble** du 31 juillet admettent **1020** clés dans cette condition morphologique seule, mais les propositions suivantes n'admettent pas une règle universelle de réinitialisation au point-virgule.

Archive `numeric-semicolon-results-46163619674.json`, commit `7e94fca7`; CPU utilisateur **1,65 s**, RSS maximale **21 000 Kio**. Les 19 échecs excluent **ce modèle original exact**, pas une variante à ponctuation mixte ni les dictionnaires avec renvois.

## 3. Énumération de toutes les coupures à six segments : seulement deux mais elles contredisent la ponctuation

Le programme `numeric_six_cut_bracket.py` (GitHub Actions `46163723999` **réussi**) a testé exhaustivement les `C(14,5)=2002` partitions en six segments non vides du 31 juillet et conservé les deux seules compatibles avec des offsets arbitraires par segment :

| Modèle | Frontières par rang de token significatif |
|---|---|
| **Coupures réellement imprimées `;`** | `[2,5,7,9,11]` |
| Survie numérique A | `[5,6,8,12,13]` |
| Survie numérique B | `[5,7,8,12,13]` |

- A ne partage qu'une coupure matérielle, **après le cinquième code**.
- B en partage deux, **après les cinquième et septième codes**.
- Les coupures supplémentaires requises tombent à l'intérieur de propositions que la ponctuation ne sépare pas; il faudrait inventer une autre convention de réinitialisation, avec un coût de complexité supplémentaire.
- Ces deux partitions reposent sur le même alphabet 1–9 et la borne originale Brachet, mais ne fournissent que des **numéros-source mathématiquement admissibles**, pas des mots attestés. Les représentants de clés utilisés dans le JSON servent à vérifier le rechiffrement et ne sont pas des clés historiques candidates.

Archive complète `numeric-six-cut-results-46163723999.json`, commit `d633269b`, avec compte de clés par segment, témoins aller-retour et toutes les coupures. CPU utilisateur **0,13 s**, RSS maximale **19 708 Kio**. **2/2002 n'est pas une p-value de découverte** : le choix du modèle six segments a été motivé par la connaissance de l'annonce, et les candidats étaient déjà filtrés sur les mêmes chiffres.

## 4. Conséquences positives pour la recherche

Ces contrôles opposent maintenant un **contre-exemple exact** à deux stratégies de sauvetage : prolonger sans changement les clés du 21 juillet sur la totalité du 31 juillet, ou réinitialiser mécaniquement une clé à chaque point-virgule. Les répétitions du 31 juillet restent intéressantes pour une table de correspondance, mais aucune ne démontre `69536→VENIR` ni un autre clair.

**Les mécanismes historiquement attestés restent à rechercher par sources indépendantes** : correspondance par pages/lignes, pagination conventionnelle de répertoires, renumérotation, entrées multiples et renvois, et éventuelles clés variables avec indicateur matériel observé. L'analyse de Kerckhoffs (1883) décrit effectivement les livres Brachet et Sittler, avec pagination conventionnelle de ce dernier ; cela autorise une piste de répertoire mais **n'identifie pas** celui des annonces à cinq chiffres. Source : `https://www.petitcolas.net/kerckhoffs/la_cryptographie_militaire_ii.htm`.

Les deux familles numériques restent distinctes (49 notices nº1 / 32 notices 77/90/5225/444, **890 occurrences globales**) ; on ne déduit aucune clé commune du simple parallélisme. Ce rapport ne prétend pas résoudre les 49 notices nº1 : il approfondit le sous-ensemble numérique documenté et garde les contraintes de 388–390 (>40 entrées nécessaires).

**Conclusion** : nouveaux contrôles négatifs exacts, aucun passage littéral indépendant, aucune clé positive identifiée, compteur conservé à **295**. `lectures.jsonl`, exclusions VTA, quarantaines, missions réservées et PAUSE intacts. Pas de calcul scientifique sur Android.
