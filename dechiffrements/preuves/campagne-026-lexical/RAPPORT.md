# Campagne 026 — contraintes lexicales et morphologiques, 28 novembre 2026

Commit exécuté 70f625862f7bf81fae0172c6af87cc2a7a45c852 ; [run 46138817467](https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46138817467), job 140959989196, succès. Python 3.12 distant Ubuntu, /usr/bin/time -v python -B historical_lexical.py. CPU user 80,32 s, system 0,23 s, mur 81,01 s, RSS 336960 Kio. Aucun calcul Python Android; PAUSE présente. Les 295 confirmations et les réservations ne changent pas.

## AIM / Landais

Les deux JSON antérieurs sont des relevés documentaires, pas de nouveaux déchiffrements. Copie textuelle avec un LF terminal ajouté aux originaux (22689 et 7199 octets, SHA256 f07117113a4fb652c4631e5ca23dee367656249aec9ab79671e96c346fb13226 et adf5feb1128bd1ab3c6ecb2893dd1b3f7427cee543375c9d24045c61799c42c1). Les empreintes des copies et des cinq TSV byte-identiques aux sources sont dans resultats.json. Sur cinq annonces relues (27/06, 05/07, 07/07, 09/08 et 04/10/1882), 14 occurrences sans séparateur explicite, 10 coordonnées distinctes : 13 références concordent avec la colonne gauche, 1 avec la droite. Jusqu'au 09/08, 13/13 à gauche ; 04/10, 102?22 = Chat à gauche / Chaud (adv) à droite, référence chaud. Convention de défaut utile dans ce petit ensemble rétrospectif mais non universelle. Conserver les deux colonnes.

## M1 — notation ADNCB

69 annonces, source codex_m1_transcriptions.tsv SHA256 288c1006a65cbe03fe0363e8d7c3673927a26a6d19fbe4afb0c28b3e3d3b2e05. Regex de formes avec points/espaces et préfixe a. de/a. d. ; treize occurrences, dix ADNCB et trois NCB. Non compté : 02/06/1888 « ce coin de not. c,b. », non identique à la regex.

Fac-similés relus : 06/06/1888 n. c. b. après dans, 26/10/1888 a. de n.c.b., 07/06/1889 a. de n. c. B., 13/07/1889 a. d. n. c. b., 16/09/1889 en ncb, 06/10/1890 adncb. garde nous deux, 09/06/1892 adncb. Les formes espacées de calibration précèdent septembre 1889 (3 ADNCB, 2 NCB); les formes compactes après (7 ADNCB, 1 NCB), avec occurrences B4 et M9. Cela étaye directement la décomposition ADNCB = A. de N.C.B. et la compression typographique des initiales. D = de dans cette expression est une correspondance morphologique étayée par la forme imprimée, pas une clé générale. A, N, C, B ne sont pas développés avec certitude. La référence à un espace intime et l'invocation protectrice restent des hypothèses. Le témoin 1892 n'est pas aveugle.

## MIG/BMA — segmentation

147 transcriptions originales (32+37+54+24). Groupes numériques définis par les runs décimaux imprimés dans les transcriptions, non par une unité sémantique; peut inclure des nombres en clair. Couverture BMA par les groupes MIG : 94/102 occurrences (inverse 246/350), sans normalisation des frontières. Une suite concaténée commune aux deux signatures : 3111155551111. Les trois fac-similés relus :
- 04/06/1888 MIG : 3.111155. Souvenirs, espoirs. 551111.
- 09/06/1888 MIG : 3.1111.5555. Devise, promesses. 1111.
- 29/01/1890 BMA : 311115 même soif 5551111.
Les trois segmentations et insertions en clair divergent. Contre-exemple concret à la règle « tout groupe délimité par une frontière imprimée est un symbole stable d'un même message » si la concaténation est supposée porteuse du même message. Les unités pourraient chevaucher les frontières; aucune glose littérale ni identité certaine des messages.

## OPQ

Les quatre scripts 021 (bruteforce, constraints, constraints_expanded, recuit) ne contiennent que les groupes du 12/04 et 06/10/1877. 09/10 non utilisé dans ces scripts, mais connu rétrospectivement. Nouvelle contrainte 15.2.14.20.2 / 15.7.14.20.2 : quatre positions identiques, deuxième différente; premier motif ABCDB, second AECDB. Lexiques de paquets Ubuntu, orthographe allemande ancienne et moderne, français, anglais, union. Ce sont des filtres lexicaux modernes, pas des répertoires historiques. Versions, tailles, hashes dans logs/résultats. Recherche bijective, mots entiers, puis union avec préfixes de longueur 3–9 autorisés. Zéro clé compatible avec tous les groupes avril+6 octobre, pour chacun des cinq lexiques (pas de troncature). Donc aucun candidat à transférer au 09/10 depuis cette calibration. 195 paires FR, 114 DE ancienne, 137 DE moderne, 55 EN, 515 union; chaque paire testée contre l'ensemble des autres groupes, aucun prolongement strict, sans troncature. Pas de réfutation générale d'une substitution, des abréviations, noms propres, frontières variables, homophones ou d'une langue non couverte. Le clair allemand « Mit schmerzen » justifie le filtre multilingue. Les résultats incluent les exemples/compteurs et ne sont pas une preuve de lecture.

## Limites

Pas de nouveau clair authentifié. Aucun ajustement du moteur ni entraînement VTA : fichiers de cibles explicitement sélectionnés, dictionnaires publics non issus du corpus; ce n'est pas un audit général StrictScope. Travail de cryptanalyse poursuivi indépendamment. Ne pas répéter le crible 021 ou ces tests sans nouveau discriminant.
