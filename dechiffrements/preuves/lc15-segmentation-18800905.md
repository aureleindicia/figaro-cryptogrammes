# LC15-SEG — lecture continue proposée pour le 5 septembre 1880

Transcription relue sur le JPEG de Müller : `6mh2m9609m smg93p5sys6m5s7m g 9 836.` Les lectures ci-dessous conservent séparément les caractères imprimés, les coupures proposées et les restitutions. Les huit JPEG utilisés ont été comparés aux empreintes du corpus. [Fac-similé du 5 septembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800905-LC15.jpg)

| Élément | Sortie |
| --- | --- |
| Table inchangée, espaces imprimés | `recletrste bentadmbmbrembie n t par.` |
| Coupure proposée | `REC LE TRSTE / BEN / TAD / MBMB / REM BIENT PAR` |
| Une variante sur le 5 du seul fragment final | `REC LE TRSTE / BEN / TAD / MBMB / REV BIENT PAR` |
| Lecture éditée proposée | Reç[u] le[ttre]. Tr[i]ste. B[i]en. T’ad[ore]. M. B. M. B. Rev. bient[ôt à] Par[is]. |

La nouvelle coupure donne `6mh | 2m | 9609m` soit `REC LE TRSTE`. L’autre coupure `6mh | 2m9 | 609m` donne `REC LET RSTE`. La première reprend `TRISTE` avec une seule lettre omise au lieu de deux. Les encarts du 9 août 1879 et du 28 août 1880 impriment `96709m`, que la table lit TRISTE. Les encarts des 12 et 26 septembre 1880 utilisent `6mh2m9`, soit RECLET, pour le même début de formule de réception. La coupure LE suppose une abréviation plus courte de « lettre ». [9 août 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790809-LC15.jpg) · [28 août 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800828-LC15.jpg) · [12 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800912-LC15.jpg) · [26 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800926-LC15.jpg)

Dans `smg` = BEN, la même lettre I manque. Le même encart donne aussi le mot entier BIEN, avec l’espace imprimé `s7m g` = BIE N. Dans les deux mots, la restitution revient donc à remettre un `7`, qui vaut I. Cette répétition étaye « triste » et « bien ». L’ordre exact des phrases et la ponctuation restent éditoriaux.

La suite du 7 octobre 1879, `REMENU PARIS` → `REVENU PARIS`, fournit un parallèle pour la variante REM → REV près de Paris. Le 3 octobre 1880, la clé ordinaire donne `RENTR LUND PAR` dans une autre annonce de la série, avec une lecture déjà établie du groupe PAR dans ce contexte. Le 10 octobre, le groupe initial donne `REM PAR`, avec la même variante possible. L’inflexion de REV reste abrégée dans la lecture proposée. Le même encart du 5 septembre conserve le 5 valant M dans MBMB. [7 octobre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791007-LC15.jpg) · [3 octobre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801003-LC15.jpg) · [10 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801010-LC15.jpg)

La proposition couvre désormais chaque groupe imprimé. La valeur de V dans REV est le principal point à valider indépendamment avant une éventuelle promotion. L’encart reste classé partiel dans le catalogue.

```sh
python experiments/codex_lc15_seg.py | cmp - experiments/codex_lc15_seg.txt
```

## Revue ChatGPT, campagne 007

Script rejoué avec sortie identique (pipefail et cmp). Le scan du 5 septembre a été relu indépendamment : caractères 6mh2m9609m smg93p5sys6m5s7m g 9 836. Les deux omissions proposées de 7 sont compatibles avec la clé ordinaire. La variante 5→V reste locale et non confirmée ; aucune nouvelle clé ni solution intégrale confirmée.

## Script Codex

```python
"""Rejoue la segmentation du 5 septembre 1880, avec témoins et variante locale."""

import hashlib
import json
import re
import sys
from pathlib import Path

CORPUS = Path(__file__).resolve().parents[2] / "Figaro"
DECOUVERTES = CORPUS / "07_Decouvertes"
sys.path.insert(0, str(DECOUVERTES))
from verifier import decode  # noqa: E402

IMAGE = "1880/18800905-LC15.jpg"
IMPRIME = "6mh2m9609m smg93p5sys6m5s7m g 9 836."
COUPURE = ("6mh", "2m", "9609m", "smg", "93p", "5sys", "6m5", "s7mg9", "836")
CONTROLES = (
    ("1879/18790809-LC15.jpg", "96709m", "triste"),
    ("1880/18800828-LC15.jpg", "96709m", "triste"),
    ("1880/18800912-LC15.jpg", "6mh2m9", "reclet"),
    ("1880/18800926-LC15.jpg", "6mh2m9", "reclet"),
    ("1879/18791007-LC15.jpg", "6m5mgd83670", "remenuparis"),
    ("1880/18801003-LC15.jpg", "6mg962dgp836", "rentrlundpar"),
    ("1880/18801010-LC15.jpg", "6m5836", "rempar"),
)


def nettoyer(texte):
    return re.sub(r"[^a-z0-9]", "", texte.lower())


def lire(chiffre):
    return decode("LC15", chiffre)


def main():
    with (DECOUVERTES / "preuves/lectures.jsonl").open(encoding="utf-8") as fichier:
        index = {r["image"]: r for r in map(json.loads, fichier) if r["cle"] == "LC15"}
    for image in (IMAGE, *(r[0] for r in CONTROLES)):
        p = CORPUS / "01_Cryptogrammes" / image
        assert hashlib.sha256(p.read_bytes()).hexdigest() == index[image]["sha256"]
    assert "".join(COUPURE) == nettoyer(IMPRIME)
    assert "96709m".replace("7", "", 1) == "9609m"
    assert "s7mg".replace("7", "", 1) == "smg"
    print("Transcription imprimée relue", IMPRIME)
    print("Littéral", lire(IMPRIME))
    print("Segmentation", " | ".join(lire(groupe) for groupe in COUPURE))
    variante = [lire(groupe) for groupe in COUPURE]
    assert variante[6] == "rem" and variante[5] == "mbmb"
    variante[6] = "rev"
    print("Variante locale", " | ".join(variante))
    print("Autre coupure du début", " | ".join(lire(g) for g in ("6mh", "2m9", "609m")))
    for image, chiffre, attendu in CONTROLES:
        assert chiffre in nettoyer(index[image]["chiffre"])
        assert lire(chiffre) == attendu
        print("Témoin", image, chiffre, attendu)


if __name__ == "__main__":
    main()
```

## Sortie de référence

```text
Transcription imprimée relue 6mh2m9609m smg93p5sys6m5s7m g 9 836.
Littéral recletrste bentadmbmbrembie n t par.
Segmentation rec | le | trste | ben | tad | mbmb | rem | bient | par
Variante locale rec | le | trste | ben | tad | mbmb | rev | bient | par
Autre coupure du début rec | let | rste
Témoin 1879/18790809-LC15.jpg 96709m triste
Témoin 1880/18800828-LC15.jpg 96709m triste
Témoin 1880/18800912-LC15.jpg 6mh2m9 reclet
Témoin 1880/18800926-LC15.jpg 6mh2m9 reclet
Témoin 1879/18791007-LC15.jpg 6m5mgd83670 remenuparis
Témoin 1880/18801003-LC15.jpg 6mg962dgp836 rentrlundpar
Témoin 1880/18801010-LC15.jpg 6m5836 rempar
```
