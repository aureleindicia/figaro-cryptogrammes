# Campagne 028 — exclusion documentaire du Brachet original 1851 à clé additive commune, pour 69536

**Nouveau résultat négatif physiquement certifié**, 28 novembre 2026. La dernière page originale **301** du *Dictionnaire chiffré, nouveau système de correspondance occulte* (Brachet, Paris, Garnier, 1851), exemplaire Google Books **`b6NAAAAAcAAJ`**, imprime les dernières rubriques **« ZOO (51836) ZZ (51851) »**, suivies de **« FIN »**. Le **plus grand numéro du dictionnaire imprimé est donc 51851**, et non un maximum supposé par extrapolation de capacité.

## Deux folios exacts contrôlés visuellement

| Feuillet original | Indice physique | Octets | SHA-256 |
|---|---|---:|---|
| `Brachet1851-300.png` | `51822 Zigzag` | **46 780** | `5dd4bb4de4e11c778aca8f0451fb05cd25cb97f847e34c161527dc5e57cf73c2` |
| `Brachet1851-301.png` | `51851 Zz-`, puis **FIN** | **24 972** | `048fea81689121795f662ffc8eb37f7670fb8b20cb6a8b658bb434ed322f8bf7` |

Les deux images ont été ouvertes visuellement au sein des sources originales Android autorisées, sans OCR comme preuve. Le dernier feuillet est conservé dans `/download/Figaro_collab/experiments/book11_brachet_anchors/Brachet1851-301.png` et le précédent dans `/download/Figaro_collab/experiments/book11_brachet/Brachet1851-300.png`, sans remplacement. Identifiant de source exacte et entrée publique : `https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA301`. Transcription diplomatique et provenance publiées sur `main` dans `brachet-1851-terminal-diplomatic.tsv`, commit `ee63c5e405fa96a3b145cad9bcfa58d3075d850c`.

## Hypothèse exactement testée — pas toutes les variantes de Brachet

Pour un code imprimé du Figaro `C`, le modèle exige une étiquette originale `S` provenant du Brachet **exact** et une addition décimale **avec retenues** : `C=(S+k)%100000`, avec **la même clé k sur les deux dates** d'un couple d'annonces. On permet par prudence initiale tous les `S` à cinq chiffres dans l'alphabet 1–9, sans présumer une entrée lexicale vraie.

Le script `digit_69536_source_domains.py`, workflow `46157713304` réussi, avait préalablement calculé, à partir de toutes les autres occurrences significatives des mêmes annonces et sans crib lexical, les ensembles possibles de la source de `69536` :

| Dates et signatures | Nombre de clés additives survivantes avant borne matérielle | Plus petit numéro-source admissible | Plus grand admissible | Relation au maximum 51851 |
|---|---:|---:|---:|---|
| **03/07 + 24/07/1879**, série 5225 | **36** | **72449** | 93499 | Tous au moins **20598** au-delà |
| **21/07 + 31/07/1886**, série 90 | **160** | **68946** | 99193 | Tous au moins **17095** au-delà |

Le JSON complet des **196 numéros conditionnels** a été archivé avant confrontation avec le folio terminal : `digit-source-domain-results-46157713304.json`, commit `1d7f13e7bdb36a61151d92c868130fe555e10ff6`.

## Certificat froid indépendant

Le programme `brachet_terminal_exclusion.py` reprend de zéro l'énumération des **100 000** clés additives sur les codes significatifs de **chaque paire de dates** (22 codes uniques pour le couple 1879, 20 pour 1886), avec une boucle arithmétique directe, sans appeler ni réutiliser l'optimisation par bitsets de `digit_69536_source_domains.py`. Il contrôle que les ensembles recalculés sont identiques aux 36 et 160 déjà archivés, puis vérifie, pour chaque numéro-source obtenu, l'inégalité stricte `S > 51851` à partir du maximum imprimé.

Workflow GitHub Actions **`46157888545` réussi**. Résultat archivé `brachet-terminal-results-46157888545.json`, commit **`986d1b7776a5f98f03b22aed86fbea462bc50484`**. Mesures CPU utilisateur **0,28 s**, RSS maximale **17 448 Kio** sur runner indépendant, aucun Python scientifique Android.

### Conclusion exacte

**Réfuté avec confiance élevée** : l'utilisation des numéros **originaux et non renumérotés** du Brachet 1851 avec une **addition unique constante sur chacune des paires** 3/24 juillet 1879 ou 21/31 juillet 1886, si toutes les occurrences significatives des deux notices sont des nombres-source de cinq chiffres à alphabet 1–9.

**Non réfutés** : clé changeant entre les deux dates, clé changeant entre tokens, renumérotation ou suppression d'entrées, autre édition ou autre dictionnaire, opérations interchiffres, chiffres de coordonnées page/rang/colonne, homonymes, renvois et reblocages. Le test ne prouve **aucune valeur littérale** de `69536` et ne suffit pas à rejeter la conjecture VENIR dans tous les mécanismes.

Il s'agit d'une **véritable réfutation historique nouvelle** : elle combine une preuve matérielle sur l'édition exacte, un ensemble de témoins du Figaro et un vérificateur indépendant. Le compteur demeure **295 déchiffrements authentifiés**, `lectures.jsonl` et les réservations/quarantaines demeurent inchangés.
