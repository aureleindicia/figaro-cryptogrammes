# Dictionnaire de N.-C. Louis et annonce PARIS du 8 avril 1879

Une archive locale conserve les 115 fac-similés accessibles dans le lecteur Google Livres pour l’édition Jouaust de 1871. Elle se trouve sous `audit/sources/bibliographie/codes/Louis-1871-facsimiles.zip` dans le corpus original et sous `Audit/sources/bibliographie/codes/` dans la copie Android. Son empreinte SHA-256 est `759ace3a0ee1a2bde1a8672d4943943195f258e3cfae8d448236b2247b6cd764`. Le manifeste interne donne le numéro de folio, ses dimensions, son empreinte et son lien. [Édition de 1871](https://books.google.fr/books?id=sdKXD3rwCTUC) · [Titre et introduction](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA1)

## Structure du livre et témoins L. S.

L’auteur utilise des groupes de cinq chiffres, deux pour la page, deux pour la ligne et un pour la colonne. Il propose de renuméroter les pages ou les colonnes et de permuter les chiffres. Dans la numérotation imprimée, les pages paires du dictionnaire ont les lignes 10 à 54 et les colonnes 0 à 4, et les pages impaires les lignes 55 à 99 et les colonnes 5 à 9. Pour les mots absents du dictionnaire, l’auteur propose des paires tirées d’un carré alphabétique, éventuellement groupées par quatre chiffres. [Règles p. 4](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA4) · [Exemples p. 5](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA5) · [Paires alphabétiques p. 6](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA6) · [Carrés en fin d’ouvrage](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PT4)

Avec la clé publiée pour L. S., `26141` donne les coordonnées 62, 41, 0. La page porte bien **MES** dans cette case. Les coordonnées 97, 64, 8 de `79469` pointent vers une case vide. L’entrée à gauche est Dordogne et celle à droite Garonne. Ce contrôle vérifie le blanc signalé dans la lecture du 28 octobre 1880. [Encart du 28 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801028-LS.jpg) · [Table de déchiffrement](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Page 62](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA62) · [Page 97](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA97)

## Déchiffrement du 8 avril 1879

Le fac-similé imprime huit groupes courts parmi des groupes de cinq chiffres. Les huit groupes courts ont une longueur paire et n’utilisent que les chiffres de 1 à 5. La coexistence des deux formats correspond au procédé décrit par Louis. [Encart PARIS](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg) · [Règles p. 4 à 6](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA4)

La clé reconstituée garde les deux chiffres centraux comme numéro de ligne. Elle **retranche un à la page entière**, avec emprunt lorsque nécessaire, et ajoute quatre à la colonne modulo dix. Les 45 groupes de cinq chiffres, dont 35 distincts, ont été contrôlés dans les cases du dictionnaire. Par exemple, `98665` donne la page 97, ligne 66, colonne 9, soit **Genève**. `30585` donne la page 29, ligne 58, colonne 9, soit **cœur**. `99238` donne la page 98, ligne 23, colonne 2, soit **Louis**. [Table des 35 cases contrôlées](louis-paris-cases.tsv) · [Page 97](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA97) · [Page 29](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA29) · [Page 98](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA98)

> Genève. Alors ne […] de votre amitié. […] le passé. Je vais souffrir et lutter dans mon cœur pour maudire le souvenir qui m’oppresse et qui ne m’a donné que déception amère. J’ai besoin de silence et d’oubli. N’écrivons plus. Adieu, Louis.

Les entrées du dictionnaire indiquent parfois une forme et ses flexions, par exemple « passer, passé », « oppresser, sé », « donner, né » et « amer, ère, ment ». La lecture éditée rétablit la ponctuation et choisit les flexions en fonction de la phrase. [Page 68](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA68) · [Page 66](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA66) · [Page 38](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA38) · [Page 17](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA17)

Le premier essai géométrique avançait la page d’un cran modulo dix. Le criblage sur l’OCR des 88 pages à grille a ensuite fait ressortir le décalage inverse, d’une page entière, qui donne la lecture suivie. Le contrôle sur les fac-similés fixe la ligne exacte pour `18901` (amitié), `11106` (je) et `60902` (lutter). [Page 17](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA17) · [Page 10](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA10) · [Page 59](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA59)

Les huit groupes courts forment deux segments. Dans le second, `13 15 31 33 22 13 23 24` présente le même motif de répétition qu’**OUBLIONS**, qui convient avant « le passé ». La clé hypothétique déduite de ce mot donne le motif `?O?L?N?` pour le premier segment, en lisant les paires de gauche à droite. Les deux passages restent ouverts. La table alphabétique de L. S. utilise un autre agencement. [Encart PARIS](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg) · [Fascicule du 8 avril 1879](https://gallica.bnf.fr/ark:/12148/bpt6k2770594) · [Table L. S.](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

La lecture conjointe « parlons … oublions » a été testée sous une bijection entre les paires et les lettres. Les 24 ordres des chiffres dans chaque groupe de quatre ont été combinés avec des inversions d’ordre et deux façons de former les paires, contiguës ou entre les deux moitiés du segment. Aucun de ces réglages communs ne permet ces deux restitutions. Quatre autres associations contextuelles de même longueur restent aussi sans réglage compatible. [Encart PARIS](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg)

## Reproduction

```python
import csv
import hashlib
from io import StringIO
from pathlib import Path
from zipfile import ZipFile

image = Path("images/1879/18790408-PARIS.jpg")
assert hashlib.sha256(image.read_bytes()).hexdigest() == (
    "375fabe3ce008a76a32fc220d4302bf39dac16c067e07dec26131b4f1395cf8b"
)
groupes = """
98665 17429 65460 3513 4533 4123 14
35487 92685 18901 1315 3133 2213 2324 58784
69220 11106 11379 84583 43510 60902 35347 64593
30585 73390 62832 58784 84914 76933 62982 67379
43510 76933 65460 62982 11187 39327 76733 35319
18741 11106 11167 23287 35487 83448 43510 35487
68582 65460 12883 72625 16592 99238
""".split()
courts = [g for g in groupes if len(g) < 5]
longs = [g for g in groupes if len(g) == 5]
assert (len(courts), len(longs), len(set(longs))) == (8, 45, 35)
assert all(len(g) % 2 == 0 and set(g) <= set("12345") for g in courts)

def coordonnees(groupe):
    return (int(groupe[:2]) - 1, int(groupe[2:4]), (int(groupe[4]) + 4) % 10)

with Path("dechiffrements/preuves/louis-paris-cases.tsv").open(encoding="utf8") as source:
    cases = {row["groupe"]: row for row in csv.DictReader(source, delimiter="\t")}
assert set(cases) == set(longs)
for groupe, row in cases.items():
    page, ligne, colonne = coordonnees(groupe)
    assert (page, ligne, colonne) == tuple(int(row[k]) for k in ("page", "ligne", "colonne"))
    assert (page % 2) == (ligne >= 55) == (colonne >= 5)
assert cases["98665"]["entree"] == "Genève"
assert cases["18901"]["entree"] == "amitié"
assert cases["11106"]["entree"] == "je"
assert cases["60902"]["entree"] == "lutter, té"
assert cases["83448"]["entree"] == "silence"
assert cases["99238"]["entree"] == "Louis"

archive = Path("audit/sources/bibliographie/codes/Louis-1871-facsimiles.zip")
if archive.is_file():
    with ZipFile(archive) as book:
        manifest = {row["folio"]: row for row in csv.DictReader(
            StringIO(book.read("manifest.tsv").decode()), delimiter="\t")}
        for row in cases.values():
            source = manifest["PA" + row["page"]]
            assert source["source"] == row["source"]
            assert hashlib.sha256(book.read(source["fichier"])).hexdigest() == row["sha256"]
```
