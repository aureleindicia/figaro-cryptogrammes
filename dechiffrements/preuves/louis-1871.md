# Dictionnaire de N.-C. Louis et annonce PARIS du 8 avril 1879

Une archive locale conserve les 115 fac-similés accessibles dans le lecteur Google Livres pour l’édition Jouaust de 1871. Elle se trouve sous `audit/sources/bibliographie/codes/Louis-1871-facsimiles.zip` dans le corpus original et sous `Audit/sources/bibliographie/codes/` dans la copie Android. Son empreinte SHA-256 est `759ace3a0ee1a2bde1a8672d4943943195f258e3cfae8d448236b2247b6cd764`. Le manifeste interne donne le numéro de folio, ses dimensions, son empreinte et son lien. [Édition de 1871](https://books.google.fr/books?id=sdKXD3rwCTUC) · [Titre et introduction](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA1)

## Structure du livre et témoins L. S.

L’auteur utilise des groupes de cinq chiffres, deux pour la page, deux pour la ligne et un pour la colonne. Il propose de renuméroter les pages ou les colonnes et de permuter les chiffres. Dans la numérotation imprimée, les pages paires du dictionnaire ont les lignes 10 à 54 et les colonnes 0 à 4, et les pages impaires les lignes 55 à 99 et les colonnes 5 à 9. Pour les mots absents du dictionnaire, l’auteur propose des paires tirées d’un carré alphabétique, éventuellement groupées par quatre chiffres. [Règles p. 4](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA4) · [Exemples p. 5](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA5) · [Paires alphabétiques p. 6](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA6) · [Carrés en fin d’ouvrage](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PT4)

Avec la clé publiée pour L. S., `26141` donne les coordonnées 62, 41, 0. La page porte bien **MES** dans cette case. Les coordonnées 97, 64, 8 de `79469` pointent vers une case vide. L’entrée à gauche est Dordogne et celle à droite Garonne. Ce contrôle vérifie le blanc signalé dans la lecture du 28 octobre 1880. [Encart du 28 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801028-LS.jpg) · [Table de déchiffrement](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Page 62](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA62) · [Page 97](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA97)

## Essai avec l’annonce PARIS de 1879

Le fac-similé imprime huit groupes courts parmi des groupes de cinq chiffres. Les huit groupes courts ont une longueur paire et n’utilisent que les chiffres de 1 à 5. La coexistence des deux formats correspond au procédé décrit par Louis. [Encart PARIS](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg) · [Règles p. 4 à 6](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA4)

Sans permuter les chiffres, avancer d’un cran le chiffre des unités de la page et de quatre celui de la colonne, modulo dix, produit des coordonnées compatibles avec la disposition du livre pour les **35 groupes distincts** de cinq chiffres. On obtient également 35 sur 35 en reculant d’un cran l’unité de la ligne. La première variante rend notamment VINCENT pour 98665 et ARCEAU pour 17429. Les essais de cette variante et de la variante avec ligne décalée produisent des mots disjoints. Les identifiants de page du dictionnaire peuvent avoir été renumérotés, comme l’autorise son mode d’emploi. L’attribution du livre et la clé de l’annonce restent à confirmer par une lecture. [Page 99](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA99) · [Page 18](https://books.google.fr/books?id=sdKXD3rwCTUC&pg=PA18)

## Reproduction

```python
from pathlib import Path
import hashlib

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

def coordonnees(groupe, decalage_ligne=0):
    a, b, c, d, e = map(int, groupe)
    return (10 * a + (b + 1) % 10, 10 * c + (d + decalage_ligne) % 10, (e + 4) % 10)

for decalage in (0, -1):
    for nombre in longs:
        page, ligne, colonne = coordonnees(nombre, decalage)
        assert 10 <= page <= 99 and 10 <= ligne <= 99
        assert (page % 2) == (ligne >= 55) == (colonne >= 5)
assert coordonnees("98665") == (99, 66, 9)
assert coordonnees("17429") == (18, 42, 3)
```
