# V 1896 — réfutation du compteur strictement croissant (sans réfuter la numération B)

Suite de la reconstruction B/17 ; 28 novembre 2026. **Résultat négatif discriminant sur le mécanisme historique, pas sur l'algorithme de codage**. Source gelée `v-corps-source-20261128.tsv`, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`. Script `v_rank_order.py` et résultat `v-order-results-46154763234.json`; run GitHub Actions `46154763234` réussi; résultat archivé au commit `8dad14645714cbf8dc221d7964f2019ccbef9ceb`.

Dans les **48 occurrences** de codes B dont l'annotation de rang était déjà disponible, le modèle strict « chaque code B est le prochain numéro d'annonce, croissant dans l'ordre d'impression » est contradictoire : il existe **2 diminutions consécutives**, ainsi que **16 inversions** sur l'ensemble des paires ordonnées. Le chiffre de 16 dépend de la convention d'ordre chronologique des annonces et de lecture gauche-droite à l'intérieur de chacune; il ne représente pas une estimation statistique de la fréquence des erreurs historiques.

| Témoin | Passage imprimé | Rangs décodés |
|---|---|---|
| 11 septembre 1896 | `Afo bifu ... bitu bizu ...` | `37,47,50` |
| 15 septembre 1896 | `Ago bilu bivu ... bimu ...` | `41,48,42` |

Deux contre-exemples déterministes : **50→41** entre le 11 et le 15 septembre (rang −9), et **48→42** dans le même encart du 15 septembre (rang −6). Ces groupes ont été lus directement sur les images, sans OCR comme preuve.

| Fichier image | Octets | SHA-256 |
|---|---:|---|
| `18960911-V.jpg` | 51 914 | `652d1a3b4986ae2cb4264d0f0626897720cb4ccf5b2ba6f580fe5db7275d16b5` |
| `18960915-V.jpg` | 39 629 | `2ee18ca586fca8f9c8ee9422cbb12938f5700da5a3c976e901baeeee69af7179` |
| `18960917-V.jpg` | 39 922 | `eb31f2ea1e4771ebfcb484a5a22c4a52b2a9ec02dfe299cc9765e4c9bc5b01f7` |

Le troisième cliché contrôle une autre annonce contenant `binu bipu` (rangs 43/44), et ne constitue pas un nouveau texte clair. Les images proviennent de `https://www.apprendre-en-ligne.net/crypto/Figaro/1896/`, avec les noms de fichier indiqués.

Le système réversible base 17 de `v_rank_base17.py` demeure exactement compatible avec les 48 annotations de rang. En revanche, il peut s'agir d'entrées réutilisables d'un index, de références à des messages passés ou futurs, ou d'un procédé de numérotation plus complexe; **la valeur opérationnelle du rang n'est pas établie**. Il serait abusif de décrire `BODI=53` comme la preuve d'une 53e annonce consécutive. L'inférence publiée `BODI→53` reste une **prédiction formelle de codage**, en attente du fac-similé du 25 septembre 1896 et d'une validation d'appartenance indépendante.

CPU utilisateur 0,01 s, RSS maximal 17 280 Kio, calcul GitHub Actions indépendant, aucun Python Android. **Confiance élevée** : contre-exemples visuels du modèle de compteur strict et règle d'encodage sur le corpus annoté. **Confiance insuffisante** : sémantique du rang, identité du répertoire, transferts hors de V et nouveau clair littéral. Catalogue 295 inchangé.
