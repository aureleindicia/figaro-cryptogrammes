# Correspondance V. du Figaro, 1896

Le [relevé intégral](v-corps.tsv) couvre 54 encarts du 4 août au 14 octobre. Les en-têtes et signatures V sont laissés hors du champ chiffré. La colonne d’empreinte SHA-256 identifie chaque recadrage. Les graphies `bign bijo` du 12 septembre et `tjo` du 20 septembre sont conservées. [12 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960912-V.jpg) · [20 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960920-V.jpg)

## Décalage de six lettres

Les groupes atypiques ont été isolés par leur graphie, puis passés dans les substitutions du corpus et dans les 26 décalages de l’alphabet complet. Le décalage de +6 en direction du clair explique les mots suivants dans sept encarts distincts. Les quatre mots du 20 août se répartissent dans une même phrase. [20 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960820-V.jpg)

| Encart | Groupes imprimés | Lecture littérale |
|---|---|---|
| [6 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960806-V.jpg) | yhliony | enroute |
| [11 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960811-V.jpg) | muay | sage |
| [18 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960818-V.jpg) | zuvly | fabre |
| [20 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960820-V.jpg) | zyl, zlcmyol, wbuox, xicanm | fer, friseur, chaud, doigts |
| [28 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960828-V.jpg) | hycay | neige |
| [30 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960830-V.jpg) | pcyh | vien |
| [1er octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961001-V.jpg) | vihbyom, lyjim | bonheus, repos |

Le décalage reproduit littéralement BONHEUS avec un S final. « Bonheur » est une restitution contextuelle. `licm joc` donnerait ROIS PUI, et `lhoay` donnerait RNUGE. Ces passages restent à établir. [21 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960821-V.jpg) · [15 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960815-V.jpg)

## Calendrier et répétitions

ACO se lit au deuxième rang du 5 août, qui est bien un mercredi. AKO ouvre le second encart du mardi 11 août et revient à l’intérieur de celui du dimanche 13 septembre. Sa place après AJO dans la suite des consonnes est compatible avec « lundi ». Ces deux contextes laissent encore la valeur incertaine. [5 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960805-V.jpg) · [11 août, second encart](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960811b-V.jpg) · [13 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960913-V.jpg)

Les 48 occurrences des groupes ordonnés en B se répartissent dans 37 annonces. L’ordre des consonnes est `b c d f g j k l m n p r s t v x z`. Les formes `ba_o`, `be_a`, `bi_u` et `bo_i` commencent aux rangs 0, 17, 34 et 51. Le 11 septembre contient BITU et BIZU aux rangs 47 et 50 dans le corps, en plus de BIFU en tête. BIVU revient les 15 et 20 septembre. Ces reprises et les écarts de date empêchent d’identifier automatiquement le rang au jour de parution. [11 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960911-V.jpg) · [15 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960915-V.jpg) · [20 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960920-V.jpg)

DRIVO DRIXO revient cinq fois et DRIVO DRIZO cinq fois. DRIXO MIJO revient quatre fois, comme DRIZO MILO. Le S final de FLEGOS, FLEROS et FRAXAS est visible sur les fac-similés. Il constitue un indice de flexion à vérifier. [23 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960823-V.jpg) · [8 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961008-V.jpg) · [9 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961009-V.jpg)

## Reproduction

Depuis la racine du corpus. Le script vérifie les empreintes, l’ordre des rangs et que +6 est l’unique décalage qui reproduit les mots témoins.

```python
import csv
import hashlib
import re
import string
from pathlib import Path

with Path("dechiffrements/preuves/v-corps.tsv").open(encoding="utf8") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
assert len(rows) == 54
consonnes = "bcdfgjklmnprstvxz"
groupes = re.compile(rf"\b(?:ba[{consonnes}]o|be[{consonnes}]a|bi[{consonnes}]u|bo[{consonnes}]i)\b", re.I)
for row in rows:
    ident = row["image"]
    image = Path("images") / ident[:4] / f"{ident}.jpg"
    assert hashlib.sha256(image.read_bytes()).hexdigest() == row["sha256"]
    mots = groupes.findall(row["chiffre"])
    assert " ".join(mots) == row["groupes_b"]
    rangs = [17 * ("ba", "be", "bi", "bo").index(m[:2].lower())
             + consonnes.index(m[2].lower()) for m in mots]
    assert " ".join(map(str, rangs)) == row["rangs_b"]
assert sum(len(row["rangs_b"].split()) for row in rows) == 48
assert sum(bool(row["rangs_b"]) for row in rows) == 37
temoins = {
    "yhliony": "enroute", "muay": "sage", "zlcmyol": "friseur",
    "wbuox": "chaud", "xicanm": "doigts", "hycay": "neige",
    "lyjim": "repos",
}
corps = " ".join(row["chiffre"].lower() for row in rows)
assert all(re.search(rf"\b{m}\b", corps) for m in temoins)
alphabet = string.ascii_lowercase
assert [
    d for d in range(26)
    if all(chiffre.translate(str.maketrans(alphabet, alphabet[d:] + alphabet[:d])) == clair
           for chiffre, clair in temoins.items())
] == [6]
```
