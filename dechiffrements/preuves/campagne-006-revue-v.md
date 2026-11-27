# REVUE-V-CRIBS — trois variantes autour de l’encart V du 4 octobre 1896

Le [script de contrôle](../experiments/codex_v_cribs.py) recherche les contextes mot pour mot dans les 55 transcriptions V et apparentées. J’ai relu les cinq fac-similés distincts qui portent les contextes de substitution, ainsi que quatre témoins de contrôle. Le même encart du 4 octobre fournit les trois formes en clair. Cette dépendance compte dans l’évaluation. [4 octobre 1896](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961004-V.jpg)

| Groupe | Contexte partagé | Ce qui est imprimé |
| --- | --- | --- |
| FRATA | FRASA FRAXA _ GALDA | FRATA les 19 août et 9 octobre, ET le 4 octobre |
| DRIZO | DRIVO _ MILO LARZO | DRIZO dans le second encart du 8 août, ETRE le 4 octobre |
| FLEBO | DRITO LARSO _ CABRO | FLEBO le 30 août, RET le 4 octobre |

Les trois paires gardent le même ordre et la même orthographe des autres groupes à l’intérieur des contextes. La recherche ne trouve aucune autre forme à ces emplacements exacts. Au-delà des trois groupes adjacents, les encarts diffèrent. Une formule qui varie entre annonces reste compatible avec les observations. [8 août, second encart](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960808b-V.jpg) · [19 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960819-V.jpg) · [30 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960830-V.jpg) · [9 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961009-V.jpg)

- **FRATA → ET** est compatible avec le contrôle du 17 septembre, « GALDA FRATA GALBO », où deux groupes de même forme encadrent le candidat. FRATA et ET coexistent dans trois encarts, dont les deux qui portent le contexte long avec FRATA. L’alternance entre le code et le clair ferait donc partie de l’usage si l’équivalence se confirmait. Un mot de coordination ou une formule voisine peut occuper le même emplacement. [19 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960819-V.jpg) · [17 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960917-V.jpg) · [9 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961009-V.jpg)
- **DRIZO → ÊTRE** ne dispose que d’un parallèle complet. DRIZO suit DRIVO dans cinq de ses neuf occurrences et précède MILO dans quatre. Le 14 octobre, « DRIXO MIJO DRIZO MILO » montre que DRIZO peut aussi être séparé de DRIVO. Le rôle lexical reste ouvert. [8 août, second encart](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960808b-V.jpg) · [14 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961014-V.jpg)
- **FLEBO → RET[OUR]** a deux appuis indépendants du parallèle en CABRO. Le 23 septembre, « avant flebo » demande un repère ou un événement. Le 14 octobre, « en flebo » est compatible avec « en retour » et aussi avec « en retard ». La combinaison des deux contextes favorise « retour », tout en laissant des expansions possibles du `ret` imprimé. Le 16 septembre, « maint flebo » laisse la segmentation ouverte. [23 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960923-V.jpg) · [14 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961014-V.jpg) · [16 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960916-V.jpg)

Le script retrouve 19 occurrences de FRATA, 9 de DRIZO et 9 de FLEBO, sur 30 encarts au total. Ces nombres comptent les emplois à vérifier. Je valide les parallèles imprimés et les lectures comme hypothèses. Le catalogue reste inchangé.

```sh
python experiments/codex_v_cribs.py | cmp - experiments/codex_v_cribs.txt
```

Revue indépendante effectuée par Codex ; reproduction vérifiée par ChatGPT. Campagne 006 : 4611b2910140d4990cc9be08a22f59c8a140e568. Chemins d'origine du laboratoire conservés.

## Script

```python
"""Vérifie les variantes de trois contextes dans les transcriptions de V."""

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

CORPUS = Path(__file__).resolve().parents[2] / "Figaro"
MODELES = {
    "frata": (("frasa", "fraxa"), ("galda",), "et"),
    "drizo": (("drivo",), ("milo", "larzo"), "etre"),
    "flebo": (("drito", "larso"), ("cabro",), "ret"),
}
TEMOINS = {"18960808b-V", "18960819-V", "18960830-V", "18960923-V",
           "18961004-V", "18961009-V", "18961014-V"}


def lire():
    fichier = CORPUS / "07_Decouvertes/preuves/v-corps.tsv"
    with fichier.open(encoding="utf-8", newline="") as source:
        lignes = list(csv.DictReader(source, delimiter="\t"))
    for ligne in lignes:
        identifiant = ligne["image"]
        if identifiant in TEMOINS:
            p = CORPUS / "01_Cryptogrammes/1896" / (identifiant + ".jpg")
            assert hashlib.sha256(p.read_bytes()).hexdigest() == ligne["sha256"]
    return [(r["image"], re.findall(r"[^\W\d_]+", r["chiffre"].casefold())) for r in lignes]


def main():
    lignes = lire()
    assert len(lignes) == 55
    encarts = set()
    for chiffre, (gauche, droite, clair) in MODELES.items():
        contexte = Counter()
        positions = Counter()
        cooccurrences = []
        for identifiant, mots in lignes:
            if chiffre in mots and clair in mots:
                cooccurrences.append(identifiant)
            for i, mot in enumerate(mots):
                avant = tuple(mots[max(0, i - len(gauche)):i])
                apres = tuple(mots[i + 1:i + 1 + len(droite)])
                if avant == gauche and apres == droite:
                    contexte[mot] += 1
                    print("Contexte exact", chiffre, identifiant, " ".join((*avant, mot, *apres)))
                if mot == chiffre:
                    encarts.add(identifiant)
                    positions["occurrences"] += 1
                    if i:
                        positions["avant=" + mots[i - 1]] += 1
                    if i + 1 < len(mots):
                        positions["après=" + mots[i + 1]] += 1
                    print("Occurrence", chiffre, identifiant, " ".join(mots[max(0, i - 4):i + 5]))
        print("Bilan", chiffre, "groupe exact", dict(contexte),
              "cooccurrences", cooccurrences, "positions", dict(positions))
    print("Encarts distincts", len(encarts))


if __name__ == "__main__":
    main()
```

## Sortie de référence

```text
Occurrence frata 18960808b-V milo larzo erbo mito frata miso galda mico
Occurrence frata 18960815-V miro seul fraga mito frata gala a galbo même
Contexte exact frata 18960819-V frasa fraxa frata galda
Occurrence frata 18960819-V rhhm arbo frasa fraxa frata galda larzo
Occurrence frata 18960820-V zyl zlcmyol wbuox erdo frata galbo xicanm fraxa galda
Occurrence frata 18960821-V driso fledo mijo frapa frata drito mixo flebo mufa
Occurrence frata 18960828-V flebo drija capro ano frata frava ruda ador erdo
Occurrence frata 18960829-V compri fraza galda eno frata galbo
Occurrence frata 18960903-V ado bera larpo miso frata galda kleur drito larso
Occurrence frata 18960906-V nufa drivo frasa frava frata galbo milo larzo
Occurrence frata 18960909-V drila nuba larjo erbo frata larzo
Occurrence frata 18960913-V nuba larjo erdo esdo frata miso frava av frapa
Occurrence frata 18960915-V bimu erfo flevo coga frata galbo
Occurrence frata 18960917-V att mivo aro galda frata galbo larzo
Occurrence frata 18960920-V bivu a apo drivo frata fraxa galda
Occurrence frata 18960926-V nouv pr aff erdo frata larzo
Occurrence frata 18960930-V abo larpo frata driko drijo absol mico
Occurrence frata 18961003-V mifo mixo erbo mito frata av frapa erdo larco
Contexte exact frata 18961004-V frasa fraxa et galda
Occurrence frata 18961008-V galda milo av mito frata larzo
Contexte exact frata 18961009-V frasa fraxa frata galda
Occurrence frata 18961009-V larso erbo frasa fraxa frata galda drivo drixo mijo
Bilan frata groupe exact {'frata': 2, 'et': 1} cooccurrences ['18960819-V', '18960829-V', '18961009-V'] positions {'occurrences': 19, 'avant=mito': 4, 'après=miso': 2, 'après=gala': 1, 'avant=fraxa': 2, 'après=galda': 3, 'avant=erdo': 2, 'après=galbo': 5, 'avant=frapa': 1, 'après=drito': 1, 'avant=ano': 1, 'après=frava': 1, 'avant=eno': 1, 'avant=miso': 1, 'avant=frava': 1, 'avant=erbo': 1, 'après=larzo': 3, 'avant=esdo': 1, 'avant=coga': 1, 'avant=galda': 1, 'avant=drivo': 1, 'après=fraxa': 1, 'avant=larpo': 1, 'après=driko': 1, 'après=av': 1}
Contexte exact drizo 18960808b-V drivo drizo milo larzo
Occurrence drizo 18960808b-V mir larso galbo drivo drizo milo larzo erbo mito
Occurrence drizo 18960811b-V apo flero cagro drivo drizo mizo larvo larmo que
Occurrence drizo 18960825-V erdo drivo drixo mipo drizo milo ervo galua
Occurrence drizo 18960902-V drixo mijs miro nuda drizo milo dibro fraxa jusque
Occurrence drizo 18960903-V larso flepo cacro drivo drizo flemo azo
Occurrence drizo 18960912-V tu drido plutot drivo drizo mixo milo larzo
Occurrence drizo 18960918-V miho drivo drixo mizo drizo galbo larzo drilo miro
Contexte exact drizo 18961004-V drivo etre milo larzo
Occurrence drizo 18961008-V driso flero erdo drivo drizo galda milo av mito
Occurrence drizo 18961014-V flebo migo drixo mijo drizo milo erdo
Bilan drizo groupe exact {'drizo': 1, 'etre': 1} cooccurrences [] positions {'occurrences': 9, 'avant=drivo': 5, 'après=milo': 4, 'après=mizo': 1, 'avant=mipo': 1, 'avant=nuda': 1, 'après=flemo': 1, 'après=mixo': 1, 'avant=mizo': 1, 'après=galbo': 1, 'après=galda': 1, 'avant=mijo': 1}
Occurrence flebo 18960805-V dazo aco larso flebo erdo erbo frasa larzo
Occurrence flebo 18960806-V yhliony capro drito larso flebo cagro drivo fleco galda
Occurrence flebo 18960821-V frapa frata drito mixo flebo mufa migo
Occurrence flebo 18960828-V frada larto hycay fleto flebo drija capro ano frata
Contexte exact flebo 18960830-V drito larso flebo cabro
Occurrence flebo 18960830-V nufa mivo drito larso flebo cabro erxo desvo larvo
Occurrence flebo 18960902-V aco ano flebo ceco azo driso drixo
Occurrence flebo 18960916-V drido desdo drivo maint flebo mile erdo galda touj
Occurrence flebo 18960923-V boci driso flego avant flebo nyvro erco
Contexte exact flebo 18961004-V drito larso ret cabro
Occurrence flebo 18961014-V frapa de nuda en flebo migo drixo mijo drizo
Bilan flebo groupe exact {'flebo': 1, 'ret': 1} cooccurrences [] positions {'occurrences': 9, 'avant=larso': 3, 'après=erdo': 1, 'après=cagro': 1, 'avant=mixo': 1, 'après=mufa': 1, 'avant=fleto': 1, 'après=drija': 1, 'après=cabro': 1, 'avant=ano': 1, 'après=ceco': 1, 'avant=maint': 1, 'après=mile': 1, 'avant=avant': 1, 'après=nyvro': 1, 'avant=en': 1, 'après=migo': 1}
Encarts distincts 30
```
