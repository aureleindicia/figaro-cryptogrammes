# Correspondances à groupes de quatre chiffres, 1888–1893

Le [relevé](groupes-quatre-chiffres.tsv) réunit deux annonces de 1888–1889 et cinq annonces de mai 1893. Les transcriptions conservent les suites accolées, les lettres imprimées et les fins de ligne marquées par une barre oblique. Le point d’interrogation indique soit la ponctuation quand il est isolé, soit un chiffre incertain quand il occupe un rang numérique. Les sept fichiers ont été comparés aux JPEG du recensement, avec une empreinte SHA-256 identique pour chacun.

| Groupe | Occurrences liées |
|---|---|
| 2126 | Premier groupe du 15 décembre 1888 et du 2 octobre 1889 |
| 4669 | 15 décembre 1888 et 11 mai 1893 |
| 7924 | 15 décembre 1888 et début des annonces des 12 et 13 mai 1893 |
| 7834 | 2 octobre 1889 et 11 mai 1893 |
| 8962 | 2 octobre 1889 et 14 mai 1893 |
| 0422 | 11, 12 et 13 mai 1893 |
| 7924 7796 | Suite des 12 et 13 mai 1893 |
| 8116, 9306, 5704 | Groupes communs aux annonces des 14 et 15 mai 1893 |

Le 14 mai, le texte imprime les formes « m’5594 » et « 8972ont ». Le 15 mai, il imprime « m’5704 » et « 3433s ». La suite sur deux lignes « 938126 / 011584e » peut se découper en 9381, 2601 et 1584 suivi d’un E. 2601 et 1584 figurent séparément le 14 mai. Les terminaisons en clair permettent de tester si les groupes codent des mots ou des radicaux. Le 14 mai imprime aussi le mot anglais `that`. La clé reste ouverte pour les sept annonces. [1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881215.jpg) · [1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891002-BB.jpg) · [11 mai 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930511-R.jpg) · [12 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930512-R.jpg) · [13 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930513-R.jpg) · [14 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930514-R.jpg) · [15 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930515-R1.jpg)

## Comparaison initiale avec Sittler

Les éditions de 1879 et 1889 ont des lignes imprimées de 00 à 99 et des numéros de page manuscrits. Dans l’exemplaire de 1889, RA3-PA65, RA3-PA70 et RA3-PA88 portent respectivement 83, 88 et 06. En 1879, les folios RA1-PA17 et RA1-PA34 portent 44 et 61. Les archives locales contiennent les folios et l’index OCR. Les numéros manuscrits observés permettent de situer d’autres folios par continuité. [Édition de 1879](https://books.google.com/books/about/Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9.html?id=lFZ9RQuvWCMC) · [Édition de 1889](https://play.google.com/store/books/details/F_J_Sittler_Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9?id=EUVEmRN_BjMC) · [Mode d’emploi](https://www.didiermuller.ch/crypto/codes/sittler.html)

Le premier essai utilise les index OCR de 88 pages situées dans l’exemplaire de 1879 et de 71 dans celui de 1889. Il compare les 24 ordres possibles des quatre chiffres, les 100 décalages de page modulo 100 et trois décalages de ligne (−1, 0, +1). Les meilleures sorties selon la fréquence des mots et des paires du corpus contiennent quelques expressions courtes et demeurent incohérentes à l’échelle des annonces. L’essai laisse ouvertes une pagination choisie par les correspondants, des variantes d’édition et les cellules OCR encore incertaines. Le [script de comparaison](../essai_sittler.py) reproduit ces essais à partir des deux archives locales.

Un deuxième essai cherche une permutation des pages commune aux sept annonces. Le recuit optimise les mots et les enchaînements fréquents dans le corpus, sous les 24 ordres des quatre chiffres. Pour comparaison, un essai témoin mélange les numéros de ligne à l’intérieur de chaque page OCR. Les meilleures sorties des deux essais contiennent des formules courtes, avec des enchaînements incohérents à l’échelle d’un message. Les lectures et les classements restent ouverts pour les sept annonces.
