# Reprise scientifique — AVRIL, LC15, Jane (29/11/2026)

## Priorités
Anbie clos avec réserves à la demande explicite de l'utilisateur. Conserver les deux lectures et les deux clés candidates sans trancher. La lecture financière de 18820407 reste une alternative conditionnelle à l'ancienne lecture ; aucun travail supplémentaire sur Anbie. L'archive OCR complète disponible a été transférée sur le dataset privé `aurlegourdon/figaro-bnf-ocr1875-1900-private` avant le changement de priorité ; ne pas relancer le crible Anbie hors 1882. Les deux archives locales ont les mêmes effectifs annuels de notices entre 1875 et 1896 ; aucune couverture supplémentaire constatée dans le gros fichier.

## AVRIL : mécanisme réutilisable et parallèles matériels
Les images du 30/07/1886, du 20/11/1889 et du 01/01/1893 ont été relues. La première emploie directement les initiales `J. s. f. d. v. e. j. l. d. c. j. d.`. Les deux dernières contiennent la même séquence de six initiales, en alternant des mots imprimés en clair :
- 18891120 : `13. 3. 13. 13. 3. est. 20. 1. 20.`
- 18930101 : `13 - 3 - 5 - 20 - A - 20.`
Le rapprochement de `est` avec 5 (= E) et de `1` (= A) avec A constitue un contrôle matériel interdates du mécanisme, indépendamment de l'expansion « Mon cœur est tout à toi ». Les mots exacts M C T restent non identifiables de façon unique. La formule affective est un candidat fortement motivé, pas un clair strictement confirmé.

Autre parallèle : 18870418 `Les jours 19 12 12 4 22` et 18870805 `Souvenir 13 22 n'est 16 8 12 4 22` partagent `12 4 22` (= L D V). Le contrôle ELTeC antérieur retrouve « loin de vous » 20 fois dans 14 romans. Nouvelle expansion naturelle du second : « Souvenir. Ma vie n'est pas heureuse loin de vous », au lieu de « Mon vieux n'est pas heureux loin de vous ». Le premier peut donner « Les jours sont longs [ou lents] loin de vous ». L'identité du suffixe est matérielle, l'expansion reste conditionnelle.

Autres candidats nouveaux à examiner sans les promouvoir : 18901007 `13 3 5 1 22 DE 16 3 4 12` = « Mon cœur est à vous de près comme de loin » (M C E A V / DE P C D L) ; 18860730 = « Je suis fou/folle/fier de vous et je le dis chaque jour davantage » ; 18890510 = « Je te suis reconnaissant[e] de tout » ; 18880828 = « Tu es la plus adorable des femmes ». Aucun de ces textes n'est établi uniquement par le rechiffrement des initiales.

## LC15 : lectures majoritaires, sans modifier la clé
Fac-similés contrôlés : 18800905, 18791007, 18800926, 18800912, 18790809, 18791021, 18801010, 18801019, 18791015 et les six témoins tardifs 18810816–18820702. L'encart du 05/09 confirme la correction de transcription `5sys`, et non `5ys`; garder les espaces imprimés. Les trois lectures ci-dessous sont proposées pour la catégorie distincte avec réserves en raison des nombreux segments littéraux et de parallèles déjà confirmés, et non de la seule plausibilité littéraire :
- 18800905 : `REC LE TRSTE / BEN / TAD / MBMB / REM BIENT PAR`. « Reç[u] le[ttre]. Tr[i]ste. B[i]en. T'ad[ore]. M. B. M. B. Rev[iendrai ?] bient[ôt à] Par[is]. » Le R-E-M imprimé n'est pas corrigé silencieusement : REV est une variante locale, 5=M reste établi ailleurs.
- 18791007 : `RECULETTRESEXQUIS ESNAIPUECRIREMAISBIENREMENUPARISTADOREBAIJEUNESTRISTEM` (littéral issu de la table ; espaces éditoriaux). « Reçu lettres exquises. N'ai pu écrire, mais bien. Re[v]enu [à] Paris. T'adore. [Bai… jeun…] Triste [M…]. » REVENUPARIS est une restitution locale de REMENUPARIS ; la fin est incertaine.
- 18800926 : `RECLET NULCFASS PENSQTOI TADFOL MBMB`. « Reç[u] let[tre]. […] Pens[e] q[u'à] toi. T'ad[ore] fol[lement]. M. B. M. B. » Le groupe NULCFASS est conservé comme indéterminé.
Ces promotions sont des reclassements de lectures partielles anciennes, pas des découvertes entièrement nouvelles. Aucune entrée stricte modifiée.

## Expériences distantes
- `aurlegourdon/figaro-avril-lc15-jane-private` v1 : soumis, dernier statut observé RUNNING. Recherche OCR des trois familles et reconstruction de 21 patrons AVRIL, avec deux interpolations de n-grammes. Source : corpus BnF incomplet et ELTeC. Aucun OCR seul ne valide un témoin. Script et metadata dans `experiments/kaggle_avril_lc15_jane_20261129/`.
- `aurlegourdon/figaro-lc15-segment-private` v1 : ERROR, données annexes absentes dans le notebook. Log conservé. V2 : soumis avec corpus annexes encodés dans le fichier de script (pas de changement scientifique) ; segmentation à table fixe de LC15 et test borné du modèle homophonique tardif avec deux annonces retenues à part. Dossier `experiments/kaggle_lc15_segment_20261129/`.
- L'ancien essai épistolaire Anbie a échoué HTTP 503 ; ne pas relancer selon le changement de priorité.

Jane : deux lectures déjà classées avec réserves, aucune recherche de caractères résiduels nécessaire. Seul un nouveau témoin indépendant susceptible d'apporter une lecture supplémentaire justifie une suite.

Aucun calcul scientifique local. Pas de modification des réservations ni du compteur strict 295. Avant toute nouvelle promotion AVRIL, distinguer la certitude du mécanisme (initiales) et l'incertitude structurelle de l'expansion.

## Résultat LC15 distant v2, effectivement récupéré
47 romans ELTeC antérieurs ou égaux à 1880 et corpus déchiffré indépendant (hors LC15/AVRIL/VTA), 4 346 802 tokens pondérés ; segmentation terminée en 73,63 s avant le test tardif. Les deux pénalités d'édition produisent plusieurs sorties aberrantes ; aucune lecture supplémentaire n'est validée par le seul score. Le test tardif à 120 démarrages de 25 000 étapes donne des solutions dégénérées à répétitions de E/T/N, et aucune lecture cohérente hors échantillon aux 18/10/1881 et 02/07/1882. Ne pas relancer cette classe de modèle sans contrainte nouvelle. Les trois reclassements précités sont inscrits dans `reports/chatgpt-lectures-avec-reserves-20261129-lc15.tsv` et reposent sur le littéral et les témoins, pas sur le classement LM. Compteur séparé : 7 avec réserves (2 Anbie + 2 Jane + 3 LC15) ; 295 strictes inchangées. Ce sont trois reclassements, non trois déchiffrements entièrement nouveaux.

Sorties intégrales conservées : `lc15_segment.json` SHA256 `02ed4a6c35245f6dafca20c43aeac95f14b73d0aec55aa9e37a9945b92bd3235`, `lc15_late_holdout.json` SHA256 `e38a2d46063ffd300201807a92817b1734d0ebed6f50483de8883e618040774e`. Le second notebook est COMPLETE.

Contrôle de chevauchements des 21 annonces AVRIL par initiales (calcul distant isolé, sans téléphone) : MCETAT est l'unique motif interdates de longueur >=4 maximal ; ses sous-motifs MCE (18891120,18901007,18930101) et ETA (18870519,18891120,18930101) ont trois témoins chacun. LDV : 18870418 et 18870805. MMC, AVD et MSP : deux témoins chacun. Ces répétitions sont des contraintes de sens, non une table mot-à-mot. Le notebook principal reste RUNNING à la dernière consultation. Aucun reclassement AVRIL nouveau n'est compté avant examen des résultats.
