# Vérification du dictionnaire de la correspondance A. I. M.

Le corpus contient le *Petit dictionnaire des dictionnaires français illustré* de Napoléon Landais, Didier et Cie, Paris, 1860, sous `audit/sources/bibliographie/lexiques/Landais-Petit-dictionnaire.pdf`. SHA-256 de l’exemplaire consulté `febed5ae4b78e549d75564ab7907bacc07827e110e85ed5439bda530d993abc6`. [Fac-similé du Landais](https://archive.org/details/bub_gb_nST0CrtfIkEC)

La méthode est celle de la notice de Müller. Le nombre avant le séparateur renvoie à la page imprimée. Le rang compte les entrées en gras à partir de 1 dans la colonne de gauche, ou de droite lorsque le séparateur est « a ». Une définition qui se poursuit en début de colonne reste rattachée à son entrée. Deux sens qui possèdent chacun leur entrée comptent séparément. Le numéro à fournir à `pdftoppm -f` et `-l` est celui de la page imprimée augmenté de 14. La notice est conservée dans `audit/sources/muller/non-resolus/1882.html`, avec la requête source dans `audit/donnees/collecte-muller.jsonl`. [Formulaire de Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php)

| Groupe | Entrée de l’édition de 1860 | Vue PDF |
|---|---|---|
| 258a17 | Gelée | 272 |
| 102.2 | Châsse | 116 |
| 437.6 | Probable | 451 |
| 565.21 | Vendredi | 579 |
| 373.3 | Neuf, adjectif numéral | 387 |
| 163a17 | Demi, adverbe | 177 |
| 448.14 | Quatre | 462 |
| 406a7 | Pensée | 420 |
| 411a6 | Petit, e | 425 |
| 353.12 | Merci | 367 |
| 401a19 | Pâté | 415 |
| 535a24 | Terrine | 549 |
| 575a4 | Vous | 589 |
| 15a28 | Ajustement | 29 |
| 61.21 | Bidet | 75 |
| 534.23 | Tendrement | 548 |
| 50a5 | Baiser, nom | 64 |
| 329.25 | Lèvre | 343 |
| 400.10 | Partout | 414 |

Pour vérifier la correction du 20 janvier, la page 437 commence par « Privilégié », « Prix », « Probabilisme », « Probabiliste », « Probabilité », « Probable », « Probablement ». À la page 102, « Chasse » précède immédiatement « Châsse ». À la page 163, « Demi, e » précède « Demi, adv. » dans la colonne de droite. Le 25 janvier réemploie 163a17 dans un autre horaire et contient aussi d, r, m et x à côté des groupes numériques. [20 janvier](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820120-AIM.jpg) · [25 janvier](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820125-AIM.jpg)

Pour le 16 février, à la page 61 se succèdent « Bidet », « Bidon », « Bief », « Bien ». La correspondance emploie le groupe 61.24 le 27 juin dans « lettre postée, bien arrivée ». Ce témoin étaye la correction 61.21 → 61.24 en contexte. [16 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820216-AIM.jpg) · [27 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820627-AIM.jpg)
