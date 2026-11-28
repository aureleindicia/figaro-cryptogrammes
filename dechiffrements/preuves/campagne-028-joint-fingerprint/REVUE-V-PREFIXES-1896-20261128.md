# V 1896 — hypothèse de préfixe journalier et concurrence avec compteur de messages

Revue du 28 novembre 2026 ; exécution indépendante sur GitHub Actions `46153872494` **réussie**. Source `v-corps.tsv`, 55 lignes de données dont 54 suffixées `-V`, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`, 12 965 octets. Script `v_weekday_cycle.py`, sortie `v-cycle-results-46153872494.json` archivée au commit `f5308997bd7ce9d522d571538281cd94e5dc9ba0`. Aucun clair et aucune clé lexicale identifiés.

## Hypothèse de préfixe et contrôle chronologique

Le **premier mot seulement** de nombreux encarts V suit un alphabet apparent à six symboles `Abo, Aco, Ado, Afo, Ago, Ajo`. La correspondance initialement examinée est :

| Préfixe | Jour de la semaine (hypothèse) |
|---|---|
| Abo | Mardi |
| Aco | Mercredi |
| Ado | Jeudi |
| Afo | Vendredi |
| Ago | Samedi |
| Ajo | Dimanche |

Dans les annonces antérieures au 15 septembre 1896, **35/35** messages V ayant un de ces six préfixes correspondent exactement au jour de leur date publiée. C'est une régularité descriptive, élaborée en regardant le corpus, **pas** une validation aveugle indépendante. 43 des 54 annonces V comportent l'un de ces préfixes au début; sur tout le corpus sélectionné, 39/43 sont conformes (90,7 %).

Sur les huit annonces porteuses du même alphabet à partir du 15 septembre, **4/8 seulement** conservent la correspondance, et 4/8 la contredisent matériellement. La correspondance simple « première syllabe = jour calendaire » n'est donc **pas universelle**. L'hypothèse concurrente d'un compteur de rang d'émission mod 6, avec jours sans annonce, duplications et groupes alternatifs, est plausible mais non démontrée : 38/42 transitions entre encarts portant ces six préfixes suivent une incrémentation cyclique d'un rang, avec zéro admis pour deux messages du même jour. Les 4 autres transitions sont conservées comme objections.

## Quatre contre-exemples contrôlés sur fac-similés

Les photographies originales ont été ouvertes visuellement et les empreintes obtenues par commande locale légère; les dates de l'annonce proviennent de leurs identifiants historiques, et le jour de semaine est calculé dans le calendrier grégorien.

| Annonce, jour réel | Premier mot imprimé | Jour que prédirait la table initiale | Octets | SHA-256 |
|---|---|---|---:|---|
| 15 septembre 1896, mardi | `Ago` | samedi | 39 629 | 2ee18ca586fca8f9c8ee9422cbb12938f5700da5a3c976e901baeeee69af7179 |
| 30 septembre 1896, mercredi | `Abo` | mardi | 24 704 | 0b9256dfa618c710a9ac12baa580de34d5ffe70eed96d58f973c2fb8a4f0e5eb |
| 3 octobre 1896, samedi | `Afo` | vendredi | 38 539 | e3891911fea713a1f41a9ac55d7e02a525f601d77fa72302e42ded15bd13d129 |
| 4 octobre 1896, dimanche | `Ago` | samedi | 36 061 | a30c548df35eb2124927ed52f4bbcfa8c35239f9ddf60e460c7906557102b897 |

Ces lectures empêchent de corriger les transcriptions pour sauver la table. Les autres premiers mots tels que `Ako`, `tjo`, `Bobi/Boci/Bofi/Boji`, `Dribo` et les messages sans préfixe de ce groupe sont exclus du **domaine déclaré** du test, sans suppression du corpus historique.

## Test prospectif gelé et alternatives

Pour un **nouvel encart V non présent parmi les 54**, relever avant analyse du texte sa date, sa signature et son premier mot. Prédiction du modèle calendaire restreint : si le premier mot est dans les six symboles A, son jour de semaine correspond exactement à la table ci-dessus. Prédiction concurrente : en cas de décalage calendaire, ce premier mot avance surtout selon la séquence Abo→Aco→Ado→Afo→Ago→Ajo avec possibles messages manquants; exiger cependant une règle explicite du nombre de sauts **avant** confrontation.

Les deux mécanismes restent non identifiés comme chiffrement effectif; les successions de publication et de jour sont confondues dans la première période. On ne déduit **aucune valeur lexicale de AGO**, qu'il soit préfixe ou présent dans l'ancienne annonce externe V/A16 `FRATA ATT AGO MIVO`. V/A16 ne devient pas un nouveau clair par cette observation. Aucune hypothèse FRATA/DRIZO/FLEBO n'est promue, ni aucune des 295 lectures confirmées modifiée.

## Reproductibilité et limites

Source et résultats sur `main`, Python distant via GitHub Actions ; CPU utilisateur `0,02 s`, RSS maximal `17 992 Kio`. Le découpage chronologique au 15 septembre a été conçu rétrospectivement après observation des dates; le 35/35 n'a pas de p-valeur inférentielle. **Statut : mécanisme de préfixe temporel candidat, au domaine limité; contre-exemples authentiques; pas de déchiffrement**.
