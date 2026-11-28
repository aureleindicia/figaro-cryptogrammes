# Série V, 12 septembre 1896 : BIGN/BIJO, deux objections matérielles à la numération B/17 universelle

**Nouvelle vérification sur un crypto-encart original**, 28 novembre 2026. Image historique `1896/18960912-V.jpg`, **54 332 octets**, SHA-256 `9a70034f31a19b3f405811bd16f57248a2c51f27441344ffc094163ff437b6c5`, effectivement consultée visuellement via Chat On Steroids Core. Début diplomatique : **`V Ago bign bijo larpo nula larjo rufa larso ...`**. Les deux graphies finales sont **N** et **O**. Aucune correction OCR ni emendation typographique n'est autorisée comme preuve. Source du fac-similé : `https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960912-V.jpg`.

## Épreuve déterministe de la clé structurelle déjà publiée

Le programme `v_out_of_grammar.py` lit les **55 lignes**, dont 54 annonces V, du TSV historique gelé `v-corps-source-20261128.tsv` (12 965 octets, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`). Il cherche **tous** les mots de quatre lettres de forme `B[AEIO][BCDFGJKLMNPRSTVXZ][A-Z]`, sans filtrage sur les rangs déjà annotés. Résultat GitHub Actions `46157316153` **réussi** : **50** candidats matériels, dont **48** conformes à l'alphabet B/17 et **deux exceptions**, précisément `BIGN` et `BIJO`, toutes deux le 12 septembre. JSON exact `v-grammar-results-46157316153.json` archivé au commit `f5a714d0e8284555f190c17cb42f4317ae457e52`.

La règle B/17 (consonnes `BCDFGJKLMNPRSTVXZ`, paliers A/E/I/O, finales O/A/U/I) n'est donc **pas universellement applicable à toutes les formes B ressemblantes** dans ces 54 annonces. Le succès antérieur `48/48` reste exact mais portait sur les 48 mentions **déjà annotées** et conformes; il ne doit pas être interprété comme `50/50` ni comme validation indépendante de la valeur sémantique des rangs.

| Graphie authentique du 12 septembre | Rang ordinal voisin sous la règle antérieure | Statut |
|---|---|---|
| `BIGN` | `BIGU = 38` (une lettre différente) | Conjecture rétrospective, non lecture |
| `BIJO` | `BIJU = 39` (une lettre différente) ; également `BAJO = 5` à une lettre | Deux voisins à distance 1 : `39` non imposé |

Le calendrier de la série place ces groupes entre **BIFU=37** imprimé le 11 septembre et **BILU=41** imprimé le 15 septembre. Cela motive l'hypothèse que les nombres manquants **38** et **39** auraient été visés avec des finales fautives, mais le mécanisme historique exact ne permet pas de trancher entre coquille d'imprimerie, variante alphabétique, code distinct et chaîne hors grammaire. **Ne pas remplacer `BIGN` par `BIGU` ni `BIJO` par `BIJU` dans les données originales.** Les rangs 38 et 39 restent non confirmés.

## Conséquences expérimentales

- **Réfuté** : codeur B/17 à finales strictement déterminées appliqué sans exception à chaque mot B de la forme de quatre lettres dans les 54 V.
- **Conservé dans son domaine** : 48 codes B sur 50 formes candidates restent compatibles avec la règle, et les en-têtes B ordonnés et renvois secondaires matériellement vérifiés ne sont pas invalidés.
- **Non démontré** : correction typographique de deux finales sur le même encart; réinterprétation de BIJO en rang 39; valeur lexicale de BIGN/BIJO; mode de chiffrement des groupes FRATA/DRIZO/FLEBO.
- **Prédiction extérieure inchangée** : BODI→53 en position d'en-tête (gelée sur `main` aux commits `df5c88d9...` et `6e84dc64...`). Le 25 septembre 1896 demeure sans fac-similé BODI accessible; une requête officielle IIIF ciblée a renvoyé **HTTP 403** le 28 novembre à 15 h 56 (heure de Paris), sans contournement.

Il faudrait maintenant une **règle indépendante** qui prédise *avant inspection* pourquoi la finale N ou O remplace U dans ces cas, ou une source externe donnant une correspondance littérale/rechiffrement exact. À défaut, ce sont des objections importantes, non des déchiffrements.

**Mesures** : run `46157316153`, CPU utilisateur réel **0,02 s**, RSS maximale **17 820 Kio** sur GitHub Actions, aucun Python scientifique Android. Compteur historique **295** maintenu ; `lectures.jsonl`, VTA, quarantaines, exclusions, réservations, manifeste V3 et snapshots inchangés.
