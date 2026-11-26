# Annonces numériques sans signature, 1887–1888

Les treize encarts du [relevé](numeriques-1887-1888.tsv) se répartissent entre le 14 août et le 27 septembre 1887, puis entre le 9 août et le 21 septembre 1888. Des groupes identiques traversent les deux années. Le 14 août 1887 et le 17 août 1888 commencent par 28368. Le 7 et le 21 septembre 1888 contiennent la même suite 2702 61 3262. Les groupes 68201 et 62761 reviennent chacun à différentes positions. [14 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg) · [17 août 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880817.jpg) · [7 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880907.jpg) · [21 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880921.jpg)

Le fac-similé du 1er septembre 1888 finit par deux occurrences de 68201. Il commence par 3640g. Le groupe 36409 apparaît le 21 septembre, ce qui motive un essai avec g assimilé à 9 pour les statistiques et le découpage. Le tableau conserve les glyphes imprimés et la réserve du 4 septembre 1887, où un chiffre du premier groupe reste difficile à lire. [1er septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880901.jpg) · [4 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870904.jpg)

61 apparaît douze fois, 68201 huit fois et 62761 cinq fois. Les suites 61 68201 16 61 632267 et 68201 16 61 632267 donnent respectivement JE T’AIME ET JE DÉSIRE et T’AIME ET JE DÉSIRE. [20 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870920.jpg) · [27 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870927.jpg)

## Clé retrouvée et vérification

Les essais de substitution lettre par lettre ont comparé le sens imprimé et le sens inverse à partir du vocabulaire des annonces déjà déchiffrées. Le recuit a associé chaque lettre claire à un seul chiffre et a autorisé plusieurs lettres par chiffre. Le sens inverse a fait apparaître JE, TAIME, MA, DÉSIRE, MERCI et COMME dans des groupes différents. La série emploie une inversion à l’intérieur de chaque groupe. L’ordre des groupes imprimés se conserve.

| Chiffre | Lettres attestées |
|---|---|
| 0 | A |
| 1 | J, T, U |
| 2 | I, S, V |
| 3 | H, R, X |
| 4 | G, Q |
| 5 | F, P |
| 6 | E, O |
| 7 | D, N |
| 8 | C, M |
| 9 | B, L |

Pour chiffrer « ma reine », on écrit d’abord MA → 80 et REINE → 36276. En renversant les chiffres de chacun des deux groupes, on retrouve 08 67263, imprimé le 12 septembre 1887. Pour « sans te lire », on obtient 2702 61 6329 le 7 septembre 1888. Le caractère g a la valeur de 9 dans BIENAIMÉE et BAISERS le 21 août 1887, où les deux groupes rechiffrés se terminent par 9. Les choix quand un chiffre a plusieurs valeurs reposent sur le lexique et le contexte. Ainsi, 61 donne JE dans JE DÉSIRE et TE dans SANS TE VOIR. [12 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870912.jpg) · [21 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870821.jpg) · [7 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880907.jpg)

Les treize JPEG du relevé ont été comparés aux fichiers du recensement, avec une empreinte SHA-256 identique dans chaque cas. Les groupes ont été relus sur les images. Les [lectures alignées](numeriques-1887-1888-lectures.tsv) donnent un mot clair par groupe imprimé. Le point d’interrogation indique un groupe dont la lecture reste à établir. Depuis la racine du corpus, `python3 dechiffrements/verifier.py` compare les empreintes, rechiffre chaque mot proposé, et refuse les lacunes dans les lectures confirmées. Les dix lectures intégrales et les trois partielles figurent dans le [catalogue](../CATALOGUE.md).

La recherche dans les romans français d’ELTeC donne TONIO pour 62761, en partant de T=1, O=6, N=7, I=2, O=6. Ce nom convient à la position finale de quatre encarts, en particulier après « t’envoie mille baisers » le 21 août 1887. Le 14 septembre 1888, il ouvre une phrase qui nomme aussi Mimille. George Sand emploie Tonio comme pseudonyme d’un personnage prénommé Antoine dans son roman `Le Dernier Amour`. L’identité des correspondants reste ouverte. [21 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870821.jpg) · [14 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880914.jpg) · [George Sand, édition de 1882](https://fr.wikisource.org/wiki/Page:Sand_-_Le_Dernier_Amour,_1882.djvu/54) · [ELTeC-fra](https://github.com/COST-ELTeC/ELTeC-fra)

326201 donne T’AVOIR et permet de lire « Triste. T’avoir manquée. » Le 14 août 1887, 2631159 donne LPTTRES avec un 5 à la place du 6 de LETTRES. Le 9 août 1888, 636267 donne DESERE. DÉSIRE se lit sous la forme 632267 dans trois autres encarts. Le 1er septembre 1888, l’espace entre 0727 et 3623 motive le découpage [NINA ?] HIER. Le groupe 36409 demeure ouvert. [14 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg) · [27 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870927.jpg) · [9 août 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880809.jpg) · [1er septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880901.jpg)

## Premier essai de substitution par signes à un ou deux chiffres

Le test considère une liste fixe de chiffres qui ouvrent systématiquement un signe à deux chiffres. Les autres chiffres, quand ils sont lus en tête de signe, comptent pour un signe chacun. Chaque groupe imprimé redémarre le découpage. Pour le sens inverse, la lecture du signe commence par la droite, puis son rang dans le mot est rétabli. Le 4 septembre 1887 est écarté de ce test à cause du chiffre lacunaire.

Sur les douze encarts retenus, aucun ensemble de préfixes non vide ne donne un découpage de gauche à droite compatible avec tous les groupes et un alphabet observé de 26 signes ou moins. De droite à gauche, onze ensembles passent ce filtre. Aucun des onze essais de recuit par quadrigrammes n’a produit de lecture suivie. Ces résultats portent sur le découpage fixe considéré et laissent ouverts les découpages à préfixe variable et les espaces typographiques à l’intérieur des signes.

Le script suivant reconstruit les ensembles et les textes d’entrée du recuit, en vérifiant les empreintes. On passe chaque texte d’entrée à `substitution.cpp` compilé, avec le modèle produit par `modele.py` et les paramètres `45 4200`. La graine fixe est documentée dans ce programme.

```python
import csv
import hashlib
import string
from itertools import combinations
from pathlib import Path

path = Path("dechiffrements/preuves/numeriques-1887-1888.tsv")
with path.open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
for row in rows:
    ident = row["image"]
    img = Path("images") / ident[:4] / (ident + ".jpg")
    assert hashlib.sha256(img.read_bytes()).hexdigest() == row["sha256"]

words = [
    w for row in rows if "?" not in row["chiffre"]
    for w in row["chiffre"].replace("g", "9").split()
]

def parts(word, prefixes, backwards):
    word = word[::-1] if backwards else word
    result = []
    while word:
        width = 1 + (word[0] in prefixes)
        if len(word) < width:
            return None
        result.append(word[:width])
        word = word[width:]
    return result[::-1] if backwards else result

for backwards in (False, True):
    for count in range(1, 11):
        for prefixes in combinations(string.digits, count):
            groups = [parts(w, prefixes, backwards) for w in words]
            if any(group is None for group in groups):
                continue
            alphabet = dict.fromkeys(sign for group in groups for sign in group)
            if not 2 <= len(alphabet) <= 26:
                continue
            key = dict(zip(alphabet, string.ascii_uppercase))
            encoded = " ".join("".join(key[sign] for sign in group) for group in groups)
            print(int(backwards), "".join(prefixes), len(alphabet), encoded, sep="\t")
```
