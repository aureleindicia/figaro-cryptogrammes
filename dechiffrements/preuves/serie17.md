# Série « 17 », 1878–1879

Le [relevé](serie17.tsv) réunit les dix encarts répertoriés sous « 17 » en 1878 et quatre recadrages de 1879 dont le nom de fichier est une date seule. Les quatre portent le numéro 17 en tête sur les images. L’encart du 21 février répète les références proposées pour `124.30`, `200.4.5` et `189.24` de novembre 1878. Celui du 9 mars reprend `279.38` et `126.25`. [23 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781123-17.jpg) · [29 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781129-17.jpg) · [21 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790221.jpg) · [9 mars](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790309.jpg)

## Structure des références

Les groupes explicitement séparés commencent par des nombres compris entre 0 et 354. Les rangs suivants vont de 2 à 39. Deux encarts impriment `185.14..22` en dernière position. Celui du 21 février se termine par `18514.22`. La forme `185.14` apparaît également dans les encarts du 3 et du 8 décembre, avec un usage en fin de texte le 3. La référence `242.25` revient quatre fois de novembre à décembre. Ces répétitions rendent plausible une lecture par page et ligne ou par page et rang. [16 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781116-17.jpg) · [27 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781127-17.jpg) · [3 décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781203-17.jpg) · [8 décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781208-17.jpg)

La colonne des repères contient une interprétation de travail. Un intervalle explicite est déplié dans l’ordre imprimé. Dans un groupe compact, on privilégie une première coordonnée sur trois chiffres lorsque le rang obtenu est compris entre 1 et 39. Cette règle permet de lire `2004.5` comme `200.4.5`. Les groupes `1 2` et `5/6` sont laissés hors de cette conversion. Le rôle du zéro initial dans `0.34`, les doubles points sans borne et le tiret descendant de `15423–12` restent à établir. [19 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781119-17.jpg) · [27 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790227.jpg)

L’encart TANT du 2 mars 1880 imprime `126.25`, déjà attesté sous 17, et `185.15`, qui tombe dans l’intervalle `185.14..22`. Il est conservé comme témoin à comparer. L’encart du 12 septembre 1883 emploie également « 17 », avec un corps en français abrégé et des chiffres isolés. Son rattachement au même procédé reste ouvert. [TANT, 2 mars 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800302-TANT.jpg) · [17, 12 septembre 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830912-17.jpg)

## Essais sur six éditions antérieures à la série

Le criblage a conservé les réglages qui couvraient au moins 70 % des 198 repères. Il a testé les débuts et fins de lignes, les mots et les vedettes en capitales. Pour chaque liste ordonnée, on a aussi testé la première lettre, la dernière et le mot entier, en comptant par colonne ou sur la page entière, dans les deux sens. Dans les OCR d’Internet Archive, les décalages de page vont de −3 à +3 par rapport à la pagination indiquée par le fichier de numérisation. Pour Landais, on a testé plusieurs décalages autour de la différence entre folio PDF et page imprimée. Les réglages ci-dessous restent des essais sur OCR. Les six éditions n’ont fourni aucune lecture suivie avec ces conventions.

| Source | Année | Réglages au-dessus du seuil |
|---|---:|---:|
| [Nouveau vocabulaire de la langue française](https://archive.org/details/bub_gb_0rgl6YKiIjAC) | 1829 | 2 268 |
| [Dictionnaire universel de la langue française](https://archive.org/details/bub_gb_CWxIqudLvy8C) | 1823 | 2 268 |
| [Dictionnaire universel de la langue française](https://archive.org/details/bub_gb_IGwOR8EqXd8C) | 1844 | 2 478 |
| [Dictionnaire universel portatif de Gattel](https://archive.org/details/bub_gb_sQkaq1c0cYgC) | 1813 | 2 268 |
| [Dictionnaire raisonné des difficultés](https://archive.org/details/dictionnairerais00laveuoft) | 1873 | 2 268 |
| [Petit dictionnaire illustré de Landais](https://archive.org/details/bub_gb_nST0CrtfIkEC) | 1860 | 2 592 |

## Reproduction des correspondances

Depuis la racine du corpus, ces contrôles vérifient l’empreinte de chaque image et les répétitions des repères d’après le découpage proposé.

```python
import csv
import hashlib
from collections import Counter
from pathlib import Path

with Path("dechiffrements/preuves/serie17.tsv").open(encoding="utf8") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
assert len(rows) == 15
series = {}
for row in rows:
    nom = row["image"]
    path = Path("images") / nom[:4] / (nom + ".jpg")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"]
    if row["rattachement"] == "17 imprimé":
        series[nom] = row["reperes"].split()
assert len(series) == 14
assert sum(n.startswith("1879") for n in series) == 4
refs = Counter(ref for liste in series.values() for ref in liste)
assert sum(refs.values()) == 198
assert len({ref.split(".")[0] for ref in refs}) == 61
assert refs["185.14"] == 6
assert refs["242.25"] == 4
assert {"124.30", "200.4", "200.5", "189.24"} <= set(series["18790221"])
assert {"279.38", "126.25"} <= set(series["18790309"])
```
