# Campagne 005 — répertoire M1, transfert MIG et calendriers V

Base distante vérifiée : 7b2b4bf5878ac76cb50dc346bf4c5e6fde6c7c44. Deux intégrations effectuées avant ce rapport : ee40851552ef6dd644e5ed4c6362215ef3d29cb2 ajoute le TSV M1 de Codex (blob identique Android/GitHub 3597b46a47db40eda6ece02b55e5bd601c03a846) ; f61a7dddcf24ff2adea962249f5173ef20fd01ff corrige le témoin N6/N8 dans m1-b4-m9.md. Aucune promotion de statut. Les résultats des campagnes 002–004 ne sont pas recomptés.

## M1 — travaux de Codex et structure du tableau

Codex a transcrit les 52 B4 et 17 M9, vérifié les empreintes des 69 JPEG et comparé les originaux de Müller. Le script codex_m1_contraintes.py a été rejoué. G2 ouvre 43/44 B4 qui le contiennent contre 4/13 M9. G4 : 12 occurrences ; G5 : 14 ; D6 : 6 ; D8 : 6 ; N6 : 30 ; N8 : 52. La correction du 21 octobre 1888 (N8 seulement) est intégrée dans la preuve originale des deux copies. Le fichier exhaustif est dans le dépôt sous dechiffrements/preuves/m1-b4-m9-transcriptions.tsv.

M1-KEY (Codex) : la paire B4 24 octobre / M9 31 octobre 1889 reprend MOC 26 N et M8 ; B4 est cité dans le second. Le 8 novembre reprend aussi MOC 26 N et M8. Deux reprises indépendantes : C6 le 12 les 21/25 juillet 1888, Phare 20 les 24 novembre/6 décembre 1888. Huit paires B4–M9 sont possibles dans une fenêtre de 21 jours pour seulement deux B4 ; la proximité ne suffit pas. M8 paraît associé à un événement attendu ; G2 désignation, G4 écrit possible, G5 réaction possible, D8 état après nous sommes, D6 non obligatoire avec D8. Ces fonctions ne sont pas des valeurs littérales. Rapports codex-m1-text.md et codex-m1-key.md ; le script de paires reproduit exactement sa sortie.

M1-GRID (ChatGPT) : 39 types, 366 occurrences hors signatures réciproques. Retrait d'un type entier à chaque apprentissage, puis prédiction du quart de position selon la lettre ou le chiffre avec lissage 8. Correction de la première version pour les en-têtes M. 9 par le parseur Codex (chatgpt_m1_grid_v2.py). Scores logarithmiques moyens occurrence : modèle sans axe -1,47958, axe lettre -1,17758, axe chiffre -1,82755. Moyenne par type : -1,41315, -1,44230 et -1,64511 ; la lettre améliore 22/39 types seulement et détériore la moyenne par type. Effet dominé par les codes fréquents, pas preuve d'une clé de classe. 115 paires adjacentes, dont 70 de lettres différentes, 37 ascendantes ; permutation par encart p=0,3467. Aucune preuve d'un ordre alphabétique obligatoire dans les listes.

## MIG3 — longueurs des répétitions

chatgpt_mig_lengths.py utilise 103 MIG et 23 BMA hors entraînement. Même filtre 1359 et exclusion des 3 internes que le modèle antérieur ; les longueurs >=8 sont regroupées. 85 répétitions évaluées, score moyen -1,82850 nats (sans chiffre), -1,69930 (par chiffre), -1,66121 (chiffre et position avec rétrécissement vers le chiffre). 16/23 annonces améliorées par le chiffre et 17/23 par ajout de la position. La mesure porte sur les longueurs, pas sur l'ordre des groupes déjà testé en campagne 004. Les groupes sont concaténés, donc les trois exceptions de ponctuation déjà établies peuvent être fusionnées dans cette représentation.

Quatre correspondances de motifs entre MIG et BMA : BMA 4 décembre 1889 / MIG 13 juillet 1887 (1x4,5x3,1x2) ; BMA 11 et 18 décembre / MIG 28 juin 1887 (1x3,5x2,1x2) ; BMA 29 janvier 1890 / MIG 4 et 9 juin 1888 (1x4,5x4,1x4). Aucune de ces longueurs n'atteint le seuil de regroupement 8. Il s'agit de témoins déjà dans le corpus ; le dernier était déjà signalé. Codex réserve MIG-SEM pour comparer leurs contextes et les contre-exemples, sans réexécuter ce modèle.

## VP4 — tableau et relation entre les calendriers

chatgpt_v_columns_type_null.py : apprentissage 40 encarts/283 occurrences, test 15/91. Classes contextuelles voisines fixées dans le script ; comparaison distribution sans axe, préfixe, préfixe+consonne terminale. Scores gauche -2,69365/-2,71537/-2,79441 ; droite -2,54847/-2,52742/-2,54641. Modèle combiné moins bon que préfixe seul. Null corrigé par permutation des colonnes distinctes à l'intérieur de chaque rangée, 500 essais : p=0,462 à gauche et 0,054 à droite. Pas d'effet démontré, pas une réfutation de toute structure de tableau. Les trois flexions S (FRAXAS, FLEGOS, FLEROS) ne suffisent pas à établir une règle de pluriel.

chatgpt_v_calendar_joint.py : les groupes initiaux Abo,Aco,Ado,Afo,Ago,Ajo,Ako correspondent par rang aux jours mardi à lundi. Sur les 44 encarts où ils sont en tête, concordance à la parution 39/44 : 11/12 jusqu'au 16 août et 28/32 ensuite. Sur les 32 qui ont aussi une date B stricte, le jour A concorde avec au moins une date B dans 25 cas (6/9 puis 19/23). Après le 12 septembre, A n'indique le jour de parution que dans 6/10 encarts et ne coïncide qu'avec 1/3 encarts ayant B. Quatre exceptions sont d'un jour antérieur (11 août b, 30 septembre, 3 et 4 octobre), le 15 septembre Ago est samedi, publication mardi. A n'est donc pas un simple en-tête de date de parution ; compatible avec dates d'écriture ou références. Ako=lundi reste une hypothèse (pas de témoin publié lundi dans ce sous-ensemble).

Revue indépendante Codex : hors l'encart du 12 septembre, BI…U 13/13, dont 6/6 avant la date. BIGN/BIJO sont imprimés et les corrections BIGU/BIJU sont motivées, mais pas de témoin B direct le 13 septembre. Ne pas compter les deux dates déjà proposées en campagne 004 comme découvertes nouvelles.

## KEYS4 — correction littérale LC15

Codex et ChatGPT ont contrôlé l'original du 5 septembre 1880 : le relevé omettait le s dans 5sys et répétait g. La transcription corrigée entière est 6mh2m9609m smg93p5sys6m5s7m g 9 836. Le clair mécanique avec table inchangée est « recletrste bentadmbmbrembie n t par. ». Sans espaces, la fin est TADMBMBREMBIENTPAR. La variante locale donne TADMBMBREVBIENTPAR ; [reviendrai bientôt à Paris] est une expansion possible, non littérale. L'image imprime le même 5 dans MBMB et REV proposé : interdit d'en faire une substitution globale.

Le script chatgpt_lc15_review_overlay.py conserve la correction comme surcouche contrôlée par SHA256. Sur les 16 encarts, six occurrences de 6m5 ; règles candidates limitées aux fragments 6m5mg (2), 6m5s7mg9 (1), 6m5836 (1), soit quatre contextes dans quatre encarts. Les deux autres, dont 6m5370 (REMAIS, frontière de mot), restent inchangés. Le résultat est une correction de transcription vérifiée et des propositions locales déjà amorcées, pas quatre nouvelles solutions. Le fichier principal et ses sorties restent inchangés : intégration additive, aucun changement de statut. Les deux lectures VTA/42bis déjà publiées restent locales ; 47 réexaminé sans nouvelle clé ni expérimentation dédiée significative.

## BOOK4 — éditions Beaujean

Onze pages imprimées vérifiées sur trois éditions distinctes, pas seulement la pagination des notices. Les cribs restent conjecturaux, donc chaque exclusion est conditionnelle à leur exactitude.

* Abrégé Beaujean 1876, Google Books RL0SAAAAYAAJ : p10 ACÉ–ACQ, p137 CAL–CAL, p496 FRI–FRI, p701 MES–MES, incompatibles avec AIME/CŒUR/PENSE/VIE de 77/90. Scans et URLs dans experiments/book4_google/manifest.tsv (les quatre pages récupérées et relues). https://books.google.fr/books?id=RL0SAAAAYAAJ&pg=PA137
* Petit dictionnaire universel 1878, 0r0pAAAAYAAJ : p10 ADAL–ADME, p74 BERG–BERR, p137 CHER–CHEV ; incompatibles avec AIME/CŒUR. P271/391/496/701 non fournies par le lecteur Google lors de cette tentative, non évaluées. https://books.google.fr/books?id=0r0pAAAAYAAJ&pg=PA74
* Abrégé avec supplément 1886, Internet Archive dictionnairedela00beau : pagination de l'annexe doublée aux premières pages, scandata décalé d'une feuille pour p10/74. Folios numériques corrects n23, n87, n284, n404 pour pages imprimées 10,74,271,391 : ACE–ACQ, AUT–AVA, CUV–CYN, END–ENG. Ne correspondent pas aux quatre cribs du nº1 AIME, CŒUR, PENSÉE, VOULEZ. Édition trop tardive pour 1879. https://archive.org/details/dictionnairedela00beau

Les pages sont dans experiments/book_pages et book4_google, métadonnées et empreintes préservées. Aucune édition exacte identifiée ; Hocquart 1824 et autres éditions du petit Beaujean restent ouvertes.

## Bilan

Cinq nouveaux modèles/contrôles calculés (MIG-longueurs, M1-grid, V-colonnes, V-calendrier, LC15-overlay), plus trois éditions réelles, les revues Codex et deux intégrations initiales. Aucun nouveau clair intégral ni nouvelle valeur littérale certaine. Un encart LC15 corrigé littéralement en surcouche et une référence M1 corrigée dans la preuve originale. Quatre variantes LC15 contextuelles propagées uniquement comme candidates. Les 69 transcriptions constituent un corpus vérifiable désormais disponible sur GitHub ; ne pas compter leur transcription comme déchiffrement. Réserver les tâches suivantes en fonction des résultats de MIG-SEM. Aucun agent secondaire CoS relancé ; Codex a collaboré directement.

## Annexes : revues de Codex et reproduction

Les chemins des scripts sont conservés tels qu'exécutés dans `/sdcard/Download/Figaro_collab`, dossier voisin de `Figaro`. Le TSV M1 publié est identique à `experiments/codex_m1_transcriptions.tsv`. Reproduire sur la copie Android existante ou adapter les noms des répertoires à un clone GitHub. Les sorties exclusives doivent être générées dans un dossier de travail propre.

### reports/codex-m1-text.md

# M1-TEXT — 69 encarts relus et contraintes de contexte

Les [transcriptions](../experiments/codex_m1_transcriptions.tsv) couvrent les 52 encarts indexés B4 et les 17 indexés M9 dans le recensement Müller. Les 69 JPEG locaux ont été comparés octet par octet aux images de Müller. Le TSV conserve l’URL et l’empreinte SHA-256 de chacun. Le recadrage de SOL du 30 août 1891, déjà rattaché à la correspondance, reste un témoin externe à ce relevé. [Recensement Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [SOL, 30 août 1891](https://www.apprendre-en-ligne.net/crypto/Figaro/1891/18910830-SOL.jpg)

Les abréviations et les casses lisibles sont conservées. Les exposants de numérotation sont mis sur la ligne. Les retours de ligne sont remplacés par un espace et les mots coupés en fin de ligne sont joints. La transcription indique les alternatives de lecture entre crochets, notamment `[0/O]` dans certains groupes et `[l/1]` le 8 octobre 1890. Le début `Mq` du 7 septembre 1889 est conservé sous l’identifiant M9 de Müller. Le 8 septembre, le correspondant demande lui-même de lire M9. [7 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890907-M9.jpg) · [8 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890908-M9.jpg) · [8 octobre 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18901008-B4.jpg)

## Répartition des groupes

| Groupe | B4, occurrences / encarts | M9, occurrences / encarts |
| --- | ---: | ---: |
| G2 | 45 / 44 | 14 / 13 |
| G4 | 5 / 5 | 7 / 7 |
| G5 | 10 / 8 | 4 / 4 |
| D6 | 1 / 1 | 5 / 5 |
| D8 | 2 / 2 | 4 / 4 |
| N6 | 22 / 22 | 8 / 8 |
| N8 | 35 / 33 | 17 / 17 |

Le script regroupe les graphies avec ou sans espace à l’intérieur d’un code. La position est mesurée en caractères dans le corps, après retrait de l’en-tête. G2 ouvre le corps de 43 des 44 B4 où il apparaît, et de quatre des 13 M9 où il apparaît. Les 30 occurrences de N6 sont dans le dernier quart du corps. N8 est en fin de texte dans 45 cas sur 52 avec la même mesure. Ces positions renseignent leur emploi. Leur valeur littérale reste ouverte. [Sortie du script](../experiments/codex_m1_contraintes.txt)

- **G2** apparaît dans « près de G2 », « att. G2 » et « mon g2 » sous M9. Les trois constructions étayent son emploi comme désignation du correspondant. La place très différente sous B4 permet de tester cette fonction sur les deux signatures. [7 juin 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890607-M9.jpg) · [11 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890911-M9.jpg) · [13 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890913-M9.jpg)
- **G4** accepte une date sous les deux signatures, dans « g4 du 12 » et « g4 du 2 ». Il est aussi suivi de « qui cons. et sou. cour. » ou « qui me don. esp. ». Une référence à un écrit ou à une nouvelle est compatible avec ces reprises. La valeur exacte reste ouverte. [13 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880613-B4.jpg) · [25 juillet 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880725-B4.jpg) · [17 mai 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890517-M9.jpg) · [6 juillet 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890706-M9.jpg)
- **G5** suit plusieurs mentions de réception et apparaît dans « ne puis dire comb. g5 », « g5 à l’idée que gar » et « g5 ret. ». Ces trois contextes étendent son emploi au-delà de la réception d’une lettre. Une réaction affective reste plausible. [10 mai 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880510-B4.jpg) · [13 juillet 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890713-M9.jpg) · [8 novembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-M9.jpg) · [8 octobre 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18901008-B4.jpg)
- **D8** suit une abréviation de « nous sommes » dans ses quatre occurrences sous M9. Sous B4, il se trouve dans une énumération et dans « b7 et d8 pouv. sup. souf. ». **D6** coexiste avec D8 dans cinq encarts, dont un sous B4. Le 17 mai 1889, « c3 d 6 qui n. donne force » laisse ouverte la portée de la relative. Le 8 novembre, D6 apparaît sans D8. Les contextes autorisent des essais de lecture, dont « unis » pour D8, avec encore plusieurs expansions possibles. [23 mai 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880523-B4.jpg) · [10 novembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881110-B4.jpg) · [17 mai 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890517-M9.jpg) · [8 novembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-M9.jpg)

Le B4 du 21 octobre 1888 se termine par « merc. à toi, n8, esp, foi, Lux, M1 ». La référence à cet encart pour `n6, n8, M1` dans la synthèse existante mérite d’être corrigée en revue. Le Mq du 7 septembre 1889 porte bien « Lux, n6, n8. M1. ». [21 octobre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881021-B4.jpg) · [7 septembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890907-M9.jpg)

Depuis le dossier de collaboration, la commande vérifie les identifiants, les URL, les empreintes locales et les deux effectifs avant de recalculer les mesures.

```sh
python experiments/codex_m1_contraintes.py
```

### reports/codex-m1-key.md

# M1-KEY — références datées, réponses possibles et contre-exemples

Le test utilise les [69 transcriptions vérifiées](../experiments/codex_m1_transcriptions.tsv). Le [script](../experiments/codex_m1_paires.py) vérifie leurs empreintes, compare les dates de parution et repère huit formes de références datées. Les dates abrégées sans mois restent sous la forme imprimée. Onze fac-similés cités ont été de nouveau comparés à la copie de Müller.

## Paires d’encarts

Il existe trois paires entre B4 et M9 distantes d’au plus sept jours, cinq à quatorze jours, huit à vingt et un jours et douze à trente jours. Les huit paires à trois semaines impliquent seulement deux encarts B4, ceux des 3 et 24 octobre 1889. La proximité chronologique seule peut donc attribuer plusieurs réponses plausibles au même message.

| Encarts | Reprise | Portée |
| --- | --- | --- |
| B4 du 24 octobre et M9 du 31 octobre 1889 | `moc 26 N` et `m8` | Le second imprime aussi `b4` entre les deux groupes. C’est le meilleur témoin d’une reprise d’un encart à l’autre. |
| M9 du 8 novembre 1889 | `moc 26 N` et `m8` | Le même repère revient après la paire, avec « que de nouv. m8 ». Le type de rendez-vous reste ouvert. |
| B4 des 21 et 25 juillet 1888 | `C6 le 12` dans les deux encarts | Le 25 ajoute `g4 du 12`. La date peut être commune. Les constructions `le 12` et `du 12` permettent des fonctions distinctes. |
| B4 du 24 novembre et du 6 décembre 1888 | « serai phare 20 » et « m8 à phar. le 20 » | Les deux encarts associent le jour 20 au même lieu possible. La formulation du 24 fournit un contrôle sur l’usage d’un repère de présence ou de rendez-vous. |

Si N et D désignent bien novembre et décembre, la date du 26 novembre reprise à partir du 24 octobre précède de six jours le 2 décembre évoqué le 17 octobre. « Sinon avant » est compatible avec un changement de date. Les annonces laissent ouverte l’identité de l’événement visé par les deux dates. [17 octobre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891017-M9.jpg) · [24 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891024-B4.jpg) · [31 octobre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891031-M9.jpg) · [8 novembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-M9.jpg)

Le témoin du 13 juin 1888, « du rev. où m8 », rapproche aussi M8 d’un événement de retrouvailles sans date chiffrée. « Dis-moi que m8 », suivi plus loin de « viens », donne un second contexte indépendant. Les passages soutiennent la fonction d’événement attendu. Ils laissent ouvertes les lectures « rencontre », « retour » et leurs expansions verbales. [13 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880613-B4.jpg) · [21 juillet 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880721-B4.jpg) · [25 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880725-B4.jpg) · [24 novembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881124-B4.jpg) · [6 décembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881206-B4.jpg) · [6 juillet 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890706-M9.jpg)

## Contraintes sur les valeurs

- **G2** se comporte comme une désignation dans « mon g2 » et « près de G2 ». Le 16 septembre, « pens. av. G 2 pend. voy. » offre un contrôle distinct. Des expressions comme « ange », « ami » ou un surnom restent compatibles avec ces emplois. [7 juin 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890607-M9.jpg) · [11 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890911-M9.jpg) · [16 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890916-M9.jpg)
- **G4** fonctionne comme antécédent nominal dans « g4 qui me don. esp. » et « g4 qui cons. et sou. cour. ». Les deux références datées étayent « mot », « lettre » ou « nouvelle ». La proximité de `C6 le 12` rattache G4 au passage sur les préparatifs, avec une fonction exacte encore incertaine. [13 juin 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880613-B4.jpg) · [25 juillet](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880725-B4.jpg) · [17 mai 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890517-M9.jpg) · [6 juillet 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890706-M9.jpg)
- **G5** suit des accusés de réception, mais les contextes indépendants « g5 à l’idée que gar » et « g5 ret. » demandent une portée plus large ou une segmentation particulière. « Merci » convient à « g5 mil. fois », avec une répétition dans les deux encarts qui portent « g5 merci ». « Joie » est plausible près d’un retour, avec un développement supplémentaire dans « g5 mil. fois ». Aucune des deux substitutions directes ne couvre tous les emplois. [3 mai 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890503-M9.jpg) · [1er décembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881201-B4.jpg) · [8 novembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-M9.jpg) · [8 octobre 1890](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18901008-B4.jpg)
- **D8 et D6** coexistent dans quatre M9 consécutifs entre le 17 mai et le 21 juin 1889 et dans le B4 du 23 mai 1888. La suite « nous sommes D8 » accepte « unis » et « ensemble ». Le témoin B4 « b7 et d8 pouv. sup. souf. » laisse ouvertes la portée de D8 et la ponctuation. D6 s’emploie aussi sans D8 le 8 novembre, ce qui l’exclut comme complément obligatoire du même groupe. [23 mai 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18880523-B4.jpg) · [10 novembre 1888](https://www.apprendre-en-ligne.net/crypto/Figaro/1888/18881110-B4.jpg) · [17 mai 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890517-M9.jpg) · [21 juin 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18890621-M9.jpg) · [8 novembre 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891108-M9.jpg)

Reproduction depuis Figaro_collab.

```sh
python experiments/codex_m1_paires.py | cmp - experiments/codex_m1_paires.txt
```

### reports/codex-revue-v-lc15.md

# Revue indépendante de V et LC15

Tâche `REVUE-V-LC15`. Les transcriptions utilisées sont celles de la copie Android du Figaro. Les 11 JPEG des contrôles sont identiques dans les copies Android et Termux et sur le site de Müller. La [campagne 004](https://github.com/aureleindicia/figaro-cryptogrammes/commit/7b2b4bf5878ac76cb50dc346bf4c5e6fde6c7c44) est la référence pour les hypothèses à examiner.

## V, 12 septembre 1896

La photographie imprime bien `Ago bign bijo larpo`. Le dernier caractère de `bign` a la même forme que le `n` initial de `nula` et `nuba` sur la même image. Le dernier caractère de `bijo` est rond comme ceux de `Ago` et `larpo`. Les deux graphies doivent rester dans la transcription. [Encart du 12 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960912-V.jpg)

En retirant l’encart du 12, on retrouve `BA…O` 14 fois, `BE…A` 17 fois, `BI…U` 13 fois et `BO…I` 4 fois, sans variante sous le même motif à trois lettres fixes. Six occurrences de `BI…` précèdent le 12 septembre et toutes finissent en U. Cette contrainte prédit `BIGU` et `BIJU` avant de consulter le jour de parution. Le calendrier de rangs existant donne respectivement 38 et 39, soit les 12 et 13 septembre avec le 5 août au rang zéro. `BIDU` et `BIFU` donnent les 10 et 11. Le 15 septembre fournit `BILU` au rang 41. Le 13 septembre ne fournit aucun groupe B qui confirmerait directement la forme `BIJU`. [10 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960910-V.jpg) · [11 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960911-V.jpg) · [13 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960913-V.jpg) · [15 septembre](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960915-V.jpg)

Je valide les deux restitutions comme hypothèses calendaires motivées. En les comptant, on passe de 48 groupes dans 37 encarts à 50 groupes dans 38 encarts. Les deux nouveaux rangs proviennent du même imprimé.

## LC15, 1879–1880

J’ai relu les quatre encarts où revient `6m5`. Les six occurrences contiennent le même chiffre 5, y compris les deux occurrences du 7 octobre 1879, séparées par un retour de ligne. Les variantes suivantes changent uniquement la valeur du 5 visé.

| Date | Chiffré | Table actuelle | Variante locale |
| --- | --- | --- | --- |
| 7 octobre 1879 | `6m5370` | REMAIS | REVAIS, qui brise « écrire mais bien » |
| 7 octobre 1879 | `6m5mgd83670` | REMENUPARIS | REVENUPARIS, compatible avec « revenu [à] Paris » |
| 21 octobre 1879 | `6m54y` | REMFM | REVFM, sans gain de lecture établi |
| 21 octobre 1879 | `6m5mgy72s` | REMENMILB | REVENMILB, même groupe `6m5mg` que le 7 octobre |
| 5 septembre 1880, relevé antérieur | `6m5s7mgg9836` | REMBIENNTPAR | REVBIENNTPAR |
| 10 octobre 1880 | `6m5836` | REMPAR | REVPAR, compatible avec un retour à Paris |

[7 octobre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791007-LC15.jpg) · [21 octobre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791021-LC15.jpg) · [5 septembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800905-LC15.jpg) · [10 octobre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801010-LC15.jpg)

La meilleure proposition porte sur le groupe entier `6m5mg`, qui revient sur deux encarts et pourrait donner REVEN. L’encart du 7 octobre donne dans le même temps le contre-exemple `5370` = MAIS. Le 17 septembre 1879 donne lui aussi `5370` = MAIS et le 19 septembre 1880 donne `5sys` = MBMB. Ces témoins conservent 5=M. Les deux lectures de 1880 restent des extensions possibles. Le corpus principal reste inchangé. [MAIS, 17 septembre 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790917-LC15.jpg) · [MBMB, 19 septembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800919-LC15.jpg)

### Nouvelle relecture du 5 septembre 1880

L’agrandissement montre la suite `93p5sys6m5s7m g9 836`. Le relevé antérieur omettait le `s` après le premier `5` et répétait le `g` de `g9`. La table donne alors exactement `TADMBMBREMBIENTPAR`, espaces retirés. En changeant seulement le second `5` après `93p`, on obtient `TADMBMBREVBIENTPAR`, compatible avec « t’ad[ore], M. B. M. B. Rev[iendrai] bient[ôt à] Par[is] ». Le même encart fournit donc un deuxième contraste entre le 5 de MBMB et le 5 de REV proposé. La première partie de l’encart et la valeur locale de REV restent à statuer. [5 septembre 1880](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800905-LC15.jpg)

Reproduire les calculs depuis Figaro_collab.

```sh
python experiments/codex_revue_v_lc15.py
```

### experiments/codex_m1_contraintes.py

```
"""Vérifie le relevé M1 et mesure les positions des groupes sur les transcriptions."""

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
CORPUS = ICI.parents[1] / "Figaro"
ENTETE = re.compile(r"^(?:B\s*4|M\.?\s*[9q])\s*[.,—:]?\s*", re.I)
GROUPES = ("g2", "g4", "g5", "d6", "d8", "n6", "n8")


def charger():
    with (CORPUS / "Audit/donnees/annonces.jsonl").open(encoding="utf-8") as fichier:
        catalogue = {Path(a["image"]).stem: a for a in map(json.loads, fichier)
                     if a["image"].endswith(("-B4.jpg", "-M9.jpg"))}
    with (ICI / "codex_m1_transcriptions.tsv").open(encoding="utf-8", newline="") as fichier:
        lignes = list(csv.DictReader(fichier, delimiter="\t"))
    assert len(lignes) == len(catalogue) == len({r["image"] for r in lignes}) == 69
    corps = []
    for ligne in lignes:
        identifiant = ligne["image"]
        annonce = catalogue[identifiant]
        image = CORPUS / "01_Cryptogrammes" / annonce["image"]
        assert hashlib.sha256(image.read_bytes()).hexdigest() == ligne["sha256"]
        assert annonce["url_image"] == ligne["source"]
        imprime = ligne["transcription"]
        entete = ENTETE.match(imprime)
        assert entete, identifiant
        corps.append((identifiant, imprime[entete.end():]))
    assert Counter(i.rsplit("-", 1)[1] for i, _ in corps) == {"B4": 52, "M9": 17}
    return corps


def mesurer(corps):
    for groupe in GROUPES:
        motif = re.compile(rf"(?<![a-z0-9]){groupe[0]}\s*{groupe[1]}(?![a-z0-9])", re.I)
        for famille in ("B4", "M9"):
            textes = [t for i, t in corps if i.endswith("-" + famille)]
            occurrences = [list(motif.finditer(texte)) for texte in textes]
            print(groupe, famille, "encarts", sum(bool(m) for m in occurrences),
                  "occurrences", sum(map(len, occurrences)),
                  "initiales", sum(bool(m and m[0].start() == 0) for m in occurrences),
                  "dernier_quart", sum(m.start() >= .75 * len(t)
                                      for t, matchs in zip(textes, occurrences) for m in matchs))
        for i, texte in corps:
            if groupe in {"g4", "g5", "d6", "d8"}:
                for m in motif.finditer(texte):
                    print(i, groupe, texte[max(0, m.start() - 26):m.end() + 38])


if __name__ == "__main__":
    mesurer(charger())
```

### experiments/codex_m1_paires.py

```
"""Recherche des références datées récurrentes et rejoue les contextes de M1-KEY."""

import csv
import itertools
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

from codex_m1_contraintes import charger

ICI = Path(__file__).resolve().parent
REFERENCES = {
    "MOC": r"\bmoc\s+(\d{1,2})\s*([ND])\b",
    "C6-le": r"\bc\s*6\s+le\s+(\d{1,2})\b",
    "G4-du": r"\bg\s*4\s+du\s+(\d{1,2})\b",
    "dépêche-du": r"\bdép\.\s+du\s+(\d{1,2})\b",
    "Phare": r"\bphar(?:e|\.)\s+(?:le\s+)?(\d{1,2})\b",
    "retour": r"\bret\.\s+(?:le\s+)?(\d{1,2})\b",
    "départ": r"\bparti\s+(?:le\s+)?(\d{1,2})\b",
    "message": r"\bmess\.\s+(?:(?:du|le)\s+)?(\d{1,2})\b",
}

CONTEXTES = {
    "g2": ("18890607-M9|mon g2", "18890911-M9|près de G2",
           "18891108-M9|av. D et G2", "18890916-M9|pens. av. G 2 pend. voy."),
    "g4": ("18880725-B4|g4 du 12", "18890517-M9|g4 du 2",
           "18890706-M9|g4 qui me don. esp.", "18880613-B4|g4 qui cons. et sou. cour."),
    "g5": ("18880523-B4|reç. 3o let. av. fleur, g5", "18881201-B4|g5 mil. fois",
           "18890713-M9|ne puis dire comb. g5", "18891108-M9|g5 à l’idée que gar",
           "18901008-B4|g5 ret."),
    "d8": ("18890517-M9|n. somm. d 8", "18890524-M9|n. som. d8",
           "18890607-M9|n. somm d8 et d6", "18890621-M9|q. n. som. d8",
           "18881110-B4|b7 et d8 pouv. sup. souf."),
    "d6": ("18890517-M9|c3 d 6 qui n. donne force", "18890524-M9|c3 d6 et pl. q. jam.",
           "18890607-M9|d8 et d6", "18890621-M9|que d6 et q. n. som. d8",
           "18891108-M9|que d6 et mer"),
    "m8": ("18891024-B4|Paris moc 26N m8", "18891031-M9|moc 26 N, b4, m8",
           "18891108-M9|que de nouv. m8", "18881206-B4|m8 à phar. le 20",
           "18880613-B4|du rev. où m8", "18890706-M9|dis-moi que m8"),
}


def dater(identifiant):
    return date.fromisoformat(identifiant[:8])


def principaux(resultats):
    signatures = {i: i.rsplit("-", 1)[1] for i in resultats}
    paires = [(a, b, (dater(b) - dater(a)).days)
              for a, b in itertools.combinations(sorted(resultats), 2)
              if signatures[a] != signatures[b]]
    for borne in (7, 14, 21, 30):
        proches = [(a, b, d) for a, b, d in paires if d <= borne]
        print(f"Paires B4–M9, {borne} jours :", len(proches))
        if borne == 21:
            for a, b, ecart in proches:
                print(a, b, ecart)


def references(resultats):
    repetitions = defaultdict(list)
    for identifiant, corps in resultats.items():
        for categorie, motif in REFERENCES.items():
            for m in re.finditer(motif, corps, re.I):
                cle = (categorie, int(m[1]), m[2].upper() if m.lastindex == 2 else "")
                repetitions[cle].append(identifiant)
                print("Référence", identifiant, m[0])
    for cle, images in sorted(repetitions.items()):
        for a, b in itertools.combinations(sorted(set(images)), 2):
            ecart = (dater(b) - dater(a)).days
            if ecart <= 30:
                print("Reprise", *cle, a, b, ecart)


def main():
    resultats = dict(charger())
    principaux(resultats)
    references(resultats)
    with (ICI / "codex_m1_transcriptions.tsv").open(encoding="utf-8", newline="") as fichier:
        origines = {r["image"]: r["source"] for r in csv.DictReader(fichier, delimiter="\t")}
    for groupe, temoins in CONTEXTES.items():
        for temoin in temoins:
            identifiant, extrait = temoin.split("|", 1)
            assert extrait in resultats[identifiant], (identifiant, extrait)
            print("Contexte", groupe, identifiant, extrait, origines[identifiant])


if __name__ == "__main__":
    main()
```

### experiments/codex_revue_v_lc15.py

```
"""Rejoue les témoins et contre-exemples de la revue indépendante V et LC15."""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

CORPUS = Path(__file__).resolve().parents[2] / "Figaro"
DECOUVERTES = CORPUS / "07_Decouvertes"
sys.path.insert(0, str(DECOUVERTES))
from verifier import mapping  # noqa: E402


def calendrier():
    consonnes = "bcdfgjklmnprstvxz"
    motif = re.compile(rf"b[aeio][{consonnes}][a-z]")
    with (DECOUVERTES / "preuves/v-corps.tsv").open(encoding="utf-8") as fichier:
        mots = [(r["image"], w) for r in csv.DictReader(fichier, delimiter="\t")
                for w in re.findall(r"[a-z]+", r["chiffre"].lower()) if motif.fullmatch(w)]
    suffixes = defaultdict(Counter)
    avant = defaultdict(Counter)
    for image, mot in mots:
        if image != "18960912-V":
            suffixes[mot[:2]][mot[-1]] += 1
        if image[:8] < "18960912":
            avant[mot[:2]][mot[-1]] += 1
    assert (len(mots), len({image for image, _ in mots})) == (50, 38)
    assert suffixes == {"ba": {"o": 14}, "be": {"a": 17}, "bi": {"u": 13}, "bo": {"i": 4}}
    assert avant["bi"] == {"u": 6}
    print("Voyelles hors du 12 septembre", dict(suffixes))
    print("Voyelles observées avant le 12 septembre", dict(avant))
    publication = date(1896, 9, 12)
    origine = date(1896, 8, 5)
    for image, mot in mots:
        if image != "18960912-V":
            continue
        bloc = "aeio".index(mot[1])
        rang = 17 * bloc + consonnes.index(mot[2])
        cible = origine + timedelta(days=rang)
        proposition = mot[:3] + avant[mot[:2]].most_common(1)[0][0]
        print(mot, proposition, rang, cible, (cible - publication).days)


def lc15():
    table = mapping("LC15")
    with (DECOUVERTES / "preuves/lectures.jsonl").open(encoding="utf-8") as fichier:
        lignes = [ligne for ligne in map(json.loads, fichier) if ligne["cle"] == "LC15"]
    decode = str.maketrans(table)
    occurrence = 0
    temoins_reven = set()
    for ligne in lignes:
        chiffre = re.sub(r"[^a-z0-9]", "", ligne["chiffre"].lower())
        for match in re.finditer(r"6m5", chiffre):
            occurrence += 1
            debut = match.start()
            extrait = chiffre[debut:debut + 12]
            clair = extrait.translate(decode)
            alternatif = clair[:2] + "v" + clair[3:]
            if extrait.startswith("6m5mg"):
                temoins_reven.add(ligne["image"])
            print(ligne["image"], debut, extrait, clair, alternatif)
    assert occurrence == 6
    assert temoins_reven == {"1879/18791007-LC15.jpg", "1879/18791021-LC15.jpg"}
    assert "5370".translate(decode) == "mais"
    assert "5sys".translate(decode) == "mbmb"
    septembre = "93p5sys6m5s7mg9836".translate(decode)
    assert septembre == "tadmbmbrembientpar"
    print("5 septembre relu :", septembre, septembre.replace("rem", "rev", 1))


if __name__ == "__main__":
    calendrier()
    lc15()
```

### experiments/chatgpt_mig_lengths.py

```
"""MIG -> BMA: predict repeated digit run lengths, not merely reduced patterns.
All BMA observations excluded from training; compare unigram vs digit and
digit/position conditioning, with fixed smoothing and tail bucket >=8.
"""
import csv,re,itertools,collections,math,json,random
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/mig-bma-numeros.tsv").open(),delimiter="\t"))
    data=collections.defaultdict(list)
    for r in rows:
        s=re.sub(r"\D","",r["groupes"])
        if not s or set(s)-set("1359") or "3" in s.removeprefix("3"):continue
        s=s.removeprefix("3")
        runs=[(k,min(8,len(list(g)))) for k,g in itertools.groupby(s)]
        if not runs:continue
        data[r["image"].rsplit("-",1)[1]].append((r["image"],runs))
    def samples(runs):
        for i,(k,l) in enumerate(runs):
            pos="sole" if len(runs)==1 else "initial" if i==0 else "final" if i==len(runs)-1 else "middle"
            yield k,pos,l
    c=collections.Counter();d=collections.defaultdict(collections.Counter);p=collections.defaultdict(collections.Counter)
    for _,runs in data["MIG"]:
        for k,pos,l in samples(runs):
            c[l]+=1;d[k][l]+=1;p[k,pos][l]+=1
    def prob(c,l):return (c[l]+1)/(sum(c.values())+8)
    def scores(runs):
        vals=[0.,0.,0.]
        for k,pos,l in samples(runs):
            base=prob(c,l);digit=prob(d[k],l)
            # Shrink sparse position distributions toward the digit distribution.
            cond=(p[k,pos][l]+8*digit)/(sum(p[k,pos].values())+8)
            for j,q in enumerate([base,digit,cond]):vals[j]+=math.log(q)
        return vals
    out=[dict(image=im,runs=r,logp=scores(r)) for im,r in data["BMA"]]
    n=sum(len(x["runs"]) for x in out)
    s=[sum(x["logp"][j] for x in out)/n for j in range(3)]
    print("MIG train",len(data["MIG"]),"BMA test",len(out),"runs",n,"log scores",s)
    print("improved ads digit vs baseline",sum(x["logp"][1]>x["logp"][0] for x in out),"position vs digit",sum(x["logp"][2]>x["logp"][1] for x in out))
    print("MIG length frequencies", {k:dict(v) for k,v in d.items()})
    print("BMA length frequencies",dict(collections.Counter((k,l) for x in out for k,l in x["runs"])))
    # Exact repeated full patterns between the two signatures.
    by=collections.defaultdict(list)
    for im,r in data["MIG"]:by[tuple(r)].append(im)
    cross=[(x["image"],by[tuple(x["runs"])],x["runs"]) for x in out if tuple(x["runs"]) in by]
    print("cross-pattern bucket matches",cross)
    with Path(__file__).with_name("chatgpt_mig_lengths.json").open("x") as f:json.dump(dict(train=len(data["MIG"]),test=out,n=n,scores=s,counts={k:dict(v) for k,v in d.items()},cross=cross),f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_m1_grid_v2.py

```
"""Reproduce the M1-grid experiment with the exact heading parser from Codex.
The original run remains available; this version fixes dotted M. 9 headings.
"""
import csv,re,collections,math,random,json,hashlib
from pathlib import Path
from codex_m1_contraintes import charger
def main():
    rows=charger();data=[];adj=[]
    pat=re.compile(r"(?<![a-z0-9])([a-z])\s*([1-9])(?![a-z0-9])",re.I)
    for im,s in rows:
        fam=im.rsplit("-",1)[1]
        s=re.sub(r"M\s*(?:1|\[I/1\])[,.\s]*$","",s,flags=re.I)
        clean=[]
        for m in pat.finditer(s):
            k="".join(m.groups()).lower()
            if k in ("b4","m9","m1"):continue
            data.append((im,fam,k,min(3,int(4*m.start()/max(1,len(s))))))
            clean.append((m,k))
        for (a,k),(b,l) in zip(clean,clean[1:]):
            if re.fullmatch(r"[\s,.;:—–-]*",s[a.end():b.start()]):adj.append((im,k,l))
    codes=sorted({x[2] for x in data})
    def test(axis):
        losses=[0.,0.];by={}
        for k in codes:
            train=[x for x in data if x[2]!=k];hold=[x for x in data if x[2]==k]
            glob=collections.defaultdict(collections.Counter);specific=collections.defaultdict(collections.Counter)
            for im,f,c,b in train:glob[f][b]+=1;specific[f,c[axis]][b]+=1
            values=[0.,0.]
            for im,f,c,b in hold:
                p=(glob[f][b]+1)/(sum(glob[f].values())+4)
                q=(specific[f,c[axis]][b]+8*p)/(sum(specific[f,c[axis]].values())+8)
                values[0]+=math.log(p);values[1]+=math.log(q)
            by[k]=[v/len(hold) for v in values]
            for i,v in enumerate(values):losses[i]+=v
        return dict(micro=[x/len(data) for x in losses],macro=[sum(v[j] for v in by.values())/len(by) for j in (0,1)],improved_types=sum(v[1]>v[0] for v in by.values()),by=by)
    out={str(a):test(a) for a in (0,1)}
    for a,v in out.items():print("axis",a,"types",len(codes),"occurrences",len(data),"micro",v["micro"],"macro",v["macro"],"improved",v["improved_types"])
    ordered=[(im,k,l) for im,k,l in adj if k[0]!=l[0]]
    n=sum(k[0]<l[0] for _,k,l in ordered)
    by=collections.defaultdict(list)
    for im,k,l in ordered:by[im].append(1 if k[0]<l[0] else -1)
    observed=sum(map(sum,by.values()));rng=random.Random(1888)
    null=[sum(sum(v)*rng.choice([-1,1]) for v in by.values()) for _ in range(10000)]
    print("adjacent",len(adj),"different rows",len(ordered),"ascending",n,"p",sum(x>=observed for x in null)/len(null))
    out["order"]=dict(pairs=ordered,ascending=n,p=sum(x>=observed for x in null)/len(null))
    with Path(__file__).with_name("chatgpt_m1_grid_v2.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_v_columns_type_null.py

```
"""Does a common terminal consonant carry a transferable contextual role?
Predict context class from row vs column or both, chronological split 40/15.
Context = immediate neighbor class, not an assumed plaintext or language score.
Test whether shared columns improve beyond row-only distributions.
"""
import csv,re,collections,math,random,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
C="bcdfgjklmnprstvxz";pat=re.compile(r"^(dri|lar|fra|gal|fle|ca[gpb]|des|dib)(["+C+r"])[aeiou](s?)$")
def group(w):
    m=pat.fullmatch(w)
    if m:return m[1]
    if re.fullmatch(r"b[aeio]["+C+r"][oa ui]".replace(" ",""),w):return "date"
    if re.fullmatch(r"a["+C+r"]o",w):return "weekday"
    if re.fullmatch(r"(?:mi|er|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[a-z]{1,3}",w):return w[:2]
    if w in ("de","et","a","av","en","un","que","tu","pour","pr","sur"):return w
    if w in ("^","$"):return w
    return "other"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/v-corps.tsv").open(),delimiter="\t"))
    samples=[]
    for i,r in enumerate(rows):
        ws=["^"]+re.findall("[a-z]+",r["chiffre"].lower())+["$"]
        for j,w in enumerate(ws[1:-1],1):
            m=pat.fullmatch(w)
            if m:samples.append((i,r["image"],m[1],m[2],m[3],w,group(ws[j-1]),group(ws[j+1])))
    train=[x for x in samples if x[0]<40];test=[x for x in samples if x[0]>=40]
    def fit(data,side):
        allc=collections.Counter();rc=collections.defaultdict(collections.Counter);cc=collections.defaultdict(collections.Counter)
        for x in data:
            y=x[side];allc[y]+=1;rc[x[2]][y]+=1;cc[x[3]][y]+=1
        return allc,rc,cc
    out={}
    for side in (-2,-1):
        allc,rc,cc=fit(train,side);classes=set(allc)|{x[side] for x in test}
        def score(t,columns):
            s=[0.,0.,0.]
            for x in t:
                y=x[side];base=(allc[y]+1)/(sum(allc.values())+len(classes))
                row=(rc[x[2]][y]+8*base)/(sum(rc[x[2]].values())+8)
                col=(columns[x[3]][y]+8*base)/(sum(columns[x[3]].values())+8)
                vals=[(rc[x[2]][z]+8*(columns[x[3]][z]+8*(allc[z]+1)/(sum(allc.values())+len(classes)))/(sum(columns[x[3]].values())+8))/(sum(rc[x[2]].values())+8) for z in classes]
                both=(rc[x[2]][y]+8*col)/(sum(rc[x[2]].values())+8)
                for j,q in enumerate((base,row,both/sum(vals))):s[j]+=math.log(q)
            return [x/len(t) for x in s]
        actual=score(test,cc)
        rng=random.Random(1896);keys=sorted(cc);null=[]
        for _ in range(500):
            # Shuffle column labels by distinct type within each row, keeping row and context intact.
            by=collections.defaultdict(list)
            for x in train:by[x[2]].append(x)
            shuffled=[]
            for rr in by.values():
                cols=sorted({x[3] for x in rr});permuted=cols.copy();rng.shuffle(permuted)
                key=dict(zip(cols,permuted))
                shuffled.extend(x[:3]+(key[x[3]],)+x[4:] for x in rr)
            null.append(score(test,fit(shuffled,side)[2])[2])
        print("side",side,"train/test",len(train),len(test),"base,row,row+column",actual,"null mean",sum(null)/len(null),"p",sum(x>=actual[2] for x in null)/len(null))
        out[str(side)]=dict(scores=actual,null=null)
    plurals=[(x[1],x[5],x[-2:]) for x in samples if x[4]]
    print("S suffix",plurals)
    out["plural"]=plurals
    with Path(__file__).with_name("chatgpt_v_columns_type_null.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_v_calendar_joint.py

```
"""V: use early A weekday calibration to predict later dates and B relation.
Keep printed A/B anomalies intact; B date rule from published V proof.
"""
import csv,re,datetime,collections,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def main():
    rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/v-corps.tsv").open(),delimiter="\t"))
    a="bcdfgjk";c="bcdfgjklmnprstvxz";ori=datetime.date(1896,8,5);data=[]
    for r in rows:
        im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
        pub=datetime.date.fromisoformat(im[:8]);ws=re.findall(r"[a-z]+",r["chiffre"].lower())
        if not ws or not re.fullmatch("a["+a+"]o",ws[0]):continue
        w=ws[0];day=(a.index(w[1])+1)%7
        ds=[ori+datetime.timedelta(days=int(x)) for x in r["rangs_b"].split()]
        data.append(dict(image=im,code=w,week_day=day,pub_day=pub.weekday(),offset=(day-pub.weekday())%7,dates=[str(d) for d in ds],b_agrees=any(d.weekday()==day for d in ds)))
    for label,subset in [("early",[x for x in data if x["image"][:8]<="18960816"]),("later",[x for x in data if x["image"][:8]>"18960816"]),("late",[x for x in data if x["image"][:8]>="18960912"])]:
        withb=[x for x in subset if x["dates"]]
        print(label,"A pub",sum(x["offset"]==0 for x in subset),len(subset),"A any B",sum(x["b_agrees"] for x in withb),len(withb),"offsets",collections.Counter(x["offset"] for x in subset))
        print("exceptions",[x for x in subset if x["offset"]!=0])
    with Path(__file__).with_name("chatgpt_v_calendar_joint.json").open("x") as f:json.dump(data,f,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_lc15_review_overlay.py

```
"""Reproduce the independently reviewed LC15 transcription correction.
Overlay only: never modify primary transcription, table or confirmation status.
"""
import csv,json,hashlib,sys,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
sys.path.insert(0,str(ROOT/"07_Decouvertes"))
import verifier as v
def main():
    rows=[r for r in map(json.loads,(ROOT/"07_Decouvertes/preuves/lectures.jsonl").open()) if r["cle"]=="LC15"]
    im="1880/18800905-LC15.jpg"
    old=next(r for r in rows if r["image"]==im)
    assert old["chiffre"]=="6mh2m9609m smg93p5ys6m5s7mg g9 836."
    corrected="6mh2m9609m smg93p5sys6m5s7m g 9 836."
    assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im).read_bytes()).hexdigest()==old["sha256"]
    assert old["niveau"]=="partiel"
    t=v.mapping("LC15")
    literal=v.decode("LC15",corrected)
    assert "".join(t.get(c,"?") for c in re.sub("[^a-z0-9]","",corrected.lower())).endswith("tadmbmbrembientpar")
    out=[]
    # Rule candidates restricted to the observed entire fragments; not a new
    # deterministic cipher table. Enumerate *all* 6m5 occurrences as controls.
    for r in rows:
        raw=corrected if r["image"]==im else r["chiffre"]
        s=re.sub("[^a-z0-9]","",raw.lower())
        for m in re.finditer("6m5",s):
            i=m.start();suffix=s[i:]
            model=next((x for x in ("6m5s7mg9","6m5mg","6m5836") if suffix.startswith(x)),None)
            before="".join(t.get(c,"?") for c in s[max(0,i-10):i+15])
            candidate=None
            if model:
                z=s[:i+2]+s[i+2:i+3]+s[i+3:]
                p="".join("v" if j==i+2 else t.get(c,"?") for j,c in enumerate(z))
                candidate=p[max(0,i-10):i+15]
            out.append(dict(image=r["image"],offset=i,fragment=s[i:i+10],literal=before,candidate=candidate,model=model))
    print("old",old["clair_litteral"])
    print("reviewed literal",literal)
    print("occurrences",len(out),"candidate",sum(x["candidate"] is not None for x in out),"ads",len({x["image"] for x in out if x["candidate"]}))
    for x in out:print(x)
    with Path(__file__).with_name("chatgpt_lc15_review_overlay.json").open("x") as f:json.dump(dict(image=im,sha256=old["sha256"],old=old["chiffre"],corrected=corrected,literal=literal,status="partiel",contexts=out),f,ensure_ascii=False,indent=2)
if __name__=="__main__":main()
```

### experiments/chatgpt_lc15_review_overlay.json

```
{
  "image": "1880/18800905-LC15.jpg",
  "sha256": "84f28122a9e371707fa02ba44b6730f608f35de5acc960fdf2bed41fcf004ac4",
  "old": "6mh2m9609m smg93p5ys6m5s7mg g9 836.",
  "corrected": "6mh2m9609m smg93p5sys6m5s7m g 9 836.",
  "literal": "recletrste bentadmbmbrembie n t par.",
  "status": "partiel",
  "contexts": [
    {
      "image": "1879/18791007-LC15.jpg",
      "offset": 28,
      "fragment": "6m5370s7mg",
      "literal": "snaipuecriremaisbienremen",
      "candidate": null,
      "model": null
    },
    {
      "image": "1879/18791007-LC15.jpg",
      "offset": 38,
      "fragment": "6m5mgd8367",
      "literal": "remaisbienremenuparistado",
      "candidate": "remaisbienrevenuparistado",
      "model": "6m5mg"
    },
    {
      "image": "1879/18791021-LC15.jpg",
      "offset": 18,
      "fragment": "6m54y6m5mg",
      "literal": "adorqubonfremfmremenmilb",
      "candidate": null,
      "model": null
    },
    {
      "image": "1879/18791021-LC15.jpg",
      "offset": 23,
      "fragment": "6m5mgy72s",
      "literal": "ubonfremfmremenmilb",
      "candidate": "ubonfremfmrevenmilb",
      "model": "6m5mg"
    },
    {
      "image": "1880/18800905-LC15.jpg",
      "offset": 20,
      "fragment": "6m5s7mg983",
      "literal": "bentadmbmbrembientpar",
      "candidate": "bentadmbmbrevbientpar",
      "model": "6m5s7mg9"
    },
    {
      "image": "1880/18801010-LC15.jpg",
      "offset": 0,
      "fragment": "6m58365ssy",
      "literal": "remparmbbmalfsm",
      "candidate": "revparmbbmalfsm",
      "model": "6m5836"
    }
  ]
}
```

### experiments/book4_google/manifest.tsv

```
edition	page	lecteur	source_image	fichier	sha256
Beaujean-1878	10	https://books.google.fr/books?id=0r0pAAAAYAAJ&pg=PA10	https://books.google.fr/books/content?id=0r0pAAAAYAAJ&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U19GH1NsjA-SeuTa843_hd5Uqtqbg	Beaujean-1878-10.png	03c13cf2afcd7853d360ce2dd9dafe7f56bfbcc556bd2def828c28b21ad328ea
Beaujean-1878	74	https://books.google.fr/books?id=0r0pAAAAYAAJ&pg=PA74	https://books.google.fr/books/content?id=0r0pAAAAYAAJ&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U3SlRwMkJQ4F0b0DfTPLTVxV48WBw	Beaujean-1878-74.png	71bea032fc1074c78dae9d3acb74909cda15ec605c2ef8bcd55cc7794f169031
Beaujean-1878	137	https://books.google.fr/books?id=0r0pAAAAYAAJ&pg=PA137	https://books.google.fr/books/content?id=0r0pAAAAYAAJ&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U3xChNIpyJk0wnzzWby30TQ8AkaNQ	Beaujean-1878-137.png	45249d3fef40ff87b8e5c30ce4b616035cb1a274a18929eb4ef57be58b63eb83
Beaujean-1878	271	
Beaujean-1878	391	
Beaujean-1878	496	
Beaujean-1878	701	
Beaujean-1876	10	https://books.google.fr/books?id=RL0SAAAAYAAJ&pg=PA10	https://books.google.fr/books/content?id=RL0SAAAAYAAJ&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U2T7Z4Q972nJ8MccV7IsvY6EfIyGg	Beaujean-1876-10.png	923b55267be4d8b8b715b502701923e9a4378d1016436aa014c26ab1ef43e264
Beaujean-1876	137	https://books.google.fr/books?id=RL0SAAAAYAAJ&pg=PA137	https://books.google.fr/books/content?id=RL0SAAAAYAAJ&hl=fr&pg=PA137&img=1&zoom=3&sig=ACfU3U3qAu4J9Z6zHFN0d1Gfi4u-WtANVg	Beaujean-1876-137.png	c01f4003da20783b8a5a58ecc319faef8d2b94ae48eda4f43f1935b22f487d00
Beaujean-1876	496	https://books.google.fr/books?id=RL0SAAAAYAAJ&pg=PA496	https://books.google.fr/books/content?id=RL0SAAAAYAAJ&hl=fr&pg=PA496&img=1&zoom=3&sig=ACfU3U1e-jsA6POV252jKCzx_lHGQtGsOQ	Beaujean-1876-496.png	d2aaff100f43ffd582b635e02bef67df7d92efea494c6ce3e91bafa48c2fcd72
Beaujean-1876	701	https://books.google.fr/books?id=RL0SAAAAYAAJ&pg=PA701	https://books.google.fr/books/content?id=RL0SAAAAYAAJ&hl=fr&pg=PA701&img=1&zoom=3&sig=ACfU3U1BEfmupNmLLyVX6514Xobi0bEO4Q	Beaujean-1876-701.png	d4eb0be91728c349e061601feefb8e5a767f434a906a2f6b660f8fb840def922
```
