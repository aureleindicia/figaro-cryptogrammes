# Anbie — exclusions globales sur les mots réservés (28 novembre 2026)

**Résultat nouveau, validé sur GitHub Actions :** `46153065763`, job `141003678759` (success); source `joint_reserved_filter.py`, sortie complète `joint-results-46153065763.json` archivée au commit `20f29d06a38400c6f9cedd2c7fcbcb706950d107`. Source originale gelée `ordinal-results-46150425709.json`, SHA-256 `4dcf86157197e9d69ecb231bd43d0e255c30b40781a14b426f4efb0d9270f90c`, workflow origine `46150425709`, commit origine `697bcea71aee3fb1db533c2b6d2aed25f9ef5f21`.

## Contrainte globale formalisée

Pour un clair proposé à chaque position, soit `P(l)` l'ensemble des symboles chiffrés dont la classe devrait contenir la lettre claire `l`. Une assignation unique de classes disjointes exige `|P(l)|≤1` pour toute lettre claire; variante `single_N_alias` autorise **uniquement** `P(N)={O,V}` comme exception. Un exposant non nul `m` sur un symbole chiffré `c` exige une lettre claire unique à la position ordinale `(c,m)`. Ce sont des conditions **nécessaires, non suffisantes** : la compatibilité des ordres alphabétiques, des tailles de classes et de tous les groupes d'entraînement n'est pas certifiée par ce filtre.

Les deux groupes `CNAOIT` et `NBSOE` sont des **messages imprimés connus**, non des témoins à clair indépendant. Les listes de candidats individuels proviennent du modèle ordinal 027/026 et contiennent 1337 et 10718 chaînes respectivement. Les hypothèses de clair de construction restent conditionnelles; le V de MNOEV n'est pas corrigé, et aucun crib ALICE ou HENRI n'est imposé.

## Résultat quantifié

| Modèle restant | Couples indépendants | Rejetés par contraintes globales | Subsistent après filtre nécessaire |
|---|---:|---:|---:|
| leave_conflict_unlabelled, alphabet croissant, non marqués indéterminés | 14329966 | **9939100** | **4390866** |
| single_N_alias, alphabet croissant, non marqués indéterminés | 14329966 | **9939100** | **4390866** |

Cela exclut **69,3588526 %** des combinaisons par contradiction nécessaire, et conserve **30,6411474 %**. Ce taux est un pourcentage d'hypothèses conditionnelles, **pas** une probabilité que la vraie clé soit correcte. Les 10 autres variantes du calcul initial restent exclues sous leurs règles déclarées; ce filtre ne constitue pas un nouveau test d'elles.

Les deux mots auxiliaires GRANCS et LIGNE, chacun compatible individuellement, sont incompatibles ensemble : la lettre claire G devrait se trouver dans les deux classes chiffrées C et S. La paire DRANCS/LBGNE satisfait les **conditions nécessaires** mais n'est **pas certifiée** en tant que témoin ordinal complet, ni un candidat français plausible. 1337 candidats CNAOIT et 10718 NBSOE conservent au moins un partenaire après ce filtre : la réduction concerne les **couples conjoints**, pas encore les listes individuelles.

## Vérification et portée

Les deux variantes ont été parcourues entièrement sur les listes gelées du run antérieur. Runtime Python sur GitHub Actions, non Android : durée de l'algorithme 161,616 s, CPU utilisateur mesuré `/usr/bin/time -v` 161,49 s et RSS maximale 19 304 Kio (mesure `resource` 19 176 Kio). Aucun calcul d'images ou OCR. Les résultats restent à affiner par contraintes ordinales exactes *conjointes* et témoins à clair externe, sans ajuster a posteriori les correspondances. Aucun nouveau clair confirmé; catalogue 295 inchangé.

**Prochain test réellement discriminant :** soumettre des paires issues d'un clair historique indépendant à un vérificateur de classes complet avec certificat d'affectation/rechiffrement; ne pas relancer l'énumération des listes individuelles identiques. La paire GRANCS/LIGNE est une réfutation conditionnelle, pas une traduction.
