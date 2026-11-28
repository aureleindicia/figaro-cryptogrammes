# V 1896 — reconstruction de l'alphabet ordinal B (17 consonnes, 4 paliers)

Date : 28 novembre 2026. **Résultat : mécanisme de codage de rang réversible et transférable, validé conditionnellement sur toutes les 48 mentions déjà annotées; aucune traduction lexicale nouvelle.** Corpus source `v-corps.tsv` ancien, copie intégrale à l'identique UTF-8 `v-corps-source-20261128.tsv`, **12 965 octets**, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`. Source enregistrée sur `main` au commit `08fcd7ceb45e55faffa5ae04e959face35ef970e`; le fichier original Android n'est pas modifié.

## Règle explicite, aller-retour déterministe

Pour un groupe de quatre lettres de forme **BVCF** (`B` initial, voyelle de palier `V`, consonne ordinale `C`, voyelle finale `F`) :

- consonnes ordonnées `BCDFGJKLMNPRSTVXZ` (17 valeurs de rang 0 à 16) ;
- voyelles du deuxième caractère `A,E,I,O` (paliers 0 à 3) ;
- voyelles du dernier caractère : `O,A,U,I` respectivement pour les paliers `A,E,I,O` ;
- calcul **n = 17 × index(voyelle deuxième) + index(consonne troisième)**, dans l'intervalle exact 0..67 ;
- inverse : `B + voyelle_au_rang(n//17) + consonne_au_rang(n%17) + voyelle_finale_du_palier`.

Ce modèle est une représentation ordinale reproductible, pas un dictionnaire de mots français. Il attribue `BAFO=3`, `BAZO=16`, `BEBA=17`, `BEZA=33`, `BIBU=34`, `BIZU=50`, `BOBI=51`, `BOCI=52`, `BOFI=54`, `BOJI=56`. Les caractères ont été normalisés uniquement en majuscule/minuscule pour les contrôles. Aucune approximation par distance d'édition ni substitution opportuniste de lettres n'a été appliquée.

### Validation rétrospective complète sur les annotations disponibles

`v_rank_base17.py` a été exécuté par GitHub Actions `46154538720` (succès), sans Python Android. Il vérifie l'empreinte SHA-256 **exacte** de la source, parcourt les 55 annonces dont les 54 V, lit toutes les paires de champs historiques `groupes_b` / `rangs_b`, teste les 68 inversions possibles, et trouve **48/48 correspondances exactes**, couvrant **45 rangs distincts** (rangs min 3, max 56), sans contradiction dans le domaine des annotations. Les 55 lignes correspondent à 54 V et un témoin `18961015-A` qui ne contribue pas aux paires B.

Ce résultat confirme qu'une formule compacte explique les rangs déjà **annotés**; les rangs de construction n'étaient pas secrets et ce n'est pas une validation hors échantillon de la signification historique. Les 12 rangs jamais annotés dans l'intervalle 0..56 sont 0,1,2,29,38,39,40,45,46,49,53,55. L'absence de rang 53 et 55 dans ce corpus ne démontre pas qu'ils étaient absents des journaux.

### Prédictions préenregistrées

**Avant toute nouvelle consultation du fac-similé BODI**, la prédiction `BODI → 53` a été publiée au commit **`df5c88d9b7cde99de2907611e1a1277341a3b2ba`**. La date de l'annonce cible `BODI`, 25 septembre 1896 page 6, était déjà connue du corpus et une précédente tentative ALTO avait reçu HTTP 403 (workflow 46150491428). La prédiction est **arithmétiquement déterminée** par les voisins connus `BOBI=51, BOCI=52, BOFI=54, BOJI=56`; elle reste **non vérifiée matériellement sur BODI**. Une deuxième prédiction non vérifiée dérivée de la formule est `BOGI → 55`.

Le répertoire Android `/download/Figaro/01_Cryptogrammes/1896` contient des images datées 25/09 identifiées `18960925-Jean.jpg` et `18960925-MmeParis.jpg`, mais **pas** de fichier `18960925-BODI.jpg`; cela ne prouve rien quant à la présence ou l'absence de l'annonce dans le journal complet. Ne pas contourner les restrictions HTTP 403 de Gallica, ni annoncer un succès de contrôle de BODI.

### Quatre voisins vérifiés sur les fac-similés

Les reproductions `https://www.apprendre-en-ligne.net/crypto/Figaro/1896/` ci-dessous ont été ouvertes visuellement et leurs empreintes récupérées séparément avec `sha256sum`, sans OCR comme preuve.

| Fichier | Mot imprimé pertinent | Octets | SHA-256 |
|---|---|---:|---|
| `18960922-V.jpg` | `V. Bobi heur flego miro frapa mieux maint.` | 27 591 | `319b30fd4ff1da6a93914a97ec7384025085cc7e324708c89a1f3144e87692f3` |
| `18960923-V.jpg` | `V. Boci driso flego avant flebo nyvro erco.` | 23 497 | `9bb6d8da4b32b34e5bbfed71c878b824339060572efd1b0e9f6a1a9a89dfaf72` |
| `18960926-V.jpg` | `V. Bofi larpo nouv pr aff Erdo frata larzo.` | 25 525 | `8bb7da3cabd72880c504f27c3ff4da45daaad82e3abea4066cba7918ca1962e4` |
| `18960927-V.jpg` | `V. Boji larmo apo cacro esbo flego une sec erco fraxa galda tout frava larvo.` | 38 713 | `795985556150c5a80028d369d3c3e4c4be7d5e046f1bcf214ab323fab9384618` |

La récurrence de `flego, larpo, frata, erco` et du marqueur V lie matériellement ces quatre images à la famille déjà sélectionnée. L'existence d'un 53e message demeure une hypothèse conditionnelle à l'identification du BODI extérieur.

### Périmètre, incertitudes et prochaines falsifications

Une clé **structurelle partielle** est reconstruite pour les groupes de type BVCF de cette série; elle est vérifiable sans texte attendu et réutilisable sur toute autre inscription possédant le même alphabet. Elle **ne déchiffre pas** les groupes sémantiques `FRATA/DRIZO/FLEBO/ATT/MIVO` ni un seul passage nouveau en français. `BOGI=55` et `BODI=53` sont des prédictions de rang, pas des mots clairs. Une table chronologique peut être un compteur de correspondance et non un répertoire lexical.

Falsifications indépendantes recommandées : (i) retrouver l'annonce BODI du 25 septembre 1896 par voie documentaire légitime et lire sa signature exacte; (ii) trouver d'autres groupes BVCF hors des 55 annoncés et tester la valeur prédite par la formule gelée sans recalibrage; (iii) comparer les rangs aux numéros de lettre ou de message imprimés en clair, si des échanges externes historiques existent. **Aucune modification de `lectures.jsonl`, du compteur 295, des exclusions ou des quarantaines.**

## Reproductibilité et mesures

GitHub Actions `46154538720`, moteur `v_rank_base17.py`, sortie intégrale `v-rank-results-46154538720.json` archivée sur `main` au commit `fddceb3a4073e97ac6deffc879d963f39622c533`. CPU utilisateur réellement mesuré `0,02 s` et RSS maximale `17 444 Kio`. Le modèle donne 48/48 annotations, 45 rangs distincts; on ne doit pas interpréter ce ratio comme estimation probabiliste hors échantillon de la vraie clé.
