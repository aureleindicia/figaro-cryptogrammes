# Dictionnaire Gallian (1874) et annonces Nᴱ

Le dictionnaire attribue des mots, des formes du verbe, des locutions et des nombres à des groupes de trois lettres. Les correspondants peuvent remplir les cases laissées libres à la fin. Viaris reproduit le mode d’emploi et les variantes proposées par Gallian dans le chapitre « Dictionnaires littéraux en vente dans le commerce », p. 13–16 de la section sur les systèmes monogrammatiques. [Édition de Gallian](https://books.google.fr/books?id=d0kIDWY86PEC) · [Traité de Viaris](https://www.apprendre-en-ligne.net/crypto/bibliotheque/PDF/De_la_cryptographie.pdf)

## Index OCR

Le script traite en parallèle les folios PA1 à PA202 de l’archive locale. Il repère l’alignement des groupes dans chaque colonne, récupère certains groupes par leur rang entre deux ancres et écarte les collisions. Chaque ligne conserve le folio, la position dans l’image originale, la lecture brute du groupe et la méthode d’attribution. Les définitions multilignes et les tableaux de conjugaison peuvent être tronqués ou mal lus.

```sh
python dechiffrements/indexer_gallian.py \
  audit/sources/bibliographie/codes/Gallian-1874-facsimiles.zip \
  audit/sources/bibliographie/codes/Gallian-1874-index-ocr.tsv
python dechiffrements/essai_gallian.py \
  audit/sources/bibliographie/codes/Gallian-1874-index-ocr.tsv
```

L’index local contient 13 448 groupes sur 197 folios. L’OCR reconnaît directement 10 187 groupes et leur rang en restitue 3 261. L’empreinte SHA-256 du TSV produit avec Tesseract 5.5.4 et Pillow 13.0.0 est `eb815f59f5a7cb68f9b7532cd8cab687c2f0db1e01c74ff9d3c497c322c8fa20`. Les six groupes déjà lus visuellement pour la série V ressortent avec le sens attendu. L’index retrouve également les sens « prendre », « votre », « disposition » pour `OEX THB GAI`, les trois groupes obtenus par le décalage de +3 de l’exemple de Viaris. [Contrôle de la série V](v-corps.md#comparaison-avec-les-groupes-de-gallian) · [Viaris, p. 16 de la section](https://www.apprendre-en-ligne.net/crypto/bibliotheque/PDF/De_la_cryptographie.pdf)

## Transcriptions et essai

Les deux images locales sont identiques octet par octet aux images du recensement de Müller. L’essai retient les groupes de trois lettres consécutives. Il écarte l’en-tête, « Irai G. » et les terminaisons `JZ` et `Z`.

| Date | Groupes retenus | Image |
| --- | --- | --- |
| 6 juillet 1894 | `PLE HKI WSL YFS KCU PBA NWD KJC ZXL MKS ZZL OEZ IZT IMP ANC GPS` | [Encart](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940706-NE.jpg) |
| 3 août 1895 | `CZQ AXS TZC KIC KZR UDC JRH VPS YMY BLX QLV LQE` | [Encart](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950803-NE.jpg) |

La lecture directe de l’encart de 1894 rencontre deux entrées réservées aux correspondants. Sur le folio 207, `ZXL` figure dans la colonne de gauche et `ZZL` dans celle de droite, toutes deux sans définition. Cinq groupes des deux messages manquent dans l’index direct, dont ces deux entrées blanches. [Gallian, folio 207](https://books.google.fr/books?id=d0kIDWY86PEC&pg=PA207)

Le script évalue 106 506 combinaisons, avec recoupements, en imposant la même transformation aux deux encarts. Il combine les six ordres des lettres avec les décalages de rang et les décalages d’une même amplitude sur un sous-ensemble des trois positions. Le score utilise les fréquences de mots et de paires de mots dans les clairs publiés, et retient la plus faible des deux notes pour classer une clé commune. Les premières sorties restent des suites de mots disjoints. La couverture et les erreurs de l’OCR, les éventuelles définitions privées et l’hypothèse d’une clé commune limitent cet essai. Le classement des deux annonces reste ouvert aux autres lectures.
