# Les cryptogrammes du Figaro, 1875–1900

Corpus de recherche sur les petites annonces chiffrées du Figaro. Le dépôt contient les **4 054 fac-similés** du recensement de Didier Müller, leurs métadonnées et les résultats d’une campagne de déchiffrement des **1 253 annonces** que le recensement classe comme non décryptées. Les lectures, leurs clés et leurs réserves sont consultables par date. [Recensement de Didier Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Archives de la BnF](https://gallica.bnf.fr/ark:/12148/cb34355551z/date)

- [Catalogue des lectures](dechiffrements/CATALOGUE.md)
- [Méthodes, transcriptions et preuves](dechiffrements/README.md)
- [Audit du corpus local et bibliographie](AUDIT.md)

Les exports de travail et les empreintes d’images sont dans `audit/donnees`. Les archives brutes de collecte et les ouvrages cités par l’audit se trouvent dans la copie locale du corpus. Les références vers les sources figurent dans l’audit et dans les fiches.

## Reproduire les lectures

Depuis la racine du dépôt, avec Python 3.10 ou ultérieur.

```sh
python3 dechiffrements/verifier.py > lectures-verifiees.jsonl
cmp lectures-verifiees.jsonl dechiffrements/preuves/lectures.jsonl
python3 dechiffrements/catalogue.py > catalogue-verifie.md
cmp catalogue-verifie.md dechiffrements/CATALOGUE.md
```
