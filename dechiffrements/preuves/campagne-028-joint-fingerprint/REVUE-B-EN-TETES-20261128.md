# V 1896 — en-têtes B chronologiques et références secondaires

Résultat de la continuation du 28 novembre 2026, GitHub Actions `46155209010` **réussi**. Ce test affine et **ne contredit pas** la réfutation précédente du compteur global strict `46154763234` : il distingue le premier groupe B des groupes B supplémentaires de chaque encart. Hypothèse examinée sur les annotations historiques déjà transcrites, pas un texte clair indépendant.

## Mécanisme exact testé

Sur les 55 entrées de `v-corps.tsv`, dont 54 annonces V, 37 contiennent au moins un code B de forme `B + palier A/E/I/O + consonne BCDFGJKLMNPRSTVXZ + finale O/A/U/I`. Le code `v_rank_base17.py` donne un numéro entier exact entre 0 et 67. On impose dans chaque encart : (i) premier code B = rang primaire, (ii) les autres codes B sont des rangs secondaires, sans forcer une signification lexicale, (iii) succession des premiers rangs dans l'ordre des dates, non décroissante.

**Observations mesurées :**

| Propriété | Résultat |
|---|---:|
| Annonces avec au moins un B codé | **37** |
| Occurrences totales B dont le rang est annoté | **48** |
| Occurrences supplémentaires après le premier B | **11** |
| Diminutions entre en-têtes successifs | **0** |
| Rang secondaire inférieur au rang primaire de sa notice | **0** |
| Répétitions d'en-tête successives | **1** : `BINU=43` (16 et 17 septembre) |

La série des **premiers rangs** va de BAFO=3 (7 août) à BOJI=56 (27 septembre), sans baisse. Les 11 valeurs supplémentaires sont toujours supérieures ou égales au premier rang de leur encart. Les 48 mentions, prises toutes comme de nouveaux numéros d'annonce, sont au contraire non monotones : BIZU=50 (11 septembre) apparaît avant BILU=41 (15 septembre), et BIVU=48 avant BIMU=42 dans le même encart. Les deux tests sont compatibles parce qu'ils **ne portent pas sur le même objet**.

Les deux images du 11 et du 15 septembre ont été contrôlées directement, source originale et empreintes dans `REVUE-B-RANGS-NONMONOTONES-20261128.md`. Le premier rang est un candidat raisonnable de marqueur d'en-tête/de référence ordinale, pas une preuve que les valeurs secondaires renvoient à des messages passés ou futurs; il peut s'agir de renvois dans un dictionnaire numérique.

## Prédiction externe BODI positionnelle gelée

Le document `PREREGISTER-BODI-HEADER-20261128.md` a été publié au commit `6e84dc6424f93e170ca780fa577aec01c49f4774` **avant toute nouvelle consultation du fac-similé BODI**. La règle préexistante BODI=53 est publiée au commit `df5c88d9b7cde99de2907611e1a1277341a3b2ba`. Prédiction : une annonce BODI authentique du **25 septembre 1896** devrait présenter **BODI comme premier B**, rang 53, entre BOCI=52 (23 septembre) et BOFI=54 (26 septembre), si c'est réellement la même famille chiffrée.

Le 25 septembre, l'archive locale contient d'autres annonces mais **aucun fac-similé identifié BODI**, et la tentative historique ALTO de récupération a reçu HTTP 403. La présence de l'annonce, son ordre d'impression et l'identité de son auteur restent non contrôlés ici. La date de la cible BODI n'est pas nouvelle et son existence était déjà mentionnée avant cette campagne. **Ne pas déclarer la prédiction corroborée** parce que l'interpolation chronologique paraît naturelle.

## Réplicabilité et portée

Source `v-corps-source-20261128.tsv` 12 965 octets, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`. Code `v_primary_b_headers.py`, workflow GitHub Actions `46155209010`, résultats complets `v-primary-results-46155209010.json` archivés au commit `2da876dbc95d85daf780ed8bb22ef7d076d96a3a`. CPU utilisateur 0,02 s, RSS maximale **17 564 Kio** sur runner indépendant, aucun calcul scientifique Android.

Confiance élevée : formule d'encodage B, non-décroissance des 37 premiers rangs, ordre des 11 codes secondaires, authentification matérielle des voisins et exceptions examinés. Confiance insuffisante : valeur sémantique du rang, statut de l'annonce BODI 25/09, identification de la clé lexicale, attribution des correspondants, nouveau passage littéral déchiffré. 295 confirmations inchangées.
