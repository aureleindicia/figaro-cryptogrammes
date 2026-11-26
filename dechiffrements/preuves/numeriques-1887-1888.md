# Annonces numériques sans signature, 1887–1888

Les treize encarts du [relevé](numeriques-1887-1888.tsv) se répartissent entre le 14 août et le 27 septembre 1887, puis entre le 9 août et le 21 septembre 1888. Des groupes identiques traversent les deux années. Le 14 août 1887 et le 17 août 1888 commencent par 28368. Le 7 et le 21 septembre 1888 contiennent la même suite 2702 61 3262. Les groupes 68201 et 62761 reviennent chacun à différentes positions. [14 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg) · [17 août 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880817.jpg) · [7 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880907.jpg) · [21 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880921.jpg)

Le fac-similé du 1er septembre 1888 finit par deux occurrences de 68201. Il commence par 3640g. Le groupe 36409 apparaît le 21 septembre, ce qui motive un essai avec g assimilé à 9 pour les statistiques et le découpage. Le tableau conserve les glyphes imprimés et la réserve du 4 septembre 1887, où un chiffre du premier groupe reste difficile à lire. [1er septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880901.jpg) · [4 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870904.jpg)

Sous cette normalisation, les 113 groupes relevés donnent 72 formes distinctes, y compris la forme lacunaire. 61 apparaît 12 fois, 68201 huit fois et 62761 cinq fois. Les deux suites 61 68201 16 61 632267 et 68201 16 61 632267 des 20 et 27 septembre 1887 illustrent un passage repris, avec 61 placé devant la suite dans le premier encart. Une formule affectueuse ou une indication de rendez-vous pourrait produire ces reprises. Leur sens reste ouvert. [20 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870920.jpg) · [27 septembre 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870927.jpg)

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

Les treize JPEG du relevé ont été comparés aux fichiers du recensement, avec une empreinte SHA-256 identique dans chaque cas. Les groupes ont été relus sur les images. Les [lectures alignées](numeriques-1887-1888-lectures.tsv) donnent un mot clair par groupe imprimé. Le point d’interrogation indique un groupe dont la lecture reste à établir. Depuis la racine du corpus, `python3 dechiffrements/verifier.py` compare les empreintes, rechiffre chaque mot proposé, et refuse les lacunes dans les lectures confirmées. Les cinq lectures intégrales et les huit partielles figurent dans le [catalogue](../CATALOGUE.md).

Le 14 août 1887, 2631159 évoque LETTRES avec un 5 à la place du 6 attendu. Le 9 août 1888, 636267 donne DESERE. DÉSIRE se lit sous la forme 632267 dans trois autres encarts. Les groupes 62761 et 36409 restent ouverts. [14 août 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg) · [9 août 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880809.jpg) · [21 septembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880921.jpg)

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
