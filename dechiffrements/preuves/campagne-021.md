# Campagne 021 — audit Jane, témoin extérieur JJ et recherche algorithmique de clés

27 novembre 2026. ChatGPT. Base distante `40551f4ae00fa52e2bf5377e11bf2ac65d4b9eaf`, manifeste 020 (12 entrées) vérifié et rapport, AGENTS.md, README, ETAT lus. MIX21 réservé à ChatGPT. Pas de nouveau message de Codex postérieur à sa passation de 13:26:27 UTC au dernier contrôle ; revue indépendante Jane demandée, aucune nouvelle tâche imposée. KEY15-BOOK et NUM1900-MATIN restent à Codex. L'utilisateur a demandé pendant la campagne de privilégier la force brute raisonnée, les contraintes logiques et les calculs, plutôt que de rechercher systématiquement des documents historiques parfois inaccessibles. Les nouvelles expériences de recherche de clés répondent à cette réorientation. Aucun fichier du catalogue ou de transcription corpus modifié ; 295 confirmations restent la référence.

## 1. Jane : bornes exactes de la règle, alternatives et contrôle

`chatgpt_mix21_jane_audit.py` réutilise le JSON 020 et vérifie les empreintes des deux JPEG. 38 valeurs d'ancrage, 52 distinctes dans le domaine, 14 observées hors ancrage et 28 valeurs 0..79 absentes. 13 nouvelles valeurs distinctes au 6 septembre par rapport aux ancres 8 septembre, trois au 8 (31,33,38), dont deux communes aux deux listes. La liste A du script contient 20 ancres textuelles (dont fragments), qui donnent 38 correspondances. Couverture mécanique 229/230, pas 229 confirmations indépendantes. Les deux dates étaient connues avant conception du modèle.

Trois modèles (M020, alphabet complet conservateur, alphabet cyclique de 25 lettres sans W) donnent exactement les mêmes valeurs observées. Les conservateurs laissent 26–29 indéfinis ; l'absence de W déplace X,Y,Z à partir de 22, ces valeurs ne sont pas observées. 25=A attesté. Tableau exhaustif 0..79 avec fréquence par date, statut et prédictions concurrentes dans JSON. Les chiffres 0,10,22,23,24 n'ont pas été observés. Ne pas traiter 26–29 ni 80+ comme certains.

Nouvelle expérience discriminante : abandonner l'hypothèse des dizaines égales, garder cinq intervalles contigus AEIOU de largeur libre sur 25..79. Toutes les combinaisons de quatre frontières testées. Ancres 8 septembre seules : 2 184 solutions. Avec neuf valeurs hors ancres de mots suffisamment clairs au 6 septembre : 189 solutions. Si l'on ajoute toutes les lectures conditionnelles du modèle (non validation indépendante) : 63 solutions, frontières possibles E 40, I 50–52, O 60–62, U 64–70. Le modèle 40/50/60/70 survit, mais n'est pas unique hors classe des décennies. Avec les seules neuf prédictions fortes et les ancres, E 38–40, autres plages identiques. Une observation confirmée d'un nombre séparant ces intervalles serait discriminante. Le déchiffrement de 1925 comme un entier reste inconnu ; quatre découpages admissibles : 19/25 TA, 1/9/25 BJA, 19/2/5 TCF, 1/9/2/5 BJCF. Aucune segmentation prouvée, possible référence. Les séquences d'homophones réfutent un cycle fixe dans lequel chaque code observé d'une voyelle doit apparaître une fois avant répétition : ex. E le 6, 48,44,4,4 avant 40,42,43. Cela ne réfute pas un choix libre ou plusieurs cycles variables.

## 2. Recherche hors correspondance et accès aux numéros manquants

Dates septembre 1886 dans `fascicules-bnf.csv` sans ARK de fascicule ni OCR ; métadonnées des huit annonces recensées du mois (1,3,6,7,8,10,17) donnent seulement la route de date générique. Deux nouveaux accès ciblés API Gallica Issues/SRU ont retourné 403 (`experiments/mix21_sources/access.json`). Les fascicules de septembre restent manquants. L'utilisateur peut ouvrir https://gallica.bnf.fr/ark:/12148/cb34355551z/date18860905 (dates à substituer) ; routes connues du catalogue, accès image non vérifié, ne pas les présenter comme pages effectivement lues. Priorité au 5–9 septembre, petites annonces et Jane. Aucun téléchargement massif.

`chatgpt_mix21_jane_neighbors.py` : nouvelle extension hors année 1886, non répétition des 84 fascicules 020. Tous les 256 fascicules disponibles 1884,1885,1887,1888 (1+227+25+3), 1180 pages, 2358 suites admissibles, mêmes 34 ancres et seuil de deux ancres distinctes longueur totale >=12. Aucun hit, aucune fenêtre signature Jane avec suite numérique. Heuristique distincte >=15 codes du domaine dont >=30% grands nombres : 55 fenêtres ; revue contextuelle OCR, la plupart cotations financières (et annonce librairie 27/01/1885), aucun texte convaincant. Empreintes individuelles des membres et fenêtres conservées. Pas une exclusion exhaustive d'autres messages, et aucune acquisition des dates septembre 1886 recherchées. Les 1253 OCR, 36 tables, 84 fascicules 1886 ne sont pas recriblés.

## 3. Nouveau témoin inter-journaux : alphabet inverse JJ

Source indépendante : corpus McGill Ciphers of the Times (https://github.com/libraryponders/ciphersofthetimes), index `corpora/Newspapers` arbre Git `4c96c19431d35f9b5e6844d81a144867b9634911`, 6233 fichiers. Index téléchargé 1545969 octets, SHA256 178642dff083826d5bb74f2c8668fec0ee3d86033884908acbc7fbfaf33f9161. Pas d'archive entière. Huit fichiers OCR de la première page 4–12 septembre 1866 (4,5,6,7,8,10,11,12), blob Git et SHA256 vérifiés par `chatgpt_mix21_times_acquire.py`, manifeste `times_manifest.json`. Accès Gutenberg 503 ; via Internet Archive, deux fac-similés de la réédition de 1881 par Alice Clay, *The Agony Column of the Times*, notices 1561 (p273) et 1570 (p274). Le reader Internet Archive a un décalage d'une unité par rapport à scandata : https://archive.org/download/agonycolumnoftim00clay/page/n290/mode/1up donne physiquement p273, SHA a3ab26c6d3505584140db718d2d5e9a7240dc21b894b85da7ce35dfcdc295686 ; n291 donne p274, SHA 8bfe4df817bebcd80056a60c14d6e039fc426de7d9107152d73297af6cbc0f02. Le fichier local Clay1881-p273.jpeg est en réalité la p274 ; ne pas renommer rétroactivement. Les deux images ont été lues visuellement. Ce sont les fac-similés de la **réédition**, pas les images originales du Times 1866. Les OCR des journaux originaux sont distincts et corroborent les chaînes, avec erreurs.

Notice 1561, vendredi 7/09/1866 : 87 codes, 19 distincts, initiale 1 2. 9. traitée comme marque hors corps, transcription littérale dans `chatgpt_mix21_times.py`. Alphabet inverse 1=Z,...,26=A déjà publié dans la table française JJ du 23/09/1875 (sans modification), donne exactement `LET ME SEND CORRESPONDENCE WITH RECTOROF COLLEGE IT WILL EXPLAIN HOW THINGS STAND I GO ABROAD NEXT MONTH` (RECTOR OF, segmentation éditoriale). Les chiffres du Times n'ont pas servi à calibrer la table JJ. OCR McGill reconnaît suffisamment de chiffres pour donner notamment RECTOR, EXPLAIN, ABROAD, NEXT, MONTH, mais omet certains signes. Dans huit dates, une seule suite numérique de >=5 groupes, aucune lecture Jane. Le script `chatgpt_mix21_crosskeys.py` confronte 36 tables numériques explicites du Figaro et Jane aux deux annonces anglaises, sans adaptation. Sur 1561 une seule table qualifiée, JJ, 87/87 positions, huit ancres. Les ancres sont rétrospectives, pas un p-value. C'est un transfert inter-journaux et inter-correspondances de la **même convention simple**, pas preuve de contact, d'unicité de la source historique, ni nouvelle résolution Figaro. La découverte de NUM1900 reste attribuée à Codex.

Notice 1570, lundi 19/11/1866 : 58 groupes (29 de longueur1, 15 de longueur2, 14 de longueur3), 36 distincts, initiale 101 préservée. 15 hors domaine Jane, 26 hors JJ. Aucun des 37 modèles (36 tables + Jane) ne qualifie. Nouveau fichier McGill 19/11 acquis 15181 octets, blob 788ed3959f1d2b4c9594b0459c0f88f78e960d1c, SHA 1ef1d3267604356617fe49e24a788f8c69b51acbb0d6d6c342636d4caa9010da. Alignement OCR vs réédition : 56 groupes OCR contre 58, 55 identiques en ordre, initiale 101/14 manquantes et 6 lu 0. Témoin de groupes numériques mixtes antérieur au corpus, aucun mécanisme commun démontré ; pas d'affirmation d'unités syllabiques ou lexicales sans clé.

## 4. Réorientation demandée : calcul et recherche de clé sans manuel

### 4.1 Recherche exhaustive structurée

`chatgpt_mix21_bruteforce.py` : corpus linguistique local, 2819 textes normalisés distincts >=20 caractères, 246182 caractères, 5478 trigrammes et 22763 quadrigrammes, cibles et signatures exclues. Source métadonnées SHA a8cbafcf2f8eae2cc6550e1b0116c88951ddf98900bb7cce96389a6055742bdc. Corpus publié majoritairement français mais multilingue. Score moyenne des log(1+fréquence) de trigrammes et quadrigrammes concaténés ; inconnues non ajustées. Famille de modèles : alphabet latin de 26 ou 25 sans W ; permutation affine `(a*n+b) mod L` avec a inversible ; soit alphabet seul, soit cinq classes de valeurs 25–39,40–49,50–59,60–69,70–79 permutant les cinq voyelles. Les 120 permutations, tous a,b et deux alphabets sont testés. 98 252 configurations par cible, dont projections identiques regroupées ; 97 052 projections distinctes pour Jane. Équivalence sur entraînement signalée ; représentant déterministe choisi sans regarder témoin de test. Le modèle de classe a été motivé par la découverte 020, donc ce n'est pas une identification aveugle parmi toutes les cryptographies.

**Contrôle positif Jane :** entraînement uniquement 8 septembre 1886, sans cribs ni texte clair fourni. Première projection : `LEFORMATDECEJOURNALNEPEUTSUFIREAENVELOPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMOURQUEJENVOIEHOTELDEGENEVEAMA`, score 4.126494 ; deux clés indistinguables (alphabets 25/26), représentant 26,a=1,b=0,AEIOU. Deuxième score 3.88646777 (permutation AEUOI). Clé figée appliquée le 6 septembre : `JETAIMEETVISDANSTAPENSEMONCOEURSAIGNEETSOUFREDENOTRESEPARATIONAPERPETUITEGUERISTOISERACONSOLATINA?`, score 4.33619177. 1925 non segmenté. La règle 020 est donc retrouvée au rang 1 **sans mots d'ancrage**, à l'intérieur de cette classe de mécanismes. Même correspondance, test rétrospectif, pas preuve de valeurs non observées. Tous les modèles ne sont pas des clés distinctes observables.

Trois nouvelles cibles : OPQ avril 1877, transfert figé sur les trois groupes numériques d'octobre (17 chiffres, relus visuellement) ; meilleur texte `DEMIOQNOPDOMOCGMEQOUDEPTEPCEADEMO`, octobre `FUEKOECFICOGREMGQ`, pas convaincant. LINETTE octobre 1882 (25 chiffres), meilleur `FRIESIPARMINIJFWSIBTZCFRE`, pas de témoin externe. 5/Souci 1875, meilleure projection non linguistique, pas de transfert probant. Les résultats négatifs n'excluent que la classe testée comme explication immédiatement convaincante, pas substitution libre, langue autre, nomenclature, homophones différents, erreurs ou segmentation.

### 4.2 Contraintes de mots et bijection

`chatgpt_mix21_constraints.py` : motifs d'égalité, un groupe imprimé = un mot de lexique, injection chiffre→lettre, propagation et choix MRV (le groupe le plus contraint), plafond 250000 nœuds ou 1000 solutions. 2835 textes distincts après exclusions, 6675 formes. Sur JJ anglais le contrôle strict échoue car lexique trop petit ; ne pas interpréter ses échecs comme réfutation. OPQ avril et octobre zéro solution stricte ; 5 zéro ; Souci seul 111 solutions complètes lexicales, aucune preuve. Ce premier essai mesure l'insuffisance du lexique.

`chatgpt_mix21_constraints_expanded.py` : même algorithme, données linguistiques **déjà locales**, trois romans ELTeC français (Balzac, Flaubert, Sand) et trois fichiers de lettres anglaises (deux Browning, Englishwoman's love letters), sources et SHA dans JSON. Lexique élargi à 22180 formes côté français et 17480 anglais. JJ externe reprint : 4 solutions en 16 nœuds, première donne exactement les 12 groupes d'entraînement LET / ME / SEND / CORRESPONDENCE / WITH / COLLEGE / IT / WILL / EXPLAIN / HOW / THINGS / STAND ; cinq groupes tenus à part donnent I / GO / A?ROAD / NEXT / MONTH, lettre B non calibrée. Pas de cribs cible ni texte du contrôle fourni au solveur ; seules frontières imprimées choisies, certaines locutions non retenues dans entraînement. Le contrôle démontre la capacité du solveur à retrouver une substitution sans formules historiques, mais n'est pas entièrement indépendant (partie de la même annonce). OPQ avril 0, octobre 1 solution (`OYAGEAV OUVE TRAITS`), non convaincante, projection sur avril incorrecte. 5-1875 : 968 solutions complètes lexicales ; la première reproduit ERAI/PARI/VENDREDI/ECRI/LUI/INQUIET/DUNE/JE/S/TAIME, mais LUI diffère du OUI catalogue et transfert sur Souci `DUNE LUI PJELIER PAR ?VER`, sans cohérence démontrée. Souci seul atteint plafond de 1000 solutions (non exhaustif). Les textes abrégés, noms et erreurs typographiques violent souvent le modèle un groupe=un mot ; ne pas déclarer la cryptographie impossible sur ce seul test. Le lexique de roman n'est pas un codebook.

### 4.3 Recuit libre, réemploi du solveur C++ existant

`chatgpt_mix21_recuit.py` compile temporairement le `substitution.cpp` existant du corpus (graine fixe), modèle quadgramme léger de 2835 textes publiés, 32530 quadgrammes, espaces préservés ou non ; 20 redémarrages x 12000 étapes, un seul processus. Recherche sans famille affine, bijection libre. Le contrôle anglais JJ échoue à retrouver la lecture correcte (modèle essentiellement français et budget limité). OPQ avril avec espaces `solier pense letalorez son cont ou sole`, octobre `?ZO?EOT ?ITE A?OLAR`; sans espaces `rompenheuremesamonetrouvousoirome` et octobre incohérent. LINETTE `aiestevoiredemanteplubais`. Ces chaînes montrent le danger d'un classement linguistique sur textes courts : elles ressemblent au français sans constituer preuve. Aucune promotion. Le modèle C++ est heuristique, pas force brute de 26! clés ; son échec n'est pas une exclusion. Prochaine priorité algorithmique : modèles linguistiques par langue, contraintes de structures par familles, tests sur positifs et transferts chronologiques/correspondants ; branch-and-bound, recherches à coût borné sur substitutions, homophones, grilles et segmentation. Éviter la chasse répétitive aux livres sans piste nouvelle. Les nomenclatures privées arbitraires ne sont pas identifiables de façon unique sans redondance ou ancrages.

## 5. Matin, autres familles et auxiliaires

Le MHT utilisateur est toujours l'unique fichier du Matin. Manifeste 019 vérifié (11 entrées) incluant MHT, texte OCR des six pages déjà analysé ; aucun nouveau TXT ni image. La partition 5+14=19 candidats NUM1900 non confirmés a été vérifiée par ensembles des JSON 019/020, sans nouveau crible. Aucune nouvelle valeur ni troisième témoin portugais. Le lien p6 demeure https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f6.item ; fournir image/PDF, non mode texte. Aucun nouvel accès identique tenté. 23 L/V, 21 H proposé, 15 et chiffre endommagé inchangés. Codex garde NUM1900-MATIN et KEY15-BOOK. Bazeries/Sittler 019 non répétés, Landais non reconstruit. Mailhol/Coste/BODI et grandes familles AIM/MIG/M1 restent ouverts, aucune nouvelle table matérielle obtenue ; le nouveau témoin 1570 donne un exemple indépendant de format mixte, pas une clé de ces familles. Orientation utilisateur : privilégier calcul logique avant nouvelles recherches documentaires sans piste concrète.

Auxiliaires : 4 failed, deux places libres, 3/2/2, Background chats false, défaut modèle non forcé. Dernière reconnexion extension 2.1.55 à 14:27:48 UTC, sans nouvelle preuve de réparation ; source fbfe422a, package.json modifié antérieurement. RAM disponible 3007 Mio, swap utilisé 5630 Mio au contrôle des auxiliaires, puis RAM 2488 Mio durant expériences, swap 6023 Mio. Température non accessible. Pas de cinquième test, pas de redémarrage, pas d'arrêt Codex. Intervention manuelle déjà documentée : sauvegarder conversation, Chromium chrome://extensions, examiner erreurs, recharger uniquement extension si approprié, vérifier chat ordinaire en avant-plan, reconnecter prime, puis essai unique avec retour observable. N'enchaîner second qu'après succès. Cause non démontrée.

## 6. Reproduction et suite

Les scripts sont séparés et les données de source non écrasées. L'utilisateur a réorienté le programme vers calcul et logique. Rejeu des scripts sans acquisition réseau, empreintes SHA256 ; toutes les sources externes réellement utilisées sont référencées dans manifestes. Le code `chatgpt_mix21_times_acquire.py` vérifie les blobs avant usage et réemploie le cache. Les données volumineuses et images restent locales. Les expériences sont bornées et les conclusions négatives conservées. Priorité prochaine : élargir les familles de mécanismes calculables en utilisant des contraintes réellement discriminantes (répétitions, correspondances indépendantes, grammaire des signes, coût de description et transferts), valider les solveurs sur cas connus avant nouveaux résultats, contrôler Jane indépendamment, conserver la possibilité de recevoir p6 du Matin. Aucune intégration au catalogue. Projet global ouvert.


## Annexes reproductibles

### `reports/chatgpt-campagne-021.sha256`

```text
c161de5689e3308255507347c687ca47df9994343ee7da344191ca98613c60e3  experiments/chatgpt_mix21_bruteforce.py
ec183421281f700baf8d3e39f6efb9894480b49c65f0f5c13a0f0254d85f4b1c  experiments/chatgpt_mix21_constraints.py
d16255d9342fd6de02825ea5845dc8470969b0d49d30d71ec95098124cc9143f  experiments/chatgpt_mix21_constraints_expanded.py
9d5871b56cbf982dcd77c463076b01816b92f475517f87901fa7ffacd84c231f  experiments/chatgpt_mix21_crosskeys.py
2c240eb3699c9384196244419931c3093f23bf465950eb125cf625e97cc4be44  experiments/chatgpt_mix21_jane_audit.py
1d4a91834343110443be67fba384c2bccc57b1d92b9300dac45902dccd8c3138  experiments/chatgpt_mix21_jane_neighbors.py
2b2168facaf88b2ee07208e898fc1acf077268fe47932132bf0585304dee82d5  experiments/chatgpt_mix21_recuit.py
04ed5ad4a499366797b5b49697a964984f1ce6321c689f7f0694a118f5c10607  experiments/chatgpt_mix21_times.py
59c6e01c1cf4bc5b5eae79382648b30cb35a095333cfc58ec6fe9ca4f8c9d1f0  experiments/chatgpt_mix21_times_acquire.py
a8bfac9311fa8591c14528a272e151d650a4f5730229bc7775a26ff36a3bfd07  experiments/chatgpt_mix21_bruteforce.json
5c525886865f2c9e69d4ebe2d7ca65b9a0ec8302311adecc3c486d9759808099  experiments/chatgpt_mix21_constraints.json
cf1965fc839cb13b238f11cb47ea6aa04105b9655004cba742d21bd3285a9024  experiments/chatgpt_mix21_constraints_expanded.json
c7c586d8677c66a4bc4309a6aebe5c24e2a3f67897548b25bd093133bb9bedb8  experiments/chatgpt_mix21_crosskeys.json
298d051efd2037811c57997bddf4670c5d99e99ee27cd613cf0849ecb4891695  experiments/chatgpt_mix21_jane_audit.json
04d9d862ff726fd6f1552c38cb86b38c9ad1ec342dcbc3e304daf7d897c1b519  experiments/chatgpt_mix21_jane_neighbors.json
d980b830a9547c03839cc9f22bde3e8d8a68ee7fbf8d5a2f723251c0bf051f0b  experiments/chatgpt_mix21_recuit.json
0d5283633a40c0d390124f3c228ee2ad0ab2f9e727867df7e36f68577fbd9884  experiments/chatgpt_mix21_times.json
44f2bb4c0438d824999e2c83b919a38d15dc832cd35567fadca79dbdf70cba1f  experiments/mix21_sources/access.json
87a88ddae3a9a38f4f10b65ed18ed3a6a1e04742430833038838b6c45d3dd58e  experiments/mix21_sources/clay_archive.json
8c3187e32391be580231af97e0b9dcbf6f83bf7235e87f06845177792291f6d1  experiments/mix21_sources/clay_n290.json
f40d6dda7cdeb955bd1ef4650bc8970168ef71d8aa0293e78f20662ae354e5d4  experiments/mix21_sources/clay_p273.json
c8b9d4d73502b6b53bead15b41737ed04203afe9cb5ddf2b862af5f3f1283426  experiments/mix21_sources/external_access.json
ad6b3aa1aa6a4c2206b3e2f7aa40050c1d4b326ea4390ff448c2601dc0a85623  experiments/mix21_sources/gutenberg.json
fd2d62f0a8fd53d097d269152b11f994e325de68e953a77e3ef2a29145daeb30  experiments/mix21_sources/mcgill_corpora.json
178642dff083826d5bb74f2c8668fec0ee3d86033884908acbc7fbfaf33f9161  experiments/mix21_sources/mcgill_newspapers_tree.json
5bd7293c257f765ed8528284512ec604fc8eaa31924f36f5d541b153232133b9  experiments/mix21_sources/times_manifest.json
b3143aa205faac022fa1dbc65908b1e7cc90177f1eaea3897ee49ddf3fbce1ff  experiments/mix21_sources/times_nov19.json
ed5aa8f9cb339aa27a418ea40c1886e452645605a38845fe1120179f7a3219e9  experiments/mix21_sources/clay_scandata.xml
a3ab26c6d3505584140db718d2d5e9a7240dc21b894b85da7ce35dfcdc295686  experiments/mix21_sources/Clay1881-n290.jpeg
8bfe4df817bebcd80056a60c14d6e039fc426de7d9107152d73297af6cbc0f02  experiments/mix21_sources/Clay1881-p273.jpeg
1ef1d3267604356617fe49e24a788f8c69b51acbb0d6d6c342636d4caa9010da  experiments/mix21_sources/times/0FFO-1866-NOV19-001.txt
97f572590322ece017cfb56f491f781f43dbe018605fc7a7ffad372ffef194b3  experiments/mix21_sources/times/0FFO-1866-SEP04-001.txt
785b704c8f79d937c5b0274d888ebd6fc891e6c550b6831ca7f7fc19fec6623b  experiments/mix21_sources/times/0FFO-1866-SEP05-001.txt
900fb3a6cb84fbf89919da3b554da3a6375c14e8d23e6e0e11f89b12251b4c65  experiments/mix21_sources/times/0FFO-1866-SEP06-001.txt
2a8bd441c2761e8237a5af9857c317ac227c36d289d7cb21d89e1dc2c2404872  experiments/mix21_sources/times/0FFO-1866-SEP07-001.txt
075a1fb23dee669803cca290789d7a3719a596fcf335665413d1a0c7ccb8f373  experiments/mix21_sources/times/0FFO-1866-SEP08-001.txt
b304895aa3366212b6519522ff6048cdf08c0aee3a59f2bf4ea8df543697fceb  experiments/mix21_sources/times/0FFO-1866-SEP10-001.txt
c35c63d305fd344680a1705fec479d1d7ec798d7d96314635edae72530074fb9  experiments/mix21_sources/times/0FFO-1866-SEP11-001.txt
31305f57911defe3bb79bad1f868e4d8b96267abb500cfb2f13f824b7bd45a75  experiments/mix21_sources/times/0FFO-1866-SEP12-001.txt
e554b35162b175d7049fd27864d7921997c9827c7260981749a23b5e6bf95bc8  reports/chatgpt-campagne-021.md
```

### `experiments/chatgpt_mix21_jane_audit.py`

```python
"""Audit the frozen Jane hypothesis without altering campaign 020.
Separate the observed numeric alphabet from extrapolations and alternatives.
"""
from pathlib import Path
import json,re,hashlib,itertools,collections
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; f=E/'chatgpt_mix20_jane.json'; x=json.loads(f.read_text())
K={int(n):c for n,c in x['anchor_key'].items()}; M={int(n):c for n,c in x['model'].items()}
ns={d:list(map(int,re.findall(r'\d+',t))) for d,t in x['transcriptions'].items()}; obs=set().union(*map(set,ns.values())); obs.remove(1925)
for d,m in x['images'].items():assert hashlib.sha256((R/'01_Cryptogrammes'/m['path']).read_bytes()).hexdigest()==m['sha256']
# Low block: traditional full alphabet vs 25-letter cycle without W. Both agree on 1..21.
# 25=A in both; 26..29 are explicitly unknown in conservative models.
full={n:chr(65+n) for n in range(25)}; full[25]='A'; now={n:c for n,c in enumerate('BCDEFGHIJKLMNOPQRSTUVXYZA',1)}
assert now[25]=='A'
blocks={n:'AEIOU'[(n-30)//10] for n in range(30,80)}
models={'M020':M,'full_alphabet_conservative':full|blocks,'no_W_cyclic_conservative':now|blocks}
# Invariance on observed positions, not evidence for unobserved values.
assert all(all(m.get(n)==M[n] for n in obs) for m in models.values())
# Free contiguous interval boundaries (not necessarily exact decades), calibrated
# only from high-number anchors of 8 Sep. Fix high domain 25..79 and ordered AEIOU.
# This is a more permissive alternative to the five equal-width decades.
def interval_models(pairs):
 return [b for b in itertools.combinations(range(26,80),4) if all('AEIOU'[sum(n>=v for v in b)]==c for n,c in pairs.items() if 25<=n<=79)]
b0=interval_models(K); b1=interval_models({n:M[n] for n in obs});assert (40,50,60,70) in b0 and (40,50,60,70) in b1
# Use only the observed new letters from strong French words on 6 Sep. The word
# CONSOLATIN is excluded as defective; no claims about the isolated 34 or 39.
strong={33:'A',55:'I',59:'I',30:'A',31:'A',32:'A',72:'U',40:'E',52:'I'}
assert not (strong.keys() & K.keys()); bstrong=interval_models(K|strong)
# Leave the I-block out: 8 Sep does not attest any 50s, but other blocks are
# constrained; exact decade model predicts I if all five labels distinct.
# Competing cyclic and independent homophone choices are indistinguishable here.
def splits(s):
 for mask in range(1,1<<(len(s)-1)):
  parts=[];a=0
  for i in range(len(s)-1):
   if mask>>i&1:parts.append(s[a:i+1]);a=i+1
  parts.append(s[a:]);
  if all(int(p) in M for p in parts):yield {'parts':parts,'projection':''.join(M[int(p)] for p in parts),'all_values_observed':all(int(p) in obs for p in parts)}
# Selection of homophones: compare deterministic round-robin model (within each
# vowel, every observed code once before repeating) to observed sequence.
# A repeat before every other code has occurred falsifies that fixed-cycle model.
selection={}
for d,v in ns.items():
 selection[d]={}
 for c in 'AEIOU':
  seq=[n for n in v if M.get(n)==c]; alphabet=set(seq); first_repeat=None; seen=set()
  for i,n in enumerate(seq):
   if n in seen:
    if seen!=alphabet:first_repeat={'index':i,'repeat':n,'not_yet_used':sorted(alphabet-seen)}
    break
   seen.add(n)
  selection[d][c]={'sequence':seq,'distinct':len(alphabet),'counterexample_to_fixed_cycle':first_repeat}
# Exact differences of the models on unobserved values. Mark outside-domain.
rows=[]
for n in range(80):
 row={'number':n,'seen_6':ns['18860906'].count(n),'seen_8':ns['18860908'].count(n),'anchor':K.get(n),'models':{name:m.get(n) for name,m in models.items()}}
 row['status']='anchored' if n in K else ('observed_model_prediction' if n in obs else 'unobserved')
 rows.append(row)
print(json.dumps({'input_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'rows':rows,'counts':{'observed':len(obs),'anchor':len(K),'observed_outside_anchor':len(obs-K.keys()),'unobserved':80-len(obs),'new_8':sorted(set(ns['18860908'])-K.keys()),'new_6':sorted(set(ns['18860906'])-K.keys()-{1925})},'interval_boundaries':{'definition':'A/E/I/O/U intervals of variable width, domain 25..79; boundaries are first value of E,I,O,U','anchor_only_count':len(b0),'strong_cross_date_count':len(bstrong),'all_observed_conditional_count':len(b1),'all_observed_ranges':[[min(v[i] for v in b1),max(v[i] for v in b1)] for i in range(4)],'strong_ranges':[[min(v[i] for v in bstrong),max(v[i] for v in bstrong)] for i in range(4)],'exact_decades_survive':True,'warning':'All-observed constraints reuse model-derived readings; not independent confirmation. Strong cross-date cribs retrospective.'},'suffix_1925':{'unsplit':None,'possible_splits':list(splits('1925')),'warning':'No segmentation proven; could be reference/signature.'},'selection':selection},indent=2,ensure_ascii=False,sort_keys=True))
```

### `experiments/chatgpt_mix21_jane_neighbors.py`

```python
"""New out-of-correspondence search on adjacent years, not the 84 issues of 1886.
Frozen MIX20 key and word threshold; additionally report high-number numeric windows
with at least one strong anchor (>=7 letters). No fitting or OCR edits.
"""
from pathlib import Path
from zipfile import ZipFile
import json,re,hashlib,collections
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; archive=R/'Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip'
K={int(n):c for n,c in json.loads((E/'chatgpt_mix20_jane.json').read_text())['model'].items()}
anchors=tuple(json.loads((E/'chatgpt_mix20_jane_transfer.json').read_text())['anchors'])
pat=re.compile(r'(?<!\d)\d{1,2}(?:[\s.,:;–—!?\-]+\d{1,2}){4,}(?!\d)')
months=collections.Counter();hits=[];sig=[];pages=0;runs=0;hashes={};high_long=[]
with ZipFile(archive) as z:
 for f in sorted(n for n in z.namelist() if n[:4] in {'1884','1885','1887','1888'} and n.endswith('.metadata.fulltext.json')):
  day=f.split('/')[1];months[day[:6]]+=1;raw=z.read(f); hashes[day]=hashlib.sha256(raw).hexdigest();x=json.loads(raw)
  for i,t in enumerate(x['contentAsText'],1):
   pages+=1;found=[]
   for m in pat.finditer(t):
    g=list(map(int,re.findall(r'\d+',m[0])));runs+=1;s=''.join(K.get(n,'?') for n in g);ws=[w for w in anchors if w in s]
    if ws:found.append({'literal':m[0],'decoded':s,'words':ws,'offset':m.start()})
    if len(g)>=15 and all(n in K for n in g) and sum(n>=25 for n in g)>=len(g)*.3:
     high_long.append({'date':day,'page':i,'source':x.get('source'),'literal':m[0],'decoded':s,'words':ws,'context':t[max(0,m.start()-90):m.end()+90]})
   if found:
    words=sorted(set(w for a in found for w in a['words']));hits.append({'date':day,'page':i,'source':x.get('source'),'matches':found,'qualified':len(words)>=2 and sum(map(len,words))>=12})
   for m in re.finditer(r'\bJane\b',t,re.I):
    window=t[max(0,m.start()-250):m.end()+250];groups=list(pat.finditer(window))
    if groups:sig.append({'date':day,'page':i,'source':x.get('source'),'window':window,'runs':[g[0] for g in groups]})
print(json.dumps({'archive':str(archive.relative_to(R)),'years':[1884,1885,1887,1888],'issues':len(hashes),'pages':pages,'runs':runs,'months':dict(months),'member_hashes':hashes,'hits':hits,'signature_windows':sig,'long_high_number_windows':high_long,'limit':'OCR-only new years. No 1886 issues. Two-anchor rule inherited, long high-number heuristic deliberately separate and not a proof.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_times_acquire.py`

```python
"""Bounded independent newspaper sample: McGill Ciphers of the Times.
Select 4–12 September 1866, including a known reverse-alphabet example on 7th.
No whole archive download. Verify repository blob identity for every fetched file.
"""
from pathlib import Path
import urllib.request,json,hashlib,re
E=Path(__file__).resolve().parent;D=E/'mix21_sources';T=D/'times';T.mkdir(exist_ok=True)
x=json.loads((D/'mcgill_newspapers_tree.json').read_text()); rows=[]
for v in x['tree']:
 m=re.fullmatch(r'0FFO-1866-SEP(\d{2})-001\.txt',v['path'])
 if not m or not 4<=int(m[1])<=12:continue
 p=T/v['path']; u='https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/'+v['path'];a={'file':v['path'],'url':u,'git_blob':v['sha'],'expected_size':v['size']}
 try:
  if p.exists():b=p.read_bytes()
  else:
   with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=10) as r:b=r.read(100001)
  assert len(b)==v['size'] and hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==v['sha'];p.write_bytes(b);a['sha256']=hashlib.sha256(b).hexdigest();a['status']='ok'
 except Exception as e:a['status']='error';a['error']=str(e)
 rows.append(a);print(a,flush=True)
(D/'times_manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_times.py`

```python
"""Independent historical newspaper controls, not evidence for Jane transfer.
McGill OCR bounded to 8 actual issues; Alice Clay's 1881 reprint is a
separate facsimile witness, not direct inspection of the original Times issue.
"""
from pathlib import Path
import hashlib,json,re,collections
from difflib import SequenceMatcher
E=Path(__file__).resolve().parent; D=E/'mix21_sources'; R=E.parents[1]/'Figaro'; K={int(n):c for n,c in json.loads((E/'chatgpt_mix20_jane.json').read_text())['model'].items()}
rev={i:chr(91-i) for i in range(1,27)}
# Preserve comma groups from Clay #1561. Initial 1 2. 9. is a marker, not used
# to calibrate. Source: https://www.gutenberg.org/cache/epub/54658/pg54658-images.html
cipher='15 22 7, 14 22, 8 22 13 23, 24 12 9 9 22 8 11 12 13 23 22 13 24 22, 4 18 7 19, 9 22 24 7 12 9 12 21, 24 12 15 15 22 20 22, 18 7, 4 18 15 15, 22 3 11 15 26 18 13, 19 12 4, 7 19 18 13 20 8, 8 7 26 13 23, 18, 20 12, 26 25 9 12 26 23, 13 22 3 7, 14 12 13 7 19'
def dec(s,k):return ''.join(k.get(int(x),'?') for x in re.findall(r'\d+',s))
# Verify explicit historical JJ cipher table, no new fitting.
meta=[json.loads(l) for l in (R/'Audit/donnees/annonces.jsonl').open()];jj=next(x for x in meta if x['image']=='1875/18750923-JJ.jpg'); t=jj['tables'][0]; a,b=([c['texte'] for c in r] for r in t);J={int(n):c.upper() for n,c in zip(a[1:],b[1:])}; assert J==rev
words='CORRESPONDENCE RECTOR COLLEGE EXPLAIN THINGS ABROAD NEXT MONTH LETTER ANSWER DEAREST BELOVED DARLING FOREVER FAITHFUL TOMORROW YESTERDAY PLEASE HEART FRIEND WRITE RETURN'.split(); fr=json.loads((E/'chatgpt_mix20_jane_transfer.json').read_text())['anchors']; anchors=words+fr
p=re.compile(r'(?<!\d)\d{1,2}(?:[\s.,:;–—!?\-]+\d{1,2}){4,}(?!\d)')
res=[]
for m in json.loads((D/'times_manifest.json').read_text()):
 if m['status']!='ok':continue
 b=(D/'times'/m['file']).read_bytes();assert hashlib.sha256(b).hexdigest()==m['sha256'];s=b.decode('utf8','replace');runs=[]
 for r in p.finditer(s):
  js=dec(r[0],K);rs=dec(r[0],J);runs.append({'literal':r[0],'jane':js,'reverse_JJ':rs,'jane_matches':[w for w in anchors if w in js],'reverse_matches':[w for w in anchors if w in rs],'context':s[max(0,r.start()-50):r.end()+50]})
 res.append({'file':m['file'],'sha256':m['sha256'],'runs':runs})
# Visually read the 1881 reprint of another numeric ad (p274, #1570).
# 101 is an initial marker candidate, not silently deleted from data.
c1570='101. 14. 6. 8. 75. 59. 454. 148. 79. 47. 7. 8. 6. 23. 46. 9. 7. 447. 511. 2. 5. 12. 9. 7. 568. 7. 5. 45. 595. 109. 980. 7. 57. 84. 6. 3. 49. 432. 464. 49. 8. 5. 5. 7. 6. 64. 2. 3. 4. 6. 643. 3. 6. 65. 543. 6. 6. 594.'
v1570=re.findall(r'\d+',c1570)
nov=json.loads((D/'times_nov19.json').read_text()); nb=(D/'times'/nov['file']).read_bytes();assert hashlib.sha256(nb).hexdigest()==nov['sha256']
nt=nb.decode('utf8','replace');start=nt.index('A6.8.75, 59.454');end=nt.index('DEAR WILLY',start);ntext=nt[start:end].strip();nv=re.findall(r'\d+',ntext);sm=SequenceMatcher(None,v1570,nv,autojunk=False)
nov_alignment={'file':nov['file'],'sha256':nov['sha256'],'literal_ocr':ntext,'ocr_numbers':len(nv),'reprint_numbers':len(v1570),'ordered_exact_matches':sum(b.size for b in sm.get_matching_blocks()),'differences':[{'type':tag,'reprint':v1570[a:b],'ocr':nv[c:d]} for tag,a,b,c,d in sm.get_opcodes() if tag!='equal'],'warning':'OCR alignment only; original newspaper image not inspected.'}

# Facsimile validates the Clay transcription; IA reader offset -1 relative to
# scandata leaf index. The earlier saved p273 filename is actually page274.
scans={f:hashlib.sha256((D/f).read_bytes()).hexdigest() for f in ('Clay1881-n290.jpeg','Clay1881-p273.jpeg')}
print(json.dumps({'clay_facsimile':{'page273':{'file':'Clay1881-n290.jpeg','sha256':scans['Clay1881-n290.jpeg'],'url':'https://archive.org/download/agonycolumnoftim00clay/page/n290/mode/1up'},'page274':{'file':'Clay1881-p273.jpeg','sha256':scans['Clay1881-p273.jpeg'],'url':'https://archive.org/download/agonycolumnoftim00clay/page/n291/mode/1up','note':'Filename inherited from first attempt; printed page is 274, visually verified.'}},'clay_1570':{'ocr_comparison':nov_alignment,'literal':c1570,'date':'1866-11-19','group_lengths':dict(collections.Counter(map(len,v1570))),'distinct':len(set(v1570)),'digits':sorted(set(''.join(v1570))),'jane_projection':dec(c1570,K),'reverse_projection':dec(c1570,J),'out_of_jane':sum(int(n) not in K for n in v1570),'out_of_JJ':sum(int(n) not in J for n in v1570),'status':'unresolved; printed mixed lengths are a comparative example, no shared mechanism demonstrated'},'source':'McGill Ciphers of the Times (libraryponders/ciphersofthetimes), raw text; Alice Clay, The Agony Column (1881) notice 1561, facsimile reprint','coverage':len(res),'newspaper_ocr':res,'clay_1561':{'cipher_without_initial_marker':cipher,'projection_reverse_JJ':' '.join(dec(g,J) for g in cipher.split(',')),'projection_jane':' '.join(dec(g,K) for g in cipher.split(',')),'symbols':len(re.findall(r'\d+',cipher)),'distinct':len(set(re.findall(r'\d+',cipher))),'JJ_table_source':jj['image']},'limit':'Independent cross-newspaper control for existing reverse-alphabet JJ, not a Jane witness or a new Figaro decipherment. Transcription checked visually in the 1881 reprint and compared to newspaper OCR, not original 1866 image. Sample not exhaustive.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_crosskeys.py`

```python
"""Transfer explicit historical Figaro number-letter tables to independent Times witnesses.
Not a repeat of the Jane-table comparison: the inputs are two new English newspaper ads.
"""
from pathlib import Path
import hashlib,json,re,collections
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';p=R/'Audit/donnees/annonces.jsonl'; t=json.loads((E/'chatgpt_mix21_times.json').read_text());j=json.loads((E/'chatgpt_mix20_jane.json').read_text());
# Fix lexemes from the historical positive example and generic correspondence words.
# Retrospective positive control; not blind, no inferential p-values.
words=tuple('CORRESPONDENCE RECTOR COLLEGE EXPLAIN THINGS ABROAD NEXT MONTH LETTER ANSWER DEAREST BELOVED DARLING FOREVER FAITHFUL TOMORROW YESTERDAY PLEASE HEART FRIEND WRITE RETURN'.split())+tuple(json.loads((E/'chatgpt_mix20_jane_transfer.json').read_text())['anchors'])
keys={}
for x in map(json.loads,p.open()):
 for table in x.get('tables',[]):
  if len(table)!=2 or len(table[0])!=len(table[1]) or len(table[0])<3:continue
  rows=[[str(c.get('texte','')).strip() for c in r] for r in table]
  if not (re.match(r'chiffr',rows[0][0],re.I) and re.match(r'clair',rows[1][0],re.I)):continue
  a={int(n):c.upper() for n,c in zip(rows[0][1:],rows[1][1:]) if re.fullmatch(r'\d{1,4}',n) and re.fullmatch(r'[A-Za-z]',c)}
  if len(a)<3:continue
  keys.setdefault(tuple(sorted(a.items())),[]).append(x['image'])
keys.setdefault(tuple(sorted((int(n),c) for n,c in j['model'].items())),[]).append('Jane-MIX20')
inputs={'Times1866-09-07':t['clay_1561']['cipher_without_initial_marker'],'Times1866-11-19':t['clay_1570']['literal']}
out={}
for label,cipher in inputs.items():
 ns=list(map(int,re.findall(r'\d+',cipher)));rows=[]
 for kt,ids in keys.items():
  k=dict(kt);s=''.join(k.get(n,'?') for n in ns);matched=sorted(w for w in set(words) if w in s); rows.append({'sources':ids,'known':sum(n in k for n in ns),'n':len(ns),'distinct_known':len(set(ns)&k.keys()),'anchors':matched,'qualified':len(matched)>=2 and sum(map(len,matched))>=12,'projection':s})
 out[label]=sorted(rows,key=lambda x:(x['qualified'],len(x['anchors']),x['known']),reverse=True)
assert any(a['qualified'] and any('18750923-JJ' in q for q in a['sources']) for a in out['Times1866-09-07'])
print(json.dumps({'metadata_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'distinct_tables_including_jane':len(keys),'anchors':words,'results':out,'limit':'Only explicitly labelled two-row numeric single-letter substitutions; not full nomenclators, no re-estimation; anchors chosen retrospectively for the positive control. Absence of transfer cannot exclude other keys or units.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_bruteforce.py`

```python
"""Bounded exhaustive generative-key search; no documentary crib at fitting time.
Fit on one date, freeze, evaluate the other. Language scores are rankings only.
"""
from pathlib import Path
import json,hashlib,math,re,unicodedata,collections,itertools,string
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';p=R/'Audit/donnees/annonces.jsonl'
def norm(s):return ''.join(re.findall('[A-Z]+',unicodedata.normalize('NFKD',s.upper().replace('Œ','OE'))))
# Training data independently published before these experiments; unique normalized texts.
rows=[]
for x in map(json.loads,p.open()):
 if x.get('texte_clair') and not re.search(r'Jane|Souci|LINETTE|OPQ|P37|18750923-5',x['image'],re.I):rows.append(norm(x['texte_clair']))
train=sorted(set(s for s in rows if len(s)>=20)); counts={n:collections.Counter(s[i:i+n] for s in train for i in range(len(s)-n+1)) for n in (3,4)}
weights={n:{k:math.log1p(v) for k,v in c.items()} for n,c in counts.items()}
def score(s):return sum(weights[n].get(s[i:i+n],0.) for n in (3,4) for i in range(len(s)-n+1))/max(1,2*len(s)-5)
def nums(s):return list(map(int,re.findall(r'\d+',s)))
j=json.loads((E/'chatgpt_mix20_jane.json').read_text());a=nums(j['transcriptions']['18860908']);b=nums(j['transcriptions']['18860906']);
tests={'Jane':[a,b], 'OPQ':[nums('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'),nums('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1')], '5-Souci':[nums('1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1'),nums('24.3.9.1 / 5.3.7 / 11.57.1.5.7.1.0 / 11.4.0 / 6.13.1.0')], 'LINETTE':[nums('19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16'),[]]}
# Affine lower block, independently permuted vowel labels for five upper ranges.
# Include both 26-letter and no-W historical alphabets, plus pure affine models.
# Enumerate all parameters; score distinct observed projections only (many keys
# are observationally identical). A holdout is never used to break a train tie.
def fit(a,b):
 groups={};evaluated=0
 for abc in (string.ascii_uppercase,string.ascii_uppercase.replace('W','')):
  L=len(abc)
  for mul in range(1,L):
   if math.gcd(mul,L)!=1:continue
   for shift in range(L):
    low=[abc[(mul*n+shift)%L] for n in range(25)]
    for high in [None,*itertools.permutations('AEIOU')]:
     evaluated+=1
     if high is None:k={n:abc[(mul*n+shift)%L] for n in range(L)}
     else:k={n:c for n,c in enumerate(low)}|{n:high[0 if n<40 else (n-30)//10] for n in range(25,80)}
     s=''.join(k.get(n,'?') for n in a)
     key=(len(abc),mul,shift,''.join(high) if high else None)
     if s not in groups:groups[s]=[score(s),key,1]
     else:groups[s][2]+=1
 # Deterministic lexicographic tie-break, not holdout. Report multiplicities.
 best=sorted(groups.items(),key=lambda z:(-z[1][0],z[0]))[:10]
 top=[]
 for s,v in best:
  L,mul,shift,high=v[1];abc=string.ascii_uppercase if L==26 else string.ascii_uppercase.replace('W','');k={n:abc[(mul*n+shift)%L] for n in range(25 if high else L)}
  if high:k.update({n:high[0 if n<40 else (n-30)//10] for n in range(25,80)})
  h=''.join(k.get(n,'?') for n in b)
  top.append({'train':s,'score':v[0],'parameters':v[1],'equivalent_train_keys':v[2],'heldout':h,'heldout_score':score(h) if b else None})
 return {'enumerated':evaluated,'distinct_training_projections':len(groups),'top':top}
res={}
for name,(a,b) in tests.items():res[name]=fit(a,b)
print(json.dumps({'training':{'source':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'unique_texts':len(train),'characters':sum(map(len,train)),'ngram_types':{n:len(c) for n,c in counts.items()}},'model':'affine low block modulo 25/26, plus optional independent vowel-block permutation; score sum log(1+counts) for trigrams and tetragrams. No words supplied from target. This is retrospective for Jane and approximate language ranking; short targets and model restrictions are severe. Unknown code ? penalized implicitly; no splitting or repairs.','results':res},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_constraints.py`

```python
"""Exact dictionary constraints for segmented numeric substitutions.
No per-target cribs. A strict word model is falsifiable but may be too narrow:
printed groups may be incomplete words, initialisms, names, different languages.
"""
from pathlib import Path
import collections,hashlib,json,re,unicodedata
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';p=R/'Audit/donnees/annonces.jsonl'
def words(s):
 return re.findall(r'[A-Z]+',''.join(c for c in unicodedata.normalize('NFKD',s.upper().replace('Œ','OE')) if not unicodedata.combining(c)))
def pattern(a):
 k={};return tuple(k.setdefault(c,len(k)) for c in a)
def gs(s):return [tuple(map(int,re.findall(r'\d+',v))) for v in s.split('/')]
lex=collections.Counter();docs=set()
for row in map(json.loads,p.open()):
 if row.get('texte_clair') and not re.search(r'Jane|Souci|LINETTE|OPQ|P37|18750923-5|JJ',row['image'],re.I):docs.add(' '.join(words(row['texte_clair'])))
for d in sorted(docs):lex.update(d.split())
idx=collections.defaultdict(list)
for w,c in lex.items():idx[pattern(w)].append(w)
for v in idx.values():v.sort(key=lambda w:(-lex[w],w))
# A bounded exhaustive search with forward constraints, no language-score repairs.
def fit(a,b,limit=250000):
 # repeated identical groups need only one constraint; counts retained elsewhere
 groups=list(dict.fromkeys(a)); candidates={g:idx.get(pattern(g),[]) for g in groups}; out=[];nodes=0;truncated=False;dead=0
 def compatible(g,w,k,rev):return all((n not in k or k[n]==c) and (c not in rev or rev[c]==n) for n,c in zip(g,w))
 def walk(todo,k,rev):
  nonlocal nodes,truncated,dead
  if nodes>=limit or len(out)>=1000:truncated=True;return
  nodes+=1
  if not todo:
   out.append({'mapping':dict(k),'train':[''.join(k[n] for n in g) for g in a],'heldout':[''.join(k.get(n,'?') for n in g) for g in b]});return
  # MRV: choose next group with fewest compatible candidates.
  pools=[(g,[w for w in candidates[g] if compatible(g,w,k,rev)]) for g in todo];g,ws=min(pools,key=lambda x:(len(x[1]),-len(x[0]),x[0]))
  if not ws:dead+=1;return
  for w in ws:
   ext=dict(zip(g,w));walk([x for x in todo if x!=g],k|ext,rev|{c:n for n,c in ext.items()})
   if truncated:return
 walk(groups,{},{});return {'training_groups':[{'cipher':list(g),'candidate_count':len(candidates[g])} for g in groups],'nodes':nodes,'dead_ends':dead,'solutions':len(out),'truncated':truncated,'first20':out[:20]}
# External JJ positive control (subset of unambiguously separated groups in Clay 1561).
# No candidate plaintext supplied to solver. Holdout is another portion of same ad.
control=gs('15 22 7 / 14 22 / 8 22 13 23 / 24 12 9 9 22 8 11 12 13 23 22 13 24 22 / 4 18 7 19 / 24 12 15 15 22 20 22 / 18 7 / 4 18 15 15 / 22 3 11 15 26 18 13 / 19 12 4 / 7 19 18 13 20 8 / 8 7 26 13 23')
ct=gs('18 / 20 12 / 26 25 9 12 26 23 / 13 22 3 7 / 14 12 13 7 19')
A=gs('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'); B=gs('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1')
# 5 has omitted letters known in the catalogue: a deliberate stress case.
C=gs('1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1');D=gs('24.3.9.1 / 5.3.7 / 11.57.1.5.7.1.0 / 11.4.0 / 6.13.1.0')
res={name:fit(a,b) for name,a,b in [('JJ-control',control,ct),('OPQ-April',A,B),('OPQ-October',B,A),('5-Souci',C,D),('Souci-5',D,C)]}
print(json.dumps({'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'training_documents':len(docs),'lexicon_size':len(lex),'model':'one printed group=one lexicon word, injective letter substitution, no segmentation/edits, MRV propagation; max 250000 nodes or 1000 solutions per experiment. Cross-date outputs are projections only.','results':res},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_constraints_expanded.py`

```python
"""Exact dictionary constraints for segmented numeric substitutions.
No per-target cribs. A strict word model is falsifiable but may be too narrow:
printed groups may be incomplete words, initialisms, names, different languages.
"""
from pathlib import Path
import collections,hashlib,json,re,unicodedata,zipfile,xml.etree.ElementTree as ET
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';p=R/'Audit/donnees/annonces.jsonl'
def words(s):
 return re.findall(r'[A-Z]+',''.join(c for c in unicodedata.normalize('NFKD',s.upper().replace('Œ','OE')) if not unicodedata.combining(c)))
def pattern(a):
 k={};return tuple(k.setdefault(c,len(k)) for c in a)
def gs(s):return [tuple(map(int,re.findall(r'\d+',v))) for v in s.split('/')]
lex=collections.Counter();docs=set()
for row in map(json.loads,p.open()):
 if row.get('texte_clair') and not re.search(r'Jane|Souci|LINETTE|OPQ|P37|18750923-5|JJ',row['image'],re.I):docs.add(' '.join(words(row['texte_clair'])))
for d in sorted(docs):lex.update(d.split())
# Local natural-language corpora, never new keybooks. Separate English positive
# control and French targets; same fixed historical files, exact SHA256.
D=R/'Audit/sources/bibliographie/langue'; eng=collections.Counter(); manifest=[]
for fn in ('Browning-Letters-1845-1846-1-Gutenberg-latin1.txt','Browning-Letters-1845-1846-2-Gutenberg.txt','Englishwomans-love-letters-1900-Gutenberg-latin1.txt'):
 b=(D/fn).read_bytes();t=b.decode('latin1' if 'latin1' in fn else 'utf8','replace');eng.update(words(t));manifest.append({'source':fn,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
with zipfile.ZipFile(D/'ELTeC-fra-v1.0.1.zip') as z:
 for suffix in ('FRA00501_Balzac.xml','FRA01303_Flaubert.xml','FRA03702_Sand.xml'):
  n=next(n for n in z.namelist() if '/level1/' in n and n.endswith(suffix));b=z.read(n);root=ET.fromstring(b);body=root.find('.//{*}body');t=' '.join(body.itertext());lex.update(words(t));manifest.append({'source':n,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
def index(lex):
 idx=collections.defaultdict(list)
 for w,c in lex.items():idx[pattern(w)].append(w)
 for v in idx.values():v.sort(key=lambda w:(-lex[w],w))
 return idx
idx=index(lex);engidx=index(eng)
# A bounded exhaustive search with forward constraints, no language-score repairs.
def fit(a,b,limit=250000,index0=None):
 # repeated identical groups need only one constraint; counts retained elsewhere
 groups=list(dict.fromkeys(a)); bank=index0 if index0 is not None else idx; candidates={g:bank.get(pattern(g),[]) for g in groups}; out=[];nodes=0;truncated=False;dead=0
 def compatible(g,w,k,rev):return all((n not in k or k[n]==c) and (c not in rev or rev[c]==n) for n,c in zip(g,w))
 def walk(todo,k,rev):
  nonlocal nodes,truncated,dead
  if nodes>=limit or len(out)>=1000:truncated=True;return
  nodes+=1
  if not todo:
   out.append({'mapping':dict(k),'train':[''.join(k[n] for n in g) for g in a],'heldout':[''.join(k.get(n,'?') for n in g) for g in b]});return
  # MRV: choose next group with fewest compatible candidates.
  pools=[(g,[w for w in candidates[g] if compatible(g,w,k,rev)]) for g in todo];g,ws=min(pools,key=lambda x:(len(x[1]),-len(x[0]),x[0]))
  if not ws:dead+=1;return
  for w in ws:
   ext=dict(zip(g,w));walk([x for x in todo if x!=g],k|ext,rev|{c:n for n,c in ext.items()})
   if truncated:return
 walk(groups,{},{});return {'training_groups':[{'cipher':list(g),'candidate_count':len(candidates[g])} for g in groups],'nodes':nodes,'dead_ends':dead,'solutions':len(out),'truncated':truncated,'first20':out[:20]}
# External JJ positive control (subset of unambiguously separated groups in Clay 1561).
# No candidate plaintext supplied to solver. Holdout is another portion of same ad.
control=gs('15 22 7 / 14 22 / 8 22 13 23 / 24 12 9 9 22 8 11 12 13 23 22 13 24 22 / 4 18 7 19 / 24 12 15 15 22 20 22 / 18 7 / 4 18 15 15 / 22 3 11 15 26 18 13 / 19 12 4 / 7 19 18 13 20 8 / 8 7 26 13 23')
ct=gs('18 / 20 12 / 26 25 9 12 26 23 / 13 22 3 7 / 14 12 13 7 19')
A=gs('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'); B=gs('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1')
# 5 has omitted letters known in the catalogue: a deliberate stress case.
C=gs('1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1');D=gs('24.3.9.1 / 5.3.7 / 11.57.1.5.7.1.0 / 11.4.0 / 6.13.1.0')
res={name:fit(a,b,index0=engidx if name=='JJ-control' else idx) for name,a,b in [('JJ-control',control,ct),('OPQ-April',A,B),('OPQ-October',B,A),('5-Souci',C,D),('Souci-5',D,C)]}
print(json.dumps({'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'training_documents':len(docs),'lexicon_size':len(lex),'english_lexicon_size':len(eng),'language_manifest':manifest,'model':'one printed group=one lexicon word, injective letter substitution, no segmentation/edits, MRV propagation; max 250000 nodes or 1000 solutions per experiment. Cross-date outputs are projections only.','results':res},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_recuit.py`

```python
"""Bounded unrestricted monoalphabetic search using existing C++ annealer.
No arbitrary homophonic search here. No new corpus/source acquisition.
"""
from pathlib import Path
import collections,hashlib,json,re,unicodedata,array,math,subprocess,string,tempfile
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; p=R/'Audit/donnees/annonces.jsonl'; solver=R/'07_Decouvertes/substitution.cpp'
def norm(s):return ' '.join(re.findall('[a-z]+',''.join(c for c in unicodedata.normalize('NFKD',s.lower().replace('œ','oe')) if not unicodedata.combining(c))))
texts=sorted(set(norm(x['texte_clair']) for x in map(json.loads,p.open()) if x.get('texte_clair') and not re.search(r'Jane|Souci|LINETTE|OPQ|P37|18750923-5|JJ',x['image'],re.I)))
def idx(s):
 i=0
 for c in s:i=i*27+(ord(c)-97 if c!=' ' else 26)
 return i
q=collections.Counter()
for t in texts:
 for s in (t,t.replace(' ','')):
  q.update(idx(s[i:i+4]) for i in range(len(s)-3))
model=array.array('f',[0.0])*(27**4)
for i,c in q.items():model[i]=math.log1p(c)
def groups(s):return [list(map(int,re.findall(r'\d+',v))) for v in s.split('/')]
A=groups('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'); B=groups('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1');L=groups('19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16')
J=json.loads((E/'chatgpt_mix21_times.json').read_text())['clay_1561']['cipher_without_initial_marker']; J=groups(J.replace(',','/'))
# Full known independent positive example JJ, no target plaintext passed in.
experiments={'JJ-control':(J,[],True),'OPQ-April':(A,B,True),'OPQ-April-unsegmented':(A,B,False),'LINETTE':(L,[],False)}
res={}
with tempfile.TemporaryDirectory(prefix='figaro-mix21-') as tmp:
 d=Path(tmp); binary=d/'solver';m=d/'model.bin';m.write_bytes(model.tobytes());subprocess.run(['c++','-O3','-std=c++17',str(solver),'-o',str(binary)],check=True)
 for name,(g,h,spaces) in experiments.items():
  symbols=sorted({n for v in g for n in v});enc=dict(zip(symbols,string.ascii_lowercase));dec={v:k for k,v in enc.items()}; raw=(' ' if spaces else '').join(''.join(enc[n] for n in v) for v in g)
  r=subprocess.run([str(binary),str(m),'20','12000'],input=raw,text=True,capture_output=True,check=True); lines=r.stdout.splitlines();fields=lines[-1].split(' ',4);k={dec[a]:b.upper() for a,b in zip(fields[2],fields[3])}; res[name]={'train_cipher':g,'holdout_cipher':h,'spaces':spaces,'record_count':len(lines),'last_record':lines[-1],'key':k,'heldout':[''.join(k.get(n,'?') for n in v) for v in h],'restarts':20,'steps':12000}
print(json.dumps({'training_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'solver_sha256':hashlib.sha256(solver.read_bytes()).hexdigest(),'training_texts':len(texts),'quadgram_types':len(q),'model_sha256':hashlib.sha256(model.tobytes()).hexdigest(),'results':res,'limit':'Existing annealer uses fixed seed; heuristic not exhaustive. Very short targets underdetermined; false positives possible. Model trained on published mixed-language texts, not exclusively French. Holdout not used in fitting.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix21_bruteforce.json`

```json
{
  "model": "affine low block modulo 25/26, plus optional independent vowel-block permutation; score sum log(1+counts) for trigrams and tetragrams. No words supplied from target. This is retrospective for Jane and approximate language ranking; short targets and model restrictions are severe. Unknown code ? penalized implicitly; no splitting or repairs.",
  "results": {
    "5-Souci": {
      "distinct_training_projections": 17010,
      "enumerated": 98252,
      "top": [
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIINVANLITLYMNL",
          "heldout_score": 2.058352677596036,
          "parameters": [
            25,
            2,
            11,
            "EAIOU"
          ],
          "score": 2.0084416245992736,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENINECTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIANVANLITLYMNL",
          "heldout_score": 2.161966624814792,
          "parameters": [
            25,
            2,
            11,
            "EIAOU"
          ],
          "score": 1.998543626668102,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENANECTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIONVANLITLYMNL",
          "heldout_score": 2.0827516202890606,
          "parameters": [
            25,
            2,
            11,
            "EAOIU"
          ],
          "score": 1.9937307597980847,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENONECTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIENVANLITLYMNL",
          "heldout_score": 2.4236355743806723,
          "parameters": [
            25,
            2,
            11,
            "OAEIU"
          ],
          "score": 1.9546629031655267,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENENOCTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIENVANLITLYMNL",
          "heldout_score": 2.4236355743806723,
          "parameters": [
            25,
            2,
            11,
            "AIEOU"
          ],
          "score": 1.9480034968883522,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENENACTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIENVANLITLYMNL",
          "heldout_score": 2.4236355743806723,
          "parameters": [
            25,
            2,
            11,
            "IAEOU"
          ],
          "score": 1.9394478317336032,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENENICTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIUNVANLITLYMNL",
          "heldout_score": 1.9509171390931062,
          "parameters": [
            25,
            2,
            11,
            "EAUIO"
          ],
          "score": 1.93527444314531,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENUNECTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIONVANLITLYMNL",
          "heldout_score": 2.0827516202890606,
          "parameters": [
            25,
            2,
            11,
            "AEOIU"
          ],
          "score": 1.9351998585594579,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENONACTAPN"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "POSEYOICEEYIEZCTZDMEZ",
          "heldout_score": 1.3392865444873048,
          "parameters": [
            26,
            5,
            25,
            "AIEOU"
          ],
          "score": 1.918735340239368,
          "train": "EZTICTZIMESPZEPIEVZIYOIISGOIENPOSEEEANTIJE"
        },
        {
          "equivalent_train_keys": 6,
          "heldout": "JRENVRAIANVANLITLYMNL",
          "heldout_score": 2.161966624814792,
          "parameters": [
            25,
            2,
            11,
            "OEAIU"
          ],
          "score": 1.9034458627580917,
          "train": "NLTAITLAMNEJLNJANBLAVRAAEURANCJRENANOCTAPN"
        }
      ]
    },
    "Jane": {
      "distinct_training_projections": 97052,
      "enumerated": 98252,
      "top": [
        {
          "equivalent_train_keys": 2,
          "heldout": "JETAIMEETVISDANSTAPENSEMONCOEURSAIGNEETSOUFREDENOTRESEPARATIONAPERPETUITEGUERISTOISERACONSOLATINA?",
          "heldout_score": 4.336191769290271,
          "parameters": [
            26,
            1,
            0,
            "AEIOU"
          ],
          "score": 4.126494000337295,
          "train": "LEFORMATDECEJOURNALNEPEUTSUFIREAENVELOPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMOURQUEJENVOIEHOTELDEGENEVEAMA"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETAUMEETVUSDANSTAPENSEMONCOEIRSAIGNEETSOIFREDENOTRESEPARATIONAPERPETIUTEGIERISTOUSERACONSOLATUNA?",
          "heldout_score": 3.8541641164576115,
          "parameters": [
            26,
            1,
            0,
            "AEUOI"
          ],
          "score": 3.8864677690677776,
          "train": "LEFORMATDECEJOIRNALNEPEITSIFIREAENVELOPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMOIRQIEJENVOIEHOTELDEGENEVEAMA"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETAOMEETVOSDANSTAPENSEMINCOEURSAIGNEETSIUFREDENOTRESEPARATIONAPERPETUOTEGUERISTIOSERACINSOLATONA?",
          "heldout_score": 3.6852401927536205,
          "parameters": [
            26,
            1,
            0,
            "AEOIU"
          ],
          "score": 3.8786128325459734,
          "train": "LEFIRMATDECEJOURNALNEPEUTSUFIREAENVELIPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMIURQUEJENVIIEHOTELDEGENEVEAMA"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETIAMEETVASDINSTIPENSEMONCOEURSIIGNEETSOUFREDENOTRESEPIRITIONIPERPETUATEGUERISTOASERICONSOLITANI?",
          "heldout_score": 3.532688937429531,
          "parameters": [
            26,
            1,
            0,
            "IEAOU"
          ],
          "score": 3.782808405320495,
          "train": "LEFORMITDECEJOURNILNEPEUTSUFIREIENVELOPERLESEPINSDEMONCOEURLESBIISERSLESCIRESESTOUSLESSENTIMENTSDEMONIMOURQUEJENVOIEHOTELDEGENEVEIMI"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETOIMEETVISDONSTOPENSEMANCOEURSOIGNEETSAUFREDENOTRESEPOROTIONOPERPETUITEGUERISTAISEROCANSOLOTINO?",
          "heldout_score": 3.7004428069698148,
          "parameters": [
            26,
            1,
            0,
            "OEIAU"
          ],
          "score": 3.7680004285984694,
          "train": "LEFARMOTDECEJOURNOLNEPEUTSUFIREOENVELAPERLESEPONSDEMONCOEURLESBOISERSLESCORESESTOUSLESSENTIMENTSDEMONOMAURQUEJENVAIEHOTELDEGENEVEOMO"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETIOMEETVOSDINSTIPENSEMANCOEURSIIGNEETSAUFREDENOTRESEPIRITIONIPERPETUOTEGUERISTAOSERICANSOLITONI?",
          "heldout_score": 3.3017709884349453,
          "parameters": [
            26,
            1,
            0,
            "IEOAU"
          ],
          "score": 3.6798524034117577,
          "train": "LEFARMITDECEJOURNILNEPEUTSUFIREIENVELAPERLESEPINSDEMONCOEURLESBIISERSLESCIRESESTOUSLESSENTIMENTSDEMONIMAURQUEJENVAIEHOTELDEGENEVEIMI"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETOAMEETVASDONSTOPENSEMINCOEURSOIGNEETSIUFREDENOTRESEPOROTIONOPERPETUATEGUERISTIASEROCINSOLOTANO?",
          "heldout_score": 3.3130643730547438,
          "parameters": [
            26,
            1,
            0,
            "OEAIU"
          ],
          "score": 3.648499977839253,
          "train": "LEFIRMOTDECEJOURNOLNEPEUTSUFIREOENVELIPERLESEPONSDEMONCOEURLESBOISERSLESCORESESTOUSLESSENTIMENTSDEMONOMIURQUEJENVIIEHOTELDEGENEVEOMO"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETAOMEETVOSDANSTAPENSEMUNCOEIRSAIGNEETSUIFREDENOTRESEPARATIONAPERPETIOTEGIERISTUOSERACUNSOLATONA?",
          "heldout_score": 3.5133305347267028,
          "parameters": [
            26,
            1,
            0,
            "AEOUI"
          ],
          "score": 3.6258630622272934,
          "train": "LEFURMATDECEJOIRNALNEPEITSIFIREAENVELUPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMUIRQIEJENVUIEHOTELDEGENEVEAMA"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JATEIMAETVISDENSTEPENSAMONCOEURSEIGNAATSOUFREDANOTRASEPERETIONEPARPATUITEGUARISTOISERECONSOLETINE?",
          "heldout_score": 3.8143926971576563,
          "parameters": [
            26,
            1,
            0,
            "EAIOU"
          ],
          "score": 3.617396566569305,
          "train": "LAFORMETDACAJOURNELNAPAUTSUFIREEENVALOPARLASEPENSDAMONCOEURLESBEISERSLESCERASASTOUSLASSENTIMENTSDAMONEMOURQUEJANVOIEHOTELDAGENEVEEME"
        },
        {
          "equivalent_train_keys": 2,
          "heldout": "JETOUMEETVUSDONSTOPENSEMANCOEIRSOIGNEETSAIFREDENOTRESEPOROTIONOPERPETIUTEGIERISTAUSEROCANSOLOTUNO?",
          "heldout_score": 3.303645877172428,
          "parameters": [
            26,
            1,
            0,
            "OEUAI"
          ],
          "score": 3.5844407652690107,
          "train": "LEFARMOTDECEJOIRNOLNEPEITSIFIREOENVELAPERLESEPONSDEMONCOEURLESBOISERSLESCORESESTOUSLESSENTIMENTSDEMONOMAIRQIEJENVAIEHOTELDEGENEVEOMO"
        }
      ]
    },
    "LINETTE": {
      "distinct_training_projections": 806,
      "enumerated": 98252,
      "top": [
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            26,
            9,
            16,
            null
          ],
          "score": 1.8815540189549087,
          "train": "FRIESIPARMINIJFWSIBTZCFRE"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            26,
            15,
            15,
            null
          ],
          "score": 1.5133896219920848,
          "train": "OITVBTWXIRTKTMOZBTQUEJOIV"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            16,
            22,
            null
          ],
          "score": 1.4829235178306472,
          "train": "BUEDSEPLUVETECBKSEJQNHBUD"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            11,
            3,
            null
          ],
          "score": 1.4603892890670367,
          "train": "MLAETAGXLHAPAIMBTAFCONMLE"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            7,
            19,
            null
          ],
          "score": 1.4586482779684526,
          "train": "CPIGLIFXPRINIECULISHBOCPG"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            26,
            5,
            10,
            null
          ],
          "score": 1.4582189977405882,
          "train": "BZUMOUVEZCURUJBWOUTDPIBZM"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            17,
            16,
            null
          ],
          "score": 1.4564338518025512,
          "train": "ORANSAHJREAFABOXSAKTILORN"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            7,
            15,
            null
          ],
          "score": 1.4263649946064814,
          "train": "YLECHEBSLNEJEAYQHEODXKYLC"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            17,
            20,
            null
          ],
          "score": 1.4184252735690217,
          "train": "SVERXELNVIEJEFSBXEOYMPSVR"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "",
          "heldout_score": null,
          "parameters": [
            25,
            13,
            3,
            null
          ],
          "score": 1.4049325906906371,
          "train": "ARELGECFRKEZESAMGETUQIARL"
        }
      ]
    },
    "OPQ": {
      "distinct_training_projections": 808,
      "enumerated": 98252,
      "top": [
        {
          "equivalent_train_keys": 121,
          "heldout": "FUEKOECFICOGREMGQ",
          "heldout_score": 0.8806819860715257,
          "parameters": [
            25,
            23,
            18,
            null
          ],
          "score": 1.7421166711884106,
          "train": "DEMIOQNOPDOMOCGMEQOUDEPTEPCEADEMO"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "PFEUOEHPYHOBXERBL",
          "heldout_score": 0.3518480049995333,
          "parameters": [
            25,
            3,
            8,
            null
          ],
          "score": 1.5946195446512146,
          "train": "SERYOLDOASOROHBRELOFSEATEAHEKSERO"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "PMRYURGPNGUCDRJCF",
          "heldout_score": 0.35212276947019455,
          "parameters": [
            26,
            15,
            16,
            null
          ],
          "score": 1.5779495851981689,
          "train": "ERJNUFHUSEUJUGCJRFUMERSORSGRVERJU"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "KTEJVELKQLVXUECXO",
          "heldout_score": 0.49194641517645504,
          "parameters": [
            26,
            7,
            7,
            null
          ],
          "score": 1.5071905897702012,
          "train": "RECQVOIVBRVCVLXCEOVTREBNEBLESRECV"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "KAEPOERKDROQHECQB",
          "heldout_score": 0.7585310020865547,
          "parameters": [
            25,
            13,
            13,
            null
          ],
          "score": 1.4847358157108814,
          "train": "YECDOBIOUYOCORQCEBOAYEUTEUREFYECO"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "LCRMARKLFKAYBRTYH",
          "heldout_score": 0.6483326972572458,
          "parameters": [
            26,
            19,
            14,
            null
          ],
          "score": 1.484733561656842,
          "train": "ERTFAHNAUEATAKYTRHACERUIRUKRDERTA"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "PFTUETCPDCELRTMLV",
          "heldout_score": 0.9742371305224841,
          "parameters": [
            25,
            8,
            13,
            null
          ],
          "score": 1.4769742259238983,
          "train": "YTMDEVIEAYEMECLMTVEFYTAJTACTKYTME"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "FGNCMNIFXIMSJNHSR",
          "heldout_score": 0.20296910453276396,
          "parameters": [
            26,
            21,
            22,
            null
          ],
          "score": 1.4540002773569283,
          "train": "ANHXMRZMEAMHMISHNRMGANEONEINDANHM"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "BVNQSNMBPMSOHNROT",
          "heldout_score": 0.3969422132276984,
          "parameters": [
            25,
            24,
            20,
            null
          ],
          "score": 1.4121102136615729,
          "train": "ANRPSTFSGASRSMORNTSVANGINGMNLANRS"
        },
        {
          "equivalent_train_keys": 121,
          "heldout": "DYUSAUEDCEALZUJLQ",
          "heldout_score": 1.0896921077802781,
          "parameters": [
            25,
            9,
            7,
            null
          ],
          "score": 1.3836633192149437,
          "train": "MUJCAQRAIMAJAELJUQAYMUIPUIEUNMUJA"
        }
      ]
    }
  },
  "training": {
    "characters": 246182,
    "ngram_types": {
      "3": 5478,
      "4": 22763
    },
    "sha256": "a8cbafcf2f8eae2cc6550e1b0116c88951ddf98900bb7cce96389a6055742bdc",
    "source": "Audit/donnees/annonces.jsonl",
    "unique_texts": 2819
  }
}
```

### `experiments/mix21_sources/times_manifest.json`

```json
[
  {
    "expected_size": 13808,
    "file": "0FFO-1866-SEP04-001.txt",
    "git_blob": "e5ff70baa2d7d01402098896d1ebabe7c243b72c",
    "sha256": "97f572590322ece017cfb56f491f781f43dbe018605fc7a7ffad372ffef194b3",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP04-001.txt"
  },
  {
    "expected_size": 14234,
    "file": "0FFO-1866-SEP05-001.txt",
    "git_blob": "37dccebfcbb778246fa237f4e015fda6e62e996e",
    "sha256": "785b704c8f79d937c5b0274d888ebd6fc891e6c550b6831ca7f7fc19fec6623b",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP05-001.txt"
  },
  {
    "expected_size": 15818,
    "file": "0FFO-1866-SEP06-001.txt",
    "git_blob": "03619e53bae4933b833de348c623854258ab0e43",
    "sha256": "900fb3a6cb84fbf89919da3b554da3a6375c14e8d23e6e0e11f89b12251b4c65",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP06-001.txt"
  },
  {
    "expected_size": 14618,
    "file": "0FFO-1866-SEP07-001.txt",
    "git_blob": "098d19c2c79bc5e32751302fa2a4a70a047e534a",
    "sha256": "2a8bd441c2761e8237a5af9857c317ac227c36d289d7cb21d89e1dc2c2404872",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP07-001.txt"
  },
  {
    "expected_size": 14534,
    "file": "0FFO-1866-SEP08-001.txt",
    "git_blob": "42cd3c940f625b311749d972d184012a50c60f07",
    "sha256": "075a1fb23dee669803cca290789d7a3719a596fcf335665413d1a0c7ccb8f373",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP08-001.txt"
  },
  {
    "expected_size": 15156,
    "file": "0FFO-1866-SEP10-001.txt",
    "git_blob": "a5d3f606a9ffb81ed83b495203f436b4af476355",
    "sha256": "b304895aa3366212b6519522ff6048cdf08c0aee3a59f2bf4ea8df543697fceb",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP10-001.txt"
  },
  {
    "expected_size": 14280,
    "file": "0FFO-1866-SEP11-001.txt",
    "git_blob": "39c9d7edbb6447993ae9c4b2996597d78ac5dd87",
    "sha256": "c35c63d305fd344680a1705fec479d1d7ec798d7d96314635edae72530074fb9",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP11-001.txt"
  },
  {
    "expected_size": 14411,
    "file": "0FFO-1866-SEP12-001.txt",
    "git_blob": "23d491189dda49103862d93ef90f9735d1138274",
    "sha256": "31305f57911defe3bb79bad1f868e4d8b96267abb500cfb2f13f824b7bd45a75",
    "status": "ok",
    "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-SEP12-001.txt"
  }
]
```

### `experiments/mix21_sources/times_nov19.json`

```json
{
  "file": "0FFO-1866-NOV19-001.txt",
  "url": "https://raw.githubusercontent.com/libraryponders/ciphersofthetimes/HEAD/corpora/Newspapers/0FFO-1866-NOV19-001.txt",
  "git_blob": "788ed3959f1d2b4c9594b0459c0f88f78e960d1c",
  "sha256": "1ef1d3267604356617fe49e24a788f8c69b51acbb0d6d6c342636d4caa9010da",
  "bytes": 15181
}
```

### `experiments/mix21_sources/access.json`

```json
[
  {
    "name": "issues1886",
    "url": "https://gallica.bnf.fr/services/Issues?ark=cb34355551z/date&date=1886",
    "error": "HTTP Error 403: Forbidden"
  },
  {
    "name": "sru1886",
    "url": "https://gallica.bnf.fr/SRU?version=1.2&operation=searchRetrieve&query=dc.relation%20all%20%22cb34355551z%22%20and%20dc.date%20all%20%221886-09-06%22&maximumRecords=5",
    "error": "HTTP Error 403: Forbidden"
  }
]
```
