# Anbie 1882 — sensibilité ordinale exacte sur 18 couples voisins, sans cribs nouveaux

Date : 28 novembre 2026. **Résultat ciblé et reproductible, non déchiffrement**. Source gelée `ordinal-results-46150425709.json` SHA-256 `4dcf86157197e9d69ecb231bd43d0e255c30b40781a14b426f4efb0d9270f90c`; modèle réutilisé à l'identique depuis `ordinal_classes.py`. Scripts et tests antérieurs `46150425709`, `46153065763`, `46153594565` **non relancés**. Nouvelle expérience `joint_ordinal_neighbors.py`, workflow **`46156783991` réussi**, résultats `joint-neighbors-results-46156783991.json` archivés au commit `070d28f4ed5e46cbfa364803366566d1356dfdc0`.

## Sélection gelée, sans français plausible

On fixe l'ancienne paire auxiliaire `DRANCS/LIGNE` et on choisit automatiquement, parmi les **1 337** candidats individuels `CNAOIT` et **10 718** candidats `NBSOE` déjà présents dans les sorties gelées, les premier et dernier voisins alphabétiques à **une seule lettre modifiée** par position. Aucun dictionnaire français, aucune correction de V imprimé, aucun ALICE/HENRI, ni ajustement après voir les résultats.

Cela produit **8** variantes de `DRANCS` avec `LIGNE` maintenu, et **10** variantes de `LIGNE` avec `DRANCS` maintenu, soit **18 couples distincts**. Ils sont testés dans les deux mécanismes survivants `leave_conflict_unlabelled` et `single_N_alias`, au moyen du même CSP de classes alphabétiques disjointes et du même compteur exact d'affectations que lors du calcul initial.

## Résultat quantifié

| Domaine de changement | Couples contrôlés | Incompatibles au CSP exact | Admettent au moins une complétion |
|---|---:|---:|---:|
| Une lettre de CNAOIT, NBSOE fixé | 8 | **2** | 6 |
| Une lettre de NBSOE, CNAOIT fixé | 10 | **3** | 7 |
| **Total par modèle** | **18** | **5** | **13** |

Les deux modèles survivants sont d'accord sur **les mêmes cinq exclusions**, bien que le nombre de complétions possibles diffère fortement. Les cinq couples exclus sont :

- `GRANCS / LIGNE` (contradiction déjà connue, retenue comme contrôle positif de la réfutation) ;
- `DRGNCS / LIGNE` ;
- `DRANCS / LBGNE` (ancienne exclusion confirmée, non comptée comme clair) ;
- `DRANCS / LIBNE` ;
- `DRANCS / LIGNB`.

Les deux premières exclusions déjà connues ne sont pas de nouvelles découvertes littérales. **Trois exclusions au moins constituent de nouveaux contrôles voisins exacts dans cette sélection, mais pas des traductions.** Les treize autres couples admissibles ne sont pas certifiés comme de vrais messages français : ils satisfont seulement les règles conditionnelles du système ordinal.

Des exemples de sensibilité, avec nombre de complétions `leave_conflict_unlabelled` / `single_N_alias` :

| Couple auxiliaire | Complétions exactes |
|---|---:|
| `DRGNCS / LIGNE` | 0 / 0 |
| `DRZNCS / LIGNE` | 938 / 4 394 |
| `DRANCS / LIBNE` | 0 / 0 |
| `DRANCS / LIZNE` | 69 512 / valeur exacte dans JSON |
| `ZRANCS / LIGNE` | 52 496 / 158 976 |

Les valeurs montrent que la **position** et la lettre choisie ont un effet discriminant considérable, même à distance de Hamming un. Ceci justifie d'utiliser des certificats globaux ciblés sur des étiquettes externes indépendantes plutôt que d'énumérer naïvement les **4 390 866** paires survivant au filtre nécessaire. Il serait incorrect d'extrapoler 5/18 à l'ensemble des couples : la sélection est délibérément locale autour de DRANCS/LIGNE, et aucun clair attesté externe n'a servi au calibrage.

## Domaine historique et conservation

Les deux annonces d'avril 1882, les **24 concordances sur 25**, le V de `MNOEV` réellement imprimé, la contradiction N→O/N→V, les 53 résultats 027 et les quarantaines restent intégralement préservés. Le modèle permet l'exception N→O/V uniquement dans `single_N_alias`. Les candidates `DRANCS`, `LIGNE`, `GRANCS` sont des chaînes de contrôle de mécanisme, non des mots nouvellement décodés.

**CPU utilisateur réel : 0,48 s**, RSS maximale **23 732 Kio** sur GitHub Actions, aucun Python scientifique Android. Aucune modification du compteur historique : **295 déchiffrements confirmés**. La validation décisive requiert toujours une valeur claire externe ou un échange historique permettant un rechiffrement indépendant.
