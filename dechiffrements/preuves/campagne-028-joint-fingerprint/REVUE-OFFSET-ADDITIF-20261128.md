# Campagne 028 — additions décimales avec retenue sur une étiquette à neuf chiffres permis

**Expérience nouvelle sur un mécanisme non couvert par les substitutions positionnelles précédentes**, 28 novembre 2026. Script `digit_additive_offset.py`, GitHub Actions `46157443153` **réussi**. Archive JSON `digit-additive-results-46157443153.json` au commit `ad1afa2b919383129ef5832f17d59d020222f1a4`. Les sources transcrites sont inchangées : `5225-444-transcriptions.tsv` 2 572 octets SHA-256 `07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a` ; `77-90-transcriptions.tsv` 6 300 octets SHA-256 `910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68`.

## Modèle historique explicite et certificat mathématique

Hypothèse ciblée : chaque code significatif `C` à **cinq chiffres** vient d'une étiquette de dictionnaire source `S` utilisant **uniquement 1 à 9**, et d'une **addition constante avec retenues**, `C = (S+k) mod 100000`. La clé `k` peut être propre à chaque annonce mais reste constante **dans** l'annonce. On ne suppose **aucune valeur lexicale de S**, ni que toutes les combinaisons 1..9 correspondent réellement à une entrée historique : les **9^5 = 59 049** possibilités sont autorisées pour être volontairement permissif. La famille des clés est entièrement testée : `k=0..99999`, soit **100 000 clés** par annonce.

Les ensembles de clés compatibles avec chaque token sont représentés par des rotations exactes de vecteurs binaires 100 000 bits et intersectés pour tous les codes de l'annonce. Le vérificateur teste directement les équations sur des paires (code, clé) de contrôle ; pour les modèles impossibles, il construit un noyau contradictoire *minimal par inclusion* (sans garantir une cardinalité minimale), vérifié après suppression de n'importe lequel de ses codes.

## Résultat des 32 annonces numériques (316 occurrences, 253 tokens à cinq chiffres significatifs)

| Annonce authentique | Codes à cinq chiffres | Clés additives constantes possibles |
|---|---:|---:|
| 3 juillet 1879, 5225 | 14 | **191** |
| 10 juillet 1879, 5225 | 10 | **1 960** |
| 17 juillet 1879, 5225 | 10 | **302** |
| 24 juillet 1879, 5225 | 10 | **693** |
| 31 juillet 1879, 5225 | 17 | **66** |
| 17 juillet 1886, 90 | 25 | **0** |
| 28 août 1886, 77 | 17 | **0** |

Au total, **2 annonces excluent formellement** toute clé d'addition constante à cinq chiffres sur cet alphabet-source, **27 autres avec au moins un token** conservent au moins une clé de cette famille, et **3 annonces ne contiennent aucun code à cinq chiffres significatifs**, donc n'apportent aucune contrainte. Le fait de survivre à ces seules conditions nécessaires **n'identifie pas Brachet**, n'atteste aucune entrée, et ne fournit aucun mot clair.

Les deux contradictions exactes sont celles des **17 juillet** et **28 août 1886**, déjà matérielles pour les exclusions 9→10. Ici l'argument ne se limite pas à une substitution sans retenue : il explore **toutes les additions décimales à retenue** dans le domaine. Les noyaux contradictoires contiennent chacun **10 codes distincts** et figurent dans le JSON source. La contradiction du 17 juillet est stable sous la correction imprimée `64325→64835` puisque les noyaux sélectionnés n'emploient ni `64325` ni `64835`.

## Limitations et prochaine valeur discriminante

Sont encore possibles : **clé différente par token**, additions dépendant de la position ou d'un état, codebook renuméroté, autre alphabet numérique, coordonnées page/rang/colonne, homonymes, renvois et reblocages. Aucun des 191 offsets survivants au 3 juillet n'est une **clé historique confirmée**; le contrôle prioritaire est de sélectionner et geler une règle commune d'un seul émetteur puis de la confronter à un autre jour et aux quatre occurrences de `69536`, sans décréter les cribs ATTENDRE/VENIR/SAMEDI vrais.

**Mesures GitHub Actions : CPU utilisateur 1,11 s ; RSS maximale 17 932 Kio**. Aucun Python scientifique Android, aucun accès Kaggle ni modification du catalogue `lectures.jsonl`. **295 déchiffrements confirmés inchangés.**
