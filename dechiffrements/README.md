# Déchiffrements des annonces du Figaro, 1875–1900

La campagne documente **457 annonces** que Müller classe comme non décryptées. Huit avaient déjà un clair partiel dans son recensement. Le catalogue donne **268 lectures confirmées**, **153 lectures partielles** et **36 hypothèses**. Dans les lectures confirmées, la clé explique le corps du message, y compris lorsque le texte imprimé est abrégé. Dans les lectures partielles, des groupes, des lettres ou une segmentation restent à déterminer. Les trente-six hypothèses ont des indices insuffisants pour être comptées comme des déchiffrements. La disponibilité du clair est vérifiable dans chaque fiche grâce au classement Müller conservé. L’antériorité en dehors des sources examinées reste ouverte. [Recensement Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Tables publiées](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Dunin, Müller et Schmeh, HistoCrypt 2024](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac)

| Fichier | Contenu |
|---|---|
| [CATALOGUE.md](CATALOGUE.md) | Lectures par date et par niveau, clé, notes, encart et fascicule de la BnF. |
| [transcriptions.tsv](transcriptions.tsv) | Corps chiffrés relevés sur les fac-similés. Les segments entre ⟦ et ⟧ sont déjà en clair. |
| [validation.tsv](validation.tsv) | Niveau de chaque résultat et, lorsqu’elle est renseignée, lecture éditée. Les crochets marquent des restitutions. |
| [lectures.jsonl](preuves/lectures.jsonl) | Sortie reproductible, texte littéral, empreinte SHA-256 de l’encart, provenance et réserves. Les chevrons entourent les symboles sans équivalent. |

## Reconstitution des clés

### R. en 1879

Dix-huit encarts sont rattachés à cette famille numérique. Les zéros en tête s’attachent au chiffre non nul qui suit. Les signes 3, 03 et 003 donnent respectivement A, L et V. Dans 0430827, la division 04 3 08 2 7 donne **MARDI**. Dans 3050190809, la division 3 05 01 9 08 09 donne **ANGERS**. Le recuit sur un ensemble de transcriptions a reconstruit la table, ensuite contrôlée sur les encarts individuels. L’annonce du 27 février a été repérée en appliquant cette table à un autre encart. Elle contient le groupe 8701 30 86, qu’il faut lire sans les espaces internes pour obtenir **FIGARO**. La série mentionne aussi des gares, des postes restantes et des rendez-vous. [4 mars](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790304.jpg) · [27 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790227-9.jpg) · [13 mars](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790313.jpg)

| Signe | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 001 | 002 | 003 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lettre | C | D | A | H | B | O | I | F | E | G | J | L | M | N | P | Q | R | S | T | U | V |

Le H de « Marthe » et « heures » et le X de « six » apparaissent aussi en clair. L’annonce du 13 février contient d’autres chiffres que cette table ne permet pas d’interpréter complètement. [27 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790727.jpg) · [5 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791005-SigneR.jpg) · [13 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790213.jpg)

### Correspondance B.

Onze annonces de 1882 à 1886 donnent dix lectures confirmées et une partielle. Les chiffres 0123456789 représentent ULMNRSAEIO. Dans les encarts examinés, les autres signes de la table se lisent tels quels. Les mots 275 278117045 du 1er janvier 1884 donnent **MES MEILLEURS**. Le test sur des dates distinctes révèle les mêmes formules d’affection et des indications de voyage. La recherche dans l’OCR avec cette clé a retrouvé l’encart du 20 mai 1882, qui commence par « B. » et se termine par « T’envoie pensées, caresses, baisers ». Les graphies cino et carresses apparaissent dans le clair littéral. [Vœux de 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840101-B.jpg) · [8 septembre 1882, Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k278318k) · [20 mai 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820520.jpg)

### 25, L. C. 15 et annonces numérotées de 1887

- **25.** Les cinq annonces de septembre et octobre 1894 donnent trois lectures confirmées et deux partielles avec deux décalages alternés, −2 et −3, sur l’alphabet abcdefghijklmnopqrstuvxyz. On saute les espaces et la ponctuation. Quatre annonces commencent par −2 et celle du 9 septembre par −3. Le groupe flpht dyhe xql donne « dîner avec toi ». Les anomalies restantes sont conservées. [20 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940920-25.jpg) · [16 septembre, Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k283031j)
- **L. C. 15.** La recherche d’une substitution sur les chaînes sans espaces fait apparaître des formulations récurrentes. Le groupe 2d2m996m donne « lu lettre ». Le 3 octobre 1880, la table produit mercletamiadorrentrlundparmbmb. Plusieurs signes partagent une même lecture et la table conserve des affectations provisoires. La lecture suivie des encarts tardifs de 1881 et 1882 reste ouverte. [17 septembre 1879, Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k2772209) · [3 octobre 1880, Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k277607h)
- **Numéros de 1887.** Une substitution apprise sur un groupe d’encarts donne des phrases tantôt françaises, tantôt anglaises. Le 14 mars donne « tenv bon bais ma fem cher tadore t mon coeur ». Le 24 juin donne « i leav with heart all yours my love my wife ». [14 mars](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870314-1.jpg) · [24 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870624-1.jpg)

### Correspondance 7 en 1880

Les valeurs publiées se répartissent sur deux suites. De A à M, les nombres pairs vont de 8 à 32. De N à Z, les impairs vont de 31 à 7. Cette règle reproduit les vingt valeurs renseignées dans la table de Müller. Elle ajoute notamment 15 → V et donne la finale « V. R. » le 7 août. Le sens de ces deux lettres reste ouvert. La règle reproduit le corps chiffré de la lecture déjà publiée le 30 septembre, dont le groupe 19.23.24.21.19 donne TRIST. [7 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800807-7.jpg) · [30 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800930-7.jpg) · [Table publiée](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

### Réemploi des tables publiées

La principale série retrouvée utilise la table « 42b » de Didier Müller et une extension qui lit notamment A comme G et la lettre O comme L. Huit en-têtes de cette série, du 29 mai au 13 juin 1886, donnent **P E T I T M O T** dans l’ordre des dates. Le regroupement est corroboré par la table commune et le passage entre français et anglais. Le nom 42bis dans les fichiers désigne cette extension de travail. [Table publiée](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [29 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860529-P.jpg) · [13 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860613-T.jpg)

Les encarts « K. P. » du 6 novembre 1896 et « 78 » du 13 novembre 1884 se lisent avec les tables KP et GEO du catalogue. Le premier contient encore des finales manquantes et une graphie opaque. Le second donne exactement « Je t’adore. Te voir est mon seul bonheur. » [K. P.](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961106-KP.jpg) · [78](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18841113-78.jpg)

## Relectures des séries R. et L. C. 15

Le 6 avril 1879, la relecture de 003790509 donne « viens ». La formule suivante indique un rendez-vous à la Poterne à six heures. Le nom du lieu reste sous la forme « Poterne », comme dans l’annonce. Le 20 mars, le groupe des « baisers » est identique à celui du 27 juillet. [6 avril 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790406.jpg) · [20 mars 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790320.jpg) · [27 juillet 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790727.jpg)

Dans la table L. C. 15, attribuer S au signe transcrit o fait apparaître « très bien », « consolent » et « lettres exquises » sur trois annonces distinctes. En septembre 1880, 83o se lit « pas » dans « craign[s] pas » et 5sys donne MBMB. La première valeur est corroborée en reprenant les mêmes signes sur les fac-similés de 1879 et de 1880. [17 septembre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790917-LC15.jpg) · [24 septembre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790924-LC15.jpg) · [7 octobre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791007-LC15.jpg) · [19 septembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800919-LC15.jpg)

Le 3 décembre 1880, les lettres E. F. G. H. forment l’en-tête. La relecture sur l’image donne xkuehf, dont la table Y7 produit « coeurt ». Les lettres chiffrées se lisent « Cœur t[out] à toi, jamais rien autre. Pen[sée] t[oute] à toi. » Les développements des deux t reposent sur le contexte. [3 décembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801203-EFGH.jpg)

## Reproduction

Depuis la racine du corpus, le vérificateur lit les tables publiées et les transcriptions, contrôle l’unicité des entrées, recalcule les empreintes des JPEG et rejoue le déchiffrement. Le fichier produit doit être identique à la preuve enregistrée. Dans la copie Android, remplacer le dossier dechiffrements par 07_Decouvertes pour le vérificateur et le catalogue.

```sh
python dechiffrements/verifier.py > "$TMPDIR/lectures-figaro.jsonl"
cmp "$TMPDIR/lectures-figaro.jsonl" dechiffrements/preuves/lectures.jsonl
python dechiffrements/catalogue.py > "$TMPDIR/catalogue-figaro.md"
```

Le criblage initial a utilisé l’OCR Tesseract sur les **1 253** annonces non résolues du catalogue et un classement par trigrammes. Les notes du catalogue reposent sur les relectures des encarts retenus. Le recuit utilise des quadrigrammes calculés à partir d’ELTeC et des textes déjà publiés, avec une graine fixe. Les tables du vérificateur ont été ajustées après contrôle sur les fac-similés. Les transcriptions d’amorçage et les sorties du recuit figurent dans [preuves](preuves/). [Corpus ELTeC-fra](https://github.com/COST-ELTeC/ELTeC-fra)

```sh
python dechiffrements/modele.py "$TMPDIR/figaro-quad.bin"
c++ -O3 -std=c++17 dechiffrements/substitution.cpp -o "$TMPDIR/figaro-substitution"
tr -d ' \n' < dechiffrements/preuves/entree-LC15.txt |
  "$TMPDIR/figaro-substitution" "$TMPDIR/figaro-quad.bin" 80 7500
python dechiffrements/preparer_r.py |
  "$TMPDIR/figaro-substitution" "$TMPDIR/figaro-quad.bin" 70 9000
```

Sur les 1 253 annonces non décryptées du recensement Müller, **985** restent sans lecture intégrale confirmée dans ce dossier, y compris celles dont le recensement donnait déjà une lecture partielle. Les 796 annonces sans fiche de lecture figurent chacune dans le relevé OCR. Parmi elles, 143 de la correspondance MIG/BMA, 49 de la série nº 1 de 1892–1893 et 13 encarts numériques de 1887–1888 disposent aussi d’un relevé chiffré établi sur les images. La présence d’un relevé indique un niveau d’examen, indépendamment de la difficulté du chiffre.

## Correspondance V. T. A. de 1877

Les portions chiffrées des 18 annonces V. T. A. donnent douze lectures intégrales et six partielles après relecture des images. Le signe 7 donne E dans « petite », « ever » et « seeing ». Le signe c donne R à deux endroits le 18 septembre. Les deux groupes se lisent alors « brothersm arriage », soit « brother’s marriage », dans une phrase imprimée en clair. Le 6 novembre, le signe u donne K dans « Iacks » et « like ». Dans deux autres encarts, ce signe donne I dans « visit » et « impatience ». Le catalogue conserve les graphies littérales et marque les restitutions. [18 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770918-VTA.jpg) · [27 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770927-VTA.jpg) · [6 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771106-VTA.jpg) · [22 décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771222-VTA.jpg)

Le 1er septembre, le passage « Mont Sainte » et la forme GENEVIFWE pointent vers Mont-Sainte-Geneviève, dans le Hainaut. COLMANT se lit directement. Le prénom qui le précède reste indéterminé. Le 20 octobre, la relecture donne MOTHERS et LETTER, puis IEUMONT. Jeumont est la graphie éditée. [1er septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770901-VTA.jpg) · [20 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771020-VTA.jpg) · [Commune de Lobbes](https://www.lobbes.be/vie-communale/vie-politique/college-communal/publications/pst/plan-strategique-transversal-2024-2030/pst_complet_lobbes_2024_2030-finalise-v4aprescc.pdf/%40%40download/file/PST_COMPLET_LOBBES_2024_2030-FINALISE-V4apresCC.pdf)

Dunin, Müller et Schmeh proposent A=1 au § 4.5 de leur article de 2024. L’annonce du 30 juillet 1886 fournit un témoin en initiales et le registre teste l’expansion des lettres sur les autres encarts. Le groupe 13 3 5 20 A 20 donne M C E T A T, compatible avec « Mon cœur est tout à toi ». Des expansions concurrentes restent possibles. [30 juillet 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860730-AVRIL.jpg) · [1er janvier 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930101-AVRIL.jpg) · [Dunin, Müller et Schmeh, § 4.5](https://doi.org/10.58009/aere-perennius0092)

L’encart signé « Prof. Valentin » le 26 décembre 1878 réutilise la table V. T. A. Le groupe v8217l donne exactement LETTER, comme le 20 octobre 1877. Le signe u donne aussi K dans 2sm5u4, soit THANKS, et confirme la variante établie le 6 novembre 1877. Le texte se lit « Deep in snow. Thanks for letter. Will write … ». Le dernier groupe et le signe + donnent littéralement « toi m ». Le 3 octobre 1877, la chaîne 2x st+ se lit TO HIM. Ce témoin appuie la restitution du H, omis dans l’encart de 1878. [3 octobre 1877](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771003-VTA.jpg) [26 décembre 1878](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781226-Valentin.jpg) · [20 octobre 1877](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771020-VTA.jpg) · [6 novembre 1877](https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18771106-VTA.jpg)

Le 7 janvier 1887, la table 47 rend POST RES, puis MAD LAIN et INITI. La valeur K du signe j donne les initiales F. K. S., comme dans la table retrouvée pour JACK et KISSES en 1879. Le Bulletin mensuel des postes de 1881 recense le bureau de la place de la Madeleine, ce qui étaye la lecture « bureau Mad[e]lain[e] ». [7 janvier 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870107-F.jpg) · [10 août 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790810.jpg) · [Bulletin des postes, p. 614](https://www.membres.ffap.net/Ressources/Postes/BPT_1881_6.pdf)

## Correspondance F. L., 1895–1900

Les 28 annonces signées C. C. emploient une même table. Les 28 parties chiffrées se lisent entièrement. Les lettres employées comme initiales sont conservées. L’encart du 25 août 1895 imprime « épidémie » en clair. Celui du 29 le remplace par 5.6.9.19.5.15.9.5. Les mots « Paris », « Mimi » et « Charles » permettent de compléter la table. Les annonces suivantes concatènent souvent les signes. Le tableau de preuve indique le découpage retenu et le vérificateur reconstitue le groupe imprimé. Les chiffres de dates, d’adresse ou d’heure laissés en clair dans la phrase sont consultables dans les fac-similés. [25 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950825-FL.jpg) · [29 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950829-FL.jpg) · [2 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950902-FL.jpg) · [Découpages](preuves/fl-segmentation.tsv)

| Signe | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 10 | 11 | 13 | 15 | 16 | 18 | 19 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lettre | N | O | T | R | E | P | U | I | S | A | C | M | F | L | D | H | B |

Le 5 septembre 1900, 611410 15541345199 11v513 518185 donne « pars mercredi avec elle ». Le passage suivant se lit « Espère la faire partir vendredi matin ». La lettre v est laissée en clair dans AVEC et VENDREDI. [5 septembre 1900](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000905-FL.jpg)

Le 16 août 1895, les trois groupes donnent « Boulet. Saint-Germain. », avec le G de Germain imprimé en clair. Le 16 septembre 1896, le groupe imprimé 3.131110 se lit « 3 cas ». Le chiffre 3 est conservé en clair, et 13 11 10 donne CAS. Les deux groupes suivants donnent « de croup ». Le découpage reproduit chaque chiffre imprimé. [16 août 1895](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950816-FL.jpg) · [16 septembre 1896](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960916-FL.jpg)

Les deux encarts des 2 et 8 septembre 1897 reprennent « les enfants » dans une consigne de rendez-vous. Dans RENCONTRENT, la fin 13 se lit 1 puis 3, soit N puis T. Le 2 septembre, le groupe imprimé 15119151193 donne M’AIMAIT et « rentrent » est imprimé en clair. Le 8, la graphie littérale LESCRNRUIER est conservée, avec « l’escalier » restitué par le contexte. [2 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1897/18970902-FL.jpg) · [8 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1897/18970908-FL.jpg)

Le 29 août 1896, 5189510 se découpe en 5, 1, 8, 9, 5, 10. Le littéral ENUIES donne « envies » dans « Ai envies folles de toi ». Le 10 août 1895, les correspondants expliquent eux-mêmes le passage de 421 à 2321, que la table rend par RON et BON. L’arrêt prévu reste indiqué par l’initiale F. [29 août 1896](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960829-FL.jpg) · [10 août 1895](https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950810-FL.jpg)

## Série V. de 1896

L’examen du premier mot sur les 54 encarts indexés sous V. en 1896 confirme la fonction calendaire de six mots. Abo indique mardi, Aco mercredi, Ado jeudi, Afo vendredi, Ago samedi et Ajo dimanche. La correspondance exacte avec le jour de parution est observée 39 fois. Il y a quatre écarts et onze encarts dont le premier mot appartient à un autre groupe. La date de rédaction peut différer de celle du journal. L’emploi des mots dans le corps peut désigner un autre jour. Lundi reste à établir. [11 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960811-V.jpg) · [12 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960812-V.jpg) · [13 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960813-V.jpg) · [Comparaison des jours](preuves/v-calendrier.tsv)

Les groupes qui commencent par ba, be, bi et bo progressent dans le temps. Avec l’ordre des consonnes b c d f g j k l m n p r s t v x z et un écart de 17 entre deux préfixes, la suite bafo, bago, bajo, bako, balo donne des rangs consécutifs. Plusieurs rangs suivent la date de parution à un jour près et certains encarts en contiennent plusieurs. C’est compatible avec une série de dates ou de lettres reçues. La signification précise de ces rangs reste ouverte. Le corps chiffré reste à résoudre. [8 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960808-V.jpg) · [1er septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960901-V.jpg) · [Observations antérieures de Müller et du forum Bibm@th](https://www.bibmath.net/forums/d/15108/2)

La transcription intégrale des 54 encarts permet de distinguer les jours, les groupes ordonnés en B et des mots chiffrés par substitution alphabétique. Un décalage de +6 donne FER, FRISEUR, CHAUD et DOIGTS le 20 août. Le même décalage donne ENROUTE le 6 août, NEIGE le 28 août et REPOS le 1er octobre. Les groupes syllabiques qui entourent ces mots restent à lire. [Relevé des encarts](preuves/v-corps.tsv) · [Reproduction du décalage](preuves/v-corps.md) · [20 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960820-V.jpg)

Du 18 août au 11 septembre, 18 des 20 encarts comportant un groupe B donnent au moins un rang égal au nombre de jours écoulés depuis le 5 août. L’écart se creuse à la fin de septembre. Une recherche dans l’OCR a en outre permis de rattacher à la série l’encart A. du 15 octobre, qui reprend six groupes syllabiques attestés sous V. [Mesures et fac-similés](preuves/v-corps.md) · [Encart A.](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961015-A.jpg)

## Correspondance P.–C. de 1896

Le relevé de 21 encarts sur 20 images identifie deux occurrences de `sdagotk` près de « renseign. ». La table YMS donne GROUCHY à chaque fois. Les groupes BAJO, BALO, BAMO et BARO apparaissent aussi dans la série V. Les deux textes de l’image nommée Jean le 7 juillet portent P. en tête et C. en finale. Les passages incertains sont signalés dans le catalogue. [Transcriptions et preuves](preuves/p-c-1896.md) · [24 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960624-P.jpg) · [9 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960709-P.jpg)

Un autre encart possible apparaît dans l’OCR du 20 juin, quatre jours plus tôt. Sept groupes caractéristiques concordent avec les fac-similés de P.–C. La page originale reste à contrôler visuellement. [Relevé de la piste](preuves/p-c-1896.md) · [Fascicule du 20 juin, p. 5](https://gallica.bnf.fr/ark:/12148/bpt6k283683w/f5.item)

## Rapprochement des séries 77 et 90

Les encarts se citent sous les numéros 77 et 90 et répètent le groupe 23029. Le relevé des 23 fac-similés dénombre 11 groupes communs. Les 223 occurrences à quatre ou cinq chiffres se décomposent toutes en un premier nombre de 10 à 701 et un rang de 01 à 42. Les lectures proposées pour certains groupes, dont 1026 pour « aime », restent à vérifier sur une clé indépendante. [Transcriptions et empreintes](preuves/77-90-transcriptions.tsv) · [Comparaison des groupes et des éditions](preuves/77-90.md) · [90, 8 août](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860808-90.jpg) · [77, 17 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860917-77.jpg)

Neuf encarts signés 5225 ou 444 en 1879 présentent la même structure et partagent **19 groupes** avec les annonces 77 et 90 de 1886. Le groupe 01026, écrit 1026 en 1886, est attesté après le pronom de première personne sous les quatre signatures. Le passage du 11 septembre 1879 suggère « je pense à vous et à vous seul[e] ». La clé commune reste à établir. [Nouveaux témoins et lecture proposée](preuves/5225-444.md) · [11 septembre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790911-444.jpg)

## Série « 17 », 1878–1879

Quatre encarts de 1879 nommés par date seule portent le nº 17 sur les fac-similés. Avec les dix encarts de 1878, ils donnent 198 repères selon la segmentation proposée. L’encart du 21 février reprend les groupes 124.30, 200.4.5 et 189.24. Celui du 9 mars reprend 279.38 et 126.25. Les répétitions étayent l’hypothèse d’un chiffre à références de page et de rang. Les essais sur six éditions de dictionnaires antérieures à la série n’ont donné aucune lecture suivie. [Relevé et essais](preuves/serie17.md) · [21 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790221.jpg) · [23 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790223.jpg) · [27 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790227.jpg) · [9 mars](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790309.jpg)

## Compléments sur DJA, CHERY et 4747

Le contrôle des encarts DJA permet de reprendre plusieurs lectures partielles. Le 5 avril 1882, la table DJA donne « Te l’ai-je pas bien prouvé jeudi ? ». Le 11 février, les deux points-virgules jouent le même rôle que les virgules après un chiffre dans la table DJA. Cela produit « M[e]rci de ta let[tre]. Moi aussi, j’ad[ore] et je baise Madja. » Le fac-similé et la sortie mécanique permettent de vérifier les deux signes. [5 avril 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820405.jpg) · [11 février 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820211.jpg)

Le premier encart CHERY fournit « suis » dans 5.7.20.5, « écris » dans 16.14,4.20.5 et « pensée » dans 2.16,25.5.16e. Les correspondances numériques suivent les 25 lettres sans W, avec A au rang 12 et un retour au début de l’alphabet après 11 → Z. En particulier 6 → T, 17 → F et 24 → M, ce qui donne « à toi seule, femme adorée ». La règle lit aussi « lettre », « ne doute pas de moi » et « t’adore » le 8 novembre. Au milieu d’« affole », la chaîne 123 se découpe en 1 puis 23. Après IDOLATRA, 258 se découpe en 25 puis 8 et donne NV. La lecture « idolâtrant » demande T pour V. En tête, 123 se découpe en 12 puis 3 et donne AQ. La fonction de Q reste ouverte. [19 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891019-CHERY.jpg) · [8 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-CHERY.jpg)

Une autre annonce N. D. J., datée du 3 juin 1879, se lit en grande partie avec DJA. La table produit exactement CAMBRAX RUE et JEAN MARDI. Le fonds Leblon identifie la rue Saint-Jean à Cambrai, ce qui conforte la restitution du nom de la ville. Le premier groupe reste à lire. [Encart du 3 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790603-NDJ.jpg) · [Fonds Leblon, rue Saint-Jean](https://ccfr.bnf.fr/portailccfr/jsp/index_view_direct_anonymous.jsp?record=eadcgm%3AEADC%3Aa1521901)

Dans la table DJA, le signe rond transcrit o vaut R dans COUVRE et D’ARD le 7 avril 1882. Le même signe termine REGR le 27 mars 1883, avant « sans te rev[oir] ». La lecture du 27 mars est complète. La forme PIN du 7 avril reste à expliquer. [7 avril 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820407-2.jpg) · [27 mars 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830327.jpg)

Le groupe 24 11 7 16 21 reproduit la lecture « écris » déjà publiée par Müller pour deux annonces « 4747 » et rattache en plus celle du 10 décembre. La structure du groupe après « Je suis … de » le 25 novembre est compatible avec « fou de désespoir ». Si cette expansion est juste, les correspondances des chiffres 7 et 11 dépendent du passage. La lecture intégrale reste ouverte. [25 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791125-4747.jpg) · [10 décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791210-4747.jpg)

La recherche de transpositions rectangulaires, en zigzag et à pas régulier a isolé un fragment chez « Mm. » le 18 septembre 1893. Les lettres de rang impair se terminent par TADORE. L’application de la même règle au 8 septembre ne fournit pas de lecture. Les deux entrées restent des hypothèses. Les encarts tardifs de L. C. 15 n’ont fourni aucun clair suivi avec ces mêmes essais. [Mm., 18 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930918-Mm.jpg) · [Mm., 8 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930908-Mm.jpg)

## Correspondance A. I. M. de 1882

La clé Landais était déjà connue. Le contrôle de l’édition Didier de 1860 corrige la lecture du 20 janvier. La sixième entrée en gras à gauche de la page 437 est « Probable », suivie de « Probablement ». Cela donne « Probable[ment] serai vendredi d[e] neuf [heures et] demi[e] et quatre [heures et] demi[e] ». La page 102 donne « Châsse » au rang 2 et « Chasse » au rang 1. « Gelée, pas [chasse] » restitue le sens de l’ouverture avec cette réserve. [Annonce du 20 janvier](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820120-AIM.jpg) · [Dictionnaire de Landais](https://archive.org/details/bub_gb_nST0CrtfIkEC)

Le 16 février, la page 61 donne « Bidet » au rang 21 et « Bien » au rang 24. Le rang 24 est employé le 27 juin et la succession « [bien] tendrement » est plausible le 16 février. L’édition consultée confirme les autres entrées littérales. Les lettres isolées et plusieurs liaisons restent incertaines. Les deux lectures restent partielles. [Annonce du 16 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820216-AIM.jpg) · [Annonce du 27 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820627-AIM.jpg) · [Vérification des références](preuves/aim-landais.md)

## Série nº 1 de 1892–1893

Les 49 fac-similés de la série ont été transcrits. Dans 36 encarts, les signatures parcourent trois fois l’alphabet par paires, avec J et W omis. Les 13 autres partagent tous des couples numériques avec ces encarts. « Silence » pour 343,1 et « voulez » pour 391,25 figurent dans les hypothèses documentées. Trois couples reviennent aussi dans une annonce signée M, le 19 juillet 1894. Les contextes communs permettent de proposer « cœur », « pensée » et « avec ». [Transcriptions et empreintes](preuves/livre-1892-1893.tsv) · [Signatures, comparaisons et éditions contrôlées](preuves/livre-1892-1893.md)

## Vérification des lectures avec 42b, 42bis et DJA

La relecture sur les images fait passer 20 transcriptions déjà enregistrées de partielles à confirmées. Les clés rejouent chaque signe du corps du message. Les formes abrégées et les initiales sont conservées dans la sortie littérale. Les expansions éditoriales figurent entre crochets dans le catalogue. Le 8 juin 1882, les groupes chiffrés rpe o5ffo6 a5eo se lisent « our little girl » et s’insèrent dans une phrase dont le début est imprimé en clair. Le 23 mars 1884, f5470 donne « tidal », terme employé pour le service entre Paris et Londres via Boulogne et Folkestone. [8 juin 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820608-PAUL.jpg) · [23 mars 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840323b-E.jpg) · [Presse britannique du 22 octobre 1881](https://archive.sandgatesociety.com/uploads/document/5cfe3ceb0a509.pdf)

Le 15 novembre 1883, 96n37 donne littéralement « buand ». La forme « quand » s’obtient en rétablissant une virgule après le 9, dont la valeur change dans la table DJA. La transcription conserve la forme imprimée. Le 25 décembre 1884, r6500 donne « oeill » avec deux L et le résultat édité lit « œil ». [15 novembre 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18831115.jpg) · [25 décembre 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18841225-D.jpg)

La comparaison avec le relevé de 94 lectures intégrales montre que 162 annonces alors partielles ont depuis été confirmées. Sept d’entre elles ont été complétées lors d’une relecture, avec les tables 42bis, B et R-1879. Les restitutions restent indiquées dans le catalogue. Le 18 décembre 1886, la table donne « m ison ou rue ». La lecture éditée rend « m[a]ison ou rue ». Le 23 juin 1885, j6cd donne « venk » et la finale attendue de « vend[redi] » correspond à 4 dans la table. [18 décembre 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861218-E.jpg) · [23 juin 1885](https://www.apprendre-en-ligne.net/crypto/Figaro/1885/18850623-J.jpg)

Avec la table 42bis, huit relectures sur les fac-similés permettent de compléter des annonces rédigées en français, en anglais ou dans les deux langues. Le 28 avril 1882, l’anglais de « Want you so much » précède « sans toi ». Le 10 janvier 1886, le voisinage imprimé de FL et LEON se retrouve sous la forme FLOW LEON le 24 février 1884. Les formes abrégées ou irrégulières restent visibles dans le clair littéral. [28 avril 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820428-PAUL.jpg) · [10 janvier 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860110-N.jpg) · [24 février 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840224-0.jpg)

Deux encarts distinguent les chiffres en clair des signes de la table 42bis. Le 25 juin 1885, le premier 2 reste le nombre dans « les 2 fois », tandis que 2r5t donne FOIS. Le mot RIDEAU est attesté en entier dans une consigne de rendez-vous en décembre 1882. Le 4 décembre 1886, « quart to 4 » reprend la construction de « quart to five » le 19 décembre. Le 16 juin 1885, la relecture des signes donne MIGHT et ABS. SXUFF conserve une anomalie qui se comprend dans « souffre d’absence ». [25 juin 1885](https://www.apprendre-en-ligne.net/crypto/Figaro/1885/18850625-E.jpg) · [17 décembre 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18821217-PAUL.jpg) · [4 décembre 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861204-G.jpg) · [19 décembre 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861219-T.jpg) · [16 juin 1885](https://www.apprendre-en-ligne.net/crypto/Figaro/1885/18850616-L.jpg)

Le 8 janvier 1884, ASK FL LEONIE reprend la construction ASK FLOW LEON du 24 février. Le 29 février 1880, la table publiée pour le 3 août de la même année s’étend par Z → B dans BONHEUR et T → K dans le dernier groupe T7jj, KISS. Le V chiffré donne encore H dans la graphie BHENTOT. [8 janvier 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840108-I.jpg) · [24 février 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840224-0.jpg) · [29 février 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800229.jpg) · [3 août 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800803.jpg)

Une autre relecture sur les fac-similés fait passer 18 annonces de partielles à intégrales. Le 20 février 1883, tm7ebog et o6ffe6t donnent directement « sharply » et « lettres ». Le 22 février, a7e46e et 7j7cf7a6 donnent « garder avantage ». La table 47 confirme la lecture du 25 janvier 1887, qui commence par « Cœur toujours même ». Elle rapproche également le 2 février du 7 novembre 1881, où le même passage sur le souvenir et les baisers permet de lire « doux ». [20 février 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830220-7.jpg) · [22 février 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830222-42.jpg) · [25 janvier 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870125-2F.jpg) · [2 février 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810202.jpg) · [7 novembre 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811107.jpg)

Le criblage avec 42bis a retrouvé l’encart du 14 décembre 1884, qui donne « M’enn[uie] de toi, mon trésor. Ta pens[ée] me suit part[out]. » Les encarts du 7 juin et des 6, 8 et 10 décembre 1881 sont rattachés à la même famille par des groupes continus tels que DENTIST FRIDAY TEN et HAPPY LETT I ADORE YOU. Ils restent partiels. En décembre, le signe a donne G dans FIG et q donne S dans PAS. La lettre b du 10 décembre peut représenter E à plusieurs endroits, avec une valeur P dans PAS. La sortie littérale conserve P et le catalogue indique les corrections proposées. [14 décembre 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18841214.jpg) · [7 juin 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810607-8.jpg) · [8 décembre 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811208-42.jpg) · [10 décembre 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811210-42.jpg) · [Table 42](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

Le contrôle des annonces déjà lues du 1er décembre 1881 et du 4 février 1882 donne deux témoins pour la formule du 7 juin 1881. La table lit LOVE BOU DEARLY pour 09j6 19i 467e0g et LOVE YOU DEARLY pour 09J6 G9I 467EOG. Le premier témoin donne aussi CHPRIE pour 3mbe56, là où « chérie » demande E. Le même phénomène rend plausibles TEN, ONE, DIMANCHE et JE dans les groupes comportant b le 10 décembre. Le dernier groupe SB FAR du 7 juin et la forme MAIGOE du 10 décembre restent à établir. [1er décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811201-42.jpg) · [4 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820204-42.jpg) · [7 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810607-8.jpg) · [10 décembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811210-42.jpg)

La table 222a couvre l’essentiel des deux lectures partielles Lili des 26 janvier et 3 février 1890. Attribuer N au signe rond transcrit 0 rend REND, LUNDI et MON dans le premier encart, puis BONH dans le second. Le groupe 1qq2m donne APPEL. L’encart du 11 janvier évoque déjà un appel à Lili. Les lectures éditées reprennent une partie des solutions proposées par Müller, avec les groupes encore incertains dans les fiches. [26 janvier](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900126-Lili2.jpg) · [3 février](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900203-LILI.jpg) · [11 janvier](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900111-O2.jpg) · [Table 222a](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

L’encart du 5 juin 1883 imprime ap6e5t et celui du 30 novembre imprime 875trc. La table donne directement GUERIS et MAISON après correction des transcriptions. Le 9 mars 1882, 89 vaut MY devant DEAR LOVED WIFE et devant FLOWERS. La valeur E du signe b explique à la fois YES et FLOWERS dans cet encart. Le 24 février 1884, la table donne le nom du Cercle de la Méditerranée, que la BnF situe à Nice. [5 juin 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830605-7.jpg) · [30 novembre 1883](https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18831130-D.jpg) · [9 mars 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820309-7.jpg) · [24 février 1884](https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840224-0.jpg) · [Cercle de la Méditerranée, BnF](https://gallica.bnf.fr/accueil/fr/html/la-jetee-promenade-symbole-du-tourisme-a-nice-12)

## Substitutions reconstruites à partir du texte chiffré

Le 16 octobre 1880, xv ptgjv est compatible avec « Je t’aime ». Les mêmes valeurs donnent le cadre i.ai te ..i. e. ...em dans la phrase précédente. « Irai te voir en novem[bre] » précise la table, puis la suite vjzvbfvjvkp se lit « empêchement » et permet de vérifier la cohérence du début. La table reconstituée couvre les 39 lettres chiffrées. [Fac-similé du 16 octobre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801016-J.jpg)

Dans l’encart E. G. du 17 mars 1893, les deux derniers mots commencent par les mêmes groupes 29 et 19. Les cinq valeurs 25 à 29 donnent R, S, T, U et V. Les trois groupes se lisent VIENT, VOUS, VOIR, entre « Un ami » et « Demain », imprimés en clair. [Fac-similé du 17 mars 1893](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930317-EG.jpg)

Une recherche de débuts et de finales ayant les mêmes motifs de répétition a signalé l’encart 12 du 18 juillet 1885. La comparaison sur l’image donne Rlgu Qfjdfjoi, qui donnent « aime toujours » avec une même substitution. Le corps commence par un mot encore incomplet. [Fac-similé du 18 juillet 1885](https://www.apprendre-en-ligne.net/crypto/Figaro/1885/18850718-12.jpg)

Les trois annonces G. A. de juin et juillet 1888 portent rl2, rl3 et rl4 dans l’ordre des parutions. « Reçu lettre » est une lecture plausible des deux lettres communes. La formule tatts, « t’att[end]s », revient dans les trois annonces. Les autres développements restent détaillés dans le catalogue. [30 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880630-GA.jpg) · [5 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880705-GA.jpg) · [11 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880711-GA.jpg)

## Signatures de la correspondance 47

La table 47 lit les signatures de six annonces. Les quatre lettres tournent d’un rang à chaque parution retrouvée. Pour le corps des trois premiers encarts, le test systématique de décalages et de découpages numériques a retrouvé un alphabet sans W numéroté de 7 à 31. Ainsi 7 vaut A, 14 vaut H et 30 vaut Y. Les nombres 7, 8 et 9 occupent chacun un chiffre, tandis que les autres en occupent deux. Ce découpage donne une seule lecture numérique pour chaque groupe des trois encarts. Le vérificateur contrôle que les signes concaténés reproduisent chaque groupe imprimé. Les signatures se lisent avec la table 47.

| Fac-similé | Vérification des groupes | Lecture |
|---|---|---|
| [14 décembre 1878](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781214.jpg) | 7·18·18 / 19·30 / 14·11·7·24·26 / 7·18·18 / 19·30 / 18·21·28·11 | All my heart, all my love. |
| [27 décembre 1878](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781227.jpg) | 13·7·20·10 / 28·11·20·10·24 / 19·15·18 / 8·7 / 7·24·10 | Gand vendr[edi]. Mil ba[isers] ard[ents]. |
| [15 janvier 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790115.jpg) | 13·7·20·10 / 16·11·27·10·15 / 22·24·21·8·7·8·18·9 / 19·15·18 / 8·7 | Gand. Jeudi probabl[e]. Mil ba[isers]. |

Le dernier 9 du troisième groupe de janvier donne C dans la sortie littérale. Le catalogue conserve PROBABLC et indique la correction en toutes lettres. Les groupes 1372010 et 87 ont exactement les mêmes valeurs dans les deux annonces françaises.

| Fac-similé | Groupe final | Sortie |
|---|---|---|
| [14 décembre 1878](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781214.jpg) | 8471 | IASM |
| [27 décembre 1878](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781227.jpg) | 4718 | ASMI |
| [15 janvier 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790115.jpg) | 7184 | SMIA |
| [9 mars 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790309b.jpg) | 1847 | MIAS |
| [11 mars 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790311b.jpg) | 8471 | IASM |
| [18 mars 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790318.jpg) | 4718 | ASMI |

Dans l’encart du 10 août 1879, le signe j complète deux mots indépendants. H4zj donne JACK et j 877m7 donne KISSES. Le fac-similé distingue le l de l87, qui donne HIS aux deux occurrences. La table lit VISHES, édité avec W dans le catalogue. [10 août 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790810.jpg)

## Majuscules et minuscules dans un encart 42 de 1882

L’encart du 3 février imprime « 39886 » puis « 3988b » dans deux occurrences de « comme ». Donner E au b minuscule fait aussi apparaître FEMME et SEUL. Le B majuscule reste P dans PAIE et PETITE. Le reste de la table rend le corps, avec les graphies tadone et chenie conservées dans la preuve. [3 février 1882](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820203-42.jpg)

## Correspondance Pierre du 19 décembre 1896

Le message entier se rechiffre avec les cinq remplacements a → b, e → f, i → k, o → p et u → x, en laissant les consonnes inchangées. Par exemple, « te voir en personne » devient tf vpkr fn pfrspnnf. « Te supplie pour la troisième fois fixer rendez-vous » devient tf sxpplkf ppxr lb trpkskfmf fpks fkxfr rfndfz vpxs. Le vérificateur compare les 89 lettres, après retrait des espaces et de la ponctuation et normalisation des accents. [Fac-similé du 19 décembre 1896](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961219-Pierre.jpg)

## Annonces numériques sans signature de 1887–1888

Treize encarts partagent les groupes 68201, 62761 et plusieurs autres. La suite 2702 61 3262 revient le 7 et le 21 septembre 1888. Le test d’un découpage fixe de gauche à droite en signes d’un ou deux chiffres ne trouve aucun choix de préfixes non vide compatible avec les douze annonces entièrement lisibles. De droite à gauche, onze ensembles de préfixes passent le contrôle de structure et aucun n’a donné de lecture suivie. [Fac-similé du 7 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880907.jpg) · [Fac-similé du 21 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880921.jpg) · [Transcriptions et empreintes](preuves/numeriques-1887-1888.tsv) · [Reproduction de l’essai](preuves/numeriques-1887-1888.md)


## Annonces signées M. 1.

Les 52 annonces B4 et les 17 annonces M9 partagent la signature M. 1., des combinaisons telles que G2, N6 et N8, et la formule « Lux ». Deux encarts corrigent expressément des erreurs de composition en faveur de M9, l’un dans la série B4 et l’autre dans la série M9. L’annonce SOL du 30 août 1891 finit elle aussi sur « D. Lux. n6 M1. ». Ces témoins permettent d’étudier les codes de cette correspondance ensemble. [Témoins et transcriptions](preuves/m1-b4-m9.md)

## Série MIG/BMA

Les suites numériques des 147 annonces ont été relevées sur les images. Leur distribution distingue notamment le 3, très souvent placé au début, et le 1, présent à la fin de 135 des 144 encarts contenant des chiffres. Le 2 est associé dans trois encarts à un envoi personnel avec adresse ou double enveloppe. La lecture « lettre personnelle » reste une hypothèse de sens. [Relevé chiffré](preuves/mig-bma-numeros.tsv) · [Mesures et passages témoins](preuves/mig-bma.md)

Deux encarts MIG de juin 1888 et un BMA du 29 janvier 1890 reprennent la suite continue 3111155551111 malgré des coupures différentes sur les fac-similés. Le relevé présente les trois témoins et compare la distribution des chiffres d’ouverture et de fin. Deux encarts MIG placent respectivement 5 et 555 après « Bientôt », dans la même formule d’ouverture. Sous BMA, les 5 encadrent « beaucoup » le 5 février 1890. Ces rapprochements donnent un indice sur la fonction des répétitions. La valeur du 5 reste ouverte. [Preuves et reproduction](preuves/mig-bma.md) · [12 juin 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870612-MIG.jpg) · [5 juillet 1887](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870705-MIG.jpg) · [5 février 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900205-BMA.jpg)

Le relevé « for ever » montre que la formule suit directement un groupe finissant sur 1 dans dix cas, sur 5 ou 9 dans trois autres, et suit « à toi » dans un cas. La réponse du 2 février 1889 reprend probablement le rythme « 1 fois par semaine, 1 ligne » dans « 1. 1. », puis termine séparément par 111. L’essai du carré de Polybe de L. S. ne couvre que 101 groupes sur 453. [Occurrences vérifiées et essai](preuves/mig-bma.md) · [2 février 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890202-MIG.jpg)

Le 9 est absent des 14 premiers encarts BMA et présent dans chacun des 10 derniers, à partir du 20 février 1890. Il apparaît d’abord seul, puis répété, alors que les formules finales en 1 persistent. Ce changement suggère un sujet repris entre février et mai. Le sens du 9 reste ouvert. [Chronologie vérifiée](preuves/mig-bma.md#apparition-du-9-dans-la-correspondance-bma) · [20 février 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900220-BMA.jpg)

## Dictionnaire de Louis et annonce PARIS de 1879

Le dictionnaire de Louis donne les 45 groupes longs de l’annonce PARIS du 8 avril 1879. La clé retranche un à la page et ajoute quatre à la colonne modulo dix. On lit « J’ai besoin de silence et d’oubli. N’écrivons plus. Adieu, Louis. » Les huit groupes courts restent ouverts. [Clé et preuves](preuves/louis-1871.md) · [Annonce PARIS](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg)

## Abréviations des séries 90 et 13

L’annonce 90 du 4 novembre 1886 se lit intégralement à l’aide des abréviations. « j. cra. t. sui. b. tr. b. inq. » donne « J[e] cra[ins] t[out]. Sui[s] b[ien] tr[iste], b[ien] inq[uiet]. » Pour la série 13, la comparaison de « mil by » et « ni by ni car » étaye « by » pour « baisers ». Plusieurs autres abréviations restent incertaines. [4 novembre 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861104-90.jpg) · [10 mai 1899](https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990510-13.jpg) · [23 juin 1899](https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990623-13.jpg)

Le 23 mai 1900, une annonce 13 propose d’écrire dans le journal. Le 9 juin, une autre indique « J’éc ts les mar Le Journal ». Trois mardis voisins ont été identifiés via l’index de l’Université de Genève. La consultation de leurs fac-similés complets et de leur OCR a renvoyé un refus d’accès dans cet environnement. La présence de la correspondance dans ces fascicules reste à vérifier. [Encart du 23 mai](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000523-13.jpg) · [Encart du 9 juin](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000609-13.jpg) · [Le Journal du 22 mai](https://visualcontagions.unige.ch/explore/corpus/document/232887/) · [29 mai](https://visualcontagions.unige.ch/explore/corpus/document/232894/) · [5 juin](https://visualcontagions.unige.ch/explore/corpus/document/232901/)
