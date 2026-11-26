# Audit du corpus des annonces chiffrées du Figaro, 1875–1900

Contrôles effectués le **25 novembre 2026**, heure de Paris. Les sources publiques ont été comparées aux deux copies, dans `~/figaro` et `/sdcard/Download/Figaro`. Les archives et les fichiers initiaux sont conservés. Le travail a porté sur la collecte, le classement et les rapprochements documentaires.

## Résultat

- **Le recensement Müller est reproduit intégralement pour les images.** Les 4 054 références uniques des pages annuelles donnent exactement les mêmes 4 054 chemins que l’inventaire et les deux dossiers d’images. Le téléchargement indépendant des 4 054 JPEG a confirmé l’égalité des empreintes SHA-256 dans les trois copies. [Catalogue de Didier Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php)
- **Le recensement omet au moins une annonce documentée.** Le LILI du **12 janvier 1890**, à la fois reproduit et expliqué par Hervé Lehning, figure aussi dans l’OCR du fascicule BnF. Le filtre annuel Müller donne uniquement Bleuet à cette date. Le recadrage de la reproduction et sa provenance sont dans [les compléments au catalogue](audit/complements-au-catalogue/annonces.json). [Lehning, ARCSI, p. 1–2](https://www.arcsi.fr/doc/jeux_mathematiques_2020/Les_messages_chiffres_du_Figaro_en_1890.pdf) · [Le Figaro du 12 janvier, ARK BnF](https://gallica.bnf.fr/ark:/12148/bpt6k281003q)
- **1 253 annonces sont classées « non décryptées » par Müller**, dont 59 avec du texte clair publié et 1 194 sans texte clair publié. Le chiffre s’applique au catalogue public et à son filtre binaire. Les articles, commentaires, solutions proposées et annonces intrigantes empêchent d’en déduire un nombre absolu de cryptogrammes historiquement non résolus. [Catalogue et formulaire Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php)
- **Cinq dates sont corrigées dans les métadonnées de recherche grâce à l’OCR de la BnF.** Deux divergences restent ouvertes. Des éditions complètes de livres-codes restent à récupérer. Le détail des téléchargements et de leurs blocages figure plus bas. [Export OCR BnF–Europeana Newspapers](https://api.bnf.fr/fr/texte-des-documents-de-presse-du-projet-europeana-newspapers-xixe-xxe-siecles)

## Où trouver les fichiers

| Fichier ou dossier | Contenu |
|---|---|
| [annonces.csv](audit/donnees/annonces.csv) et [annonces.jsonl](audit/donnees/annonces.jsonl) | 4 054 fiches, avec statut Müller, date affichée, texte clair, commentaires, crédits, méthodes, tables, identifiants et système. JSONL conserve aussi les fragments HTML. |
| [dates-de-recherche.csv](audit/donnees/dates-de-recherche.csv) | Dates d’usage, dates affichées et état de vérification des divergences. La jointure se fait via la colonne `image`. |
| [complements-au-catalogue](audit/complements-au-catalogue/) | Annonce LILI documentée en dehors de l’inventaire Müller, avec reproduction et provenance. |
| [consultation](audit/consultation/) | 52 séries HTML, texte et JSON en UTF-8. Les HTML relient les annonces aux JPEG locaux. Les pages d’aide, de remarques, de statistiques et de systèmes y figurent aussi. |
| [sources/muller](audit/sources/muller/) | Réponses HTTP d’origine, index et fiches par année, identifiant et système. |
| [sources/bnf](audit/sources/bnf/) | Export intégral `le_figaro.zip` et extrait de 1875 à 1900, notices et documentation. L’extrait conserve le JSON original de chaque fascicule. |
| [sources/bibliographie](audit/sources/bibliographie/) | Études, traités, livres-codes, lexiques et corpus de langue téléchargés. |
| [donnees](audit/donnees/) | Inventaires et empreintes, résultats de comparaison, correspondances avec les fascicules, réponses des serveurs et échecs de téléchargement. |
| [outils](audit/outils/) | Scripts utilisés pour refaire la collecte et les contrôles. |

## Images, intégrité et lisibilité

Les 26 recherches annuelles sans restriction de statut ont été comparées aux 52 recherches annuelles filtrées. Chaque ligne retenue contient une date et une image. Le total affiché par la recherche, l’unicité des fichiers et l’égalité de l’union des filtres ont été vérifiés pour chaque année. Les listes de fichiers manquants et en trop sont vides dans [la comparaison d’inventaires](audit/donnees/ecarts-inventaires.json). Le fichier supplémentaire `1899/prix.jpg` de la [page éditoriale Remarques](https://www.apprendre-en-ligne.net/crypto/Figaro/remarques.html), récupéré avec la documentation, illustre le prix des annonces.

Pillow a reconnu et décodé entièrement les 4 054 JPEG, tous terminés par le marqueur de fin JPEG. Dimensions de **546 à 1 548 px** en largeur et de **43 à 623 px** en hauteur. Aucun fichier vide, aucune image uniforme, aucun doublon exact en octets ou en pixels RGB à dimensions égales. Le test de proximité sur les 8 215 431 paires, avec une empreinte différentielle horizontale et verticale de 128 bits et un seuil de 10 bits, n’a produit aucun candidat. Ce test a une sensibilité limitée aux recadrages et aux annonces republiées dans des numéros distincts. [Bilan des images](audit/donnees/bilan-images.json) · [Empreintes par image locale](audit/donnees/images-locales.jsonl) · [Empreintes téléchargées](audit/donnees/images-web.jsonl)

Les [planches visuelles](audit/controle-visuel/) couvrent les huit images les plus basses, les huit les moins contrastées et les sept divergences de date. Certaines sont sur une seule ligne et restent exploitables. Des caractères se touchent ou sont empâtés dans `1878/18780123-JEVA.jpg` et `1876/18761006-2S.jpg`. La lisibilité caractère par caractère reste à contrôler pour les autres images. Les fac-similés de pleine page seront particulièrement utiles ici.

## Solutions, commentaires, tables et encodage

Les **52 originaux HTML annuels**, ainsi que l’index, la page d’aide et la page des systèmes, sont identiques aux fichiers livrés par le site. Les 156 fichiers HTML, texte et JSON annuels des deux copies locales sont aussi identiques. Les colonnes date, image, solution/commentaire et table/méthode ont été comparées entre les requêtes avec et sans filtre pour chaque annonce. Le corpus initial contient donc les solutions, commentaires et tables alors consultables dans les fiches Müller. Il manquait le rattachement structuré par identifiant et par système, des pages documentaires et des solutions publiées ailleurs. [Comparaison des exports](audit/donnees/comparaison-exports.json) · [Catalogue Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php)

| Champ contrôlé | Décryptées selon Müller | Non décryptées selon Müller | Total |
|---|---:|---:|---:|
| Annonces | 2 801 | 1 253 | 4 054 |
| Texte clair substantiel dans le champ éditorial | 2 797 | 59 | 2 856 |
| Commentaire éditorial balisé extrait | 464 | 17 | 481 |
| Table ou instruction de déchiffrement | 2 782 | 46 | 2 828 |
| Table HTML rattachée à une annonce | 2 489 | 31 | 2 520 |

Les **109 systèmes** affichés dans [codes.php](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) ont été structurés. Leurs 109 recherches donnent 2 828 rattachements et reproduisent les nombres d’occurrences du répertoire en utilisant la valeur réelle de l’option du formulaire. Le système `10` est libellé « (pas d’ident) » dans ce formulaire. Les 423 recherches par identifiant ont rattaché 4 051 fiches. Le filtre `Pella d'occa` donne zéro résultat alors que les trois JPEG des 27 avril, 10 et 17 mai 1883 portent le suffixe `-pella`. La lecture des trois fac-similés confirme l’intitulé imprimé « Pella d’occa ». Le [correctif d’identifiants](audit/donnees/identifiants-rectifies.csv) restitue ce rattachement dans la copie de recherche. [Répertoire des systèmes](audit/donnees/systemes.json) · [Bilan du catalogue](audit/donnees/bilan-catalogue.json)

Les pages annuelles sont servies avec un en-tête ISO-8859-1 et contiennent des octets propres à Windows-1252. Le décodage explicite de ces octets restitue, entre autres, les apostrophes courbes, les tirets et la ligature « œ ». La génération de versions UTF-8 a modifié les **52 exports texte** et **44 exports JSON**. Les extraits HTML structurés gardent les soulignements, suppressions, italiques et cellules fusionnées. Les crochets éditoriaux et les conjectures ne sont pas régularisés. [Comparaison des exports](audit/donnees/comparaison-exports.json)

### Statut des annonces et incertitudes

Le catalogue par annonce reprend le filtre Müller et indique la présence de texte clair. Dans « non décryptées », les **59 textes publiés** sont regroupés comme lectures partielles ou passages clairs connus. Ils peuvent inclure du texte déjà imprimé en clair. **Sept** des 1 194 fiches sans texte clair contiennent quand même une méthode ou une table. Le filtre « décryptées » contient quatre fiches sans texte clair publié.

| Fiche | Contenu publié |
|---|---|
| `1875/18750527-B.jpg` | Aucun texte clair, commentaire ou tableau associé. |
| `1886/18861101-ArH.jpg` | Commentaire « Erratum du Figaro ». |
| `1887/18870424.jpg` | Commentaire signalant le procédé stéganographique. |
| `1888/18881101-01.jpg` | Table de substitution publiée et champ de texte clair vide. |

Les 2 797 lectures du filtre « décryptées » comprennent **519 textes** portant des marqueurs tels que des séquences de points d’interrogation, des segments entourés de points d’interrogation ou un crochet interrogatif. Ces marqueurs sont conservés. Ils signalent la nécessité d’une vérification ponctuelle, car une lecture avec une lettre douteuse et une proposition sur une grande partie du message ont des niveaux de confiance différents. Le cas musical du 28 février 1875 est un exemple concret où la fiche fournit une proposition avec des passages incertains. [Catalogue Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Article HistoCrypt 2024, § 4.2](https://doi.org/10.58009/aere-perennius0092)

L’index consulté directement indique 2 801 annonces décryptées et 109 systèmes. L’index remonté par le moteur de recherche indiquait 2 793 et 107. Les résultats annuels et la page des systèmes confirment l’état direct. En avril 2024, l’article donnait 2 314 décryptées sur 3 743 annonces, soit 1 429 restantes. Ces chiffres documentent des états différents du recensement. [Index Müller](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Dunin, Müller et Schmeh, HistoCrypt 2024, p. 69](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac)

## Comparaison aux fascicules BnF

L’index annuel Gallica a renvoyé HTTP 403 pour les 26 années. Les demandes directes sur la notice, le fac-similé, le service IIIF et l’ALTO d’un premier fascicule connu ont aussi renvoyé 403. La notice bibliographique, l’interface RetroNews et l’export OCR officiel ont répondu. L’export contient les dates, ARK, numéros, texte OCR et indice de confiance pour les fascicules livrés. **L’export contient 6 761 fascicules pour 9 496 jours calendaires. Il donne un fascicule de même date pour 2 839 des 4 054 annonces et manque pour 1 215 annonces réparties sur 951 dates**. Le calendrier et la jointure par date sont dans [fascicules-bnf.csv](audit/donnees/fascicules-bnf.csv) et [annonces-vers-bnf.csv](audit/donnees/annonces-vers-bnf.csv). Une jointure établit la présence d’un fascicule du même jour. La vérification d’une annonce précise repose sur le contenu du fac-similé ou des indices textuels concordants. [Notice BnF du Figaro](https://catalogue.bnf.fr/ark:/12148/cb34355551z) · [API Gallica Document](https://api.bnf.fr/fr/api-document-de-gallica) · [Export officiel BnF–Europeana](https://api.bnf.fr/fr/texte-des-documents-de-presse-du-projet-europeana-newspapers-xixe-xxe-siecles) · [RetroNews](https://www.retronews.fr/journaux/figaro)

La recherche de rubriques dans l’OCR s’appuie sur les titres successifs « Petite Correspondance », « Correspondances personnelles », « Correspondances particulières » et « Arrivées – Départs – Renseignements ». Une absence de rubrique dans l’OCR peut venir d’une mauvaise reconnaissance, d’une variation du titre ou d’une page absente. Le dépouillement visuel de tous les numéros et suppléments n’a pas pu être effectué. La couverture du répertoire d’origine est complète pour les images et ajouts identifiés, et la complétude historique du journal reste ouverte. [Historique des rubriques, HistoCrypt 2024, p. 68–69](https://doi.org/10.58009/aere-perennius0092)

### Les sept divergences de date

Dans cinq cas, la lecture du JPEG et les suites de mots, lettres ou chiffres dans l’OCR concordent avec la date encodée dans le fichier. Pour les deux autres cas, les deux dates candidates sont absentes de l’export OCR. Le [registre des preuves de date](audit/donnees/dates-divergentes.json) contient les extraits OCR et les liens de fascicule.

| Fichier | Date affichée sur le site | Date retenue dans le catalogue de recherche |
|---|---|---|
| `18850402-22.jpg` | 1885-02-22 | **1885-04-02**, [fascicule BnF](https://gallica.bnf.fr/ark:/12148/bpt6k279257j) |
| `18860624-52.jpg` | 1886-06-25 | À vérifier, le nom indique le 24 juin. |
| `18890210-MIG.jpg` | 1889-02-20 | À vérifier, le nom indique le 10 février. |
| `18910103-M.jpg` | 1891-02-03 | **1891-01-03**, [fascicule BnF](https://gallica.bnf.fr/ark:/12148/bpt6k281360k) |
| `18950110-Loute.jpg` | 1895-01-19 | **1895-01-10**, [fascicule BnF](https://gallica.bnf.fr/ark:/12148/bpt6k2831497) |
| `18970122-70-71.jpg` | 1897-11-22 | **1897-01-22**, [fascicule BnF](https://gallica.bnf.fr/ark:/12148/bpt6k2838994) |
| `19000625-2.jpg` | 1900-06-26 | **1900-06-25**, [fascicule BnF](https://gallica.bnf.fr/ark:/12148/bpt6k285182h) |

## Comparaison aux recherches publiées

- **Lehning, 1890.** Les annonces MH et LILI du 1ᵉʳ janvier ainsi que Bleuet du 12 janvier sont dans le catalogue avec des lectures publiées. Pour le LILI du 1ᵉʳ janvier, la fin est développée différemment selon les auteurs. Le LILI du 12 janvier est l’ajout documenté ci-dessus. Comparaison faite sur les deux reproductions de l’article et le texte OCR. [Lehning, ARCSI](https://www.arcsi.fr/doc/jeux_mathematiques_2020/Les_messages_chiffres_du_Figaro_en_1890.pdf) · [Fascicule du 1ᵉʳ janvier](https://gallica.bnf.fr/ark:/12148/bpt6k280992z) · [Fascicule du 12 janvier](https://gallica.bnf.fr/ark:/12148/bpt6k281003q)
- **HistoCrypt 2024, fig. 2, p. 69.** Les cinq annonces figurent dans les fichiers. Le DJA du 2 juillet 1880, sans solution dans la figure, a maintenant un texte clair publié. Les deux « 3 et 9 » gardent des solutions. LRG et FILS restent dans « non décryptées ». [Article et actes de Tartu](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac)
- **HistoCrypt 2024, fig. 3 et 6.** Les sept images individuelles correspondent à des JPEG locaux par comparaison des fac-similés. Dans la fig. 3, les légendes des exemples intermédiaires sont décalées. Le message musical est présent au **28 février 1875**, le texte commençant par « Tout acaro » au **27 juin 1896** et l’annonce « 4 Blanche » au **11 avril 1894**. Les trois concordances sont confirmées par l’OCR. L’annonce musicale est maintenant classée décryptée dans le catalogue avec une lecture proposée et des hésitations visibles. [HistoCrypt 2024, p. 70 et 73](https://doi.org/10.58009/aere-perennius0092) · [Fascicule musical](https://gallica.bnf.fr/ark:/12148/bpt6k275510b) · [Fascicule de 1896](https://gallica.bnf.fr/ark:/12148/bpt6k2836903) · [Fascicule de 1894](https://gallica.bnf.fr/ark:/12148/bpt6k282870r)
- **Séries MIG, BMA et LS.** Le forum conserve les observations sur MIG et BMA et les hypothèses sur la série V. Les recherches Müller donnent 123 MIG et 24 BMA. Les huit LS décrits comme non résolus dans l’article de 2024 ont chacun une solution publiée dans l’état actuel, rattachée au dictionnaire de N.-C. Louis. Certaines fiches laissent des groupes en suspens. Les méthodes, tableaux ou renvois publiés sont dans le catalogue structuré. [HistoCrypt 2024, § 5–6](https://doi.org/10.58009/aere-perennius0092) · [Discussion Bibm@th](https://www.bibmath.net/forums/viewtopic.php?pid=104082) · [Page Müller des systèmes](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

## Ressources ajoutées et références manquantes

| Ressource | État et intérêt |
|---|---|
| HistoCrypt 2024, étude Figaro | Article de huit pages et actes complets sauvegardés, avec contrôle des figures et des nombres historiques. [Tartu](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac) |
| Hervé Lehning et autres recherches sur le Figaro | PDF ARCSI, actes du CIJM, conférence ARCSI, billet de Didier Müller, fil Bibm@th et article Cipherbrain sauvegardés. [ARCSI](https://www.arcsi.fr/doc/jeux_mathematiques_2020/Les_messages_chiffres_du_Figaro_en_1890.pdf) · [CIJM](https://www.cijm.org/pdf/maths_express/2016_Maths_Societe_Express.pdf) · [Conférence ARCSI](https://www.arcsi.fr/doc/ARCSI-13es_rencontres_Lehning.pdf) · [Müller](https://www.apprendre-en-ligne.net/blog/index.php/2022/06/02/4292-les-petites-annonces-chiffrees-du-figaro) · [Cipherbrain](https://scienceblogs.de/klausis-krypto-kolumne/2022/06/12/eine-musikalische-zeitungsanzeige/) |
| Boucherville et Sudre | Dictionnaire du langage des nombres de 1889 en fac-similé et OCR, et *Langue musicale universelle* de 1866. Documents comparatifs pour les groupes numériques et le codage musical. [Boucherville](https://archive.org/details/cihm_00889) · [Sudre](https://www.ifost.org.au/~gregb/solresol/sudre-book.pdf) |
| Bazeries, Viaris, Kerckhoffs, Delastelle | Traités historiques disponibles localement. Delastelle 1893 et 1902 sont tous deux présents. [Bazeries](https://upload.wikimedia.org/wikipedia/commons/0/0b/Les_chiffres_secrets_d%C3%A9voil%C3%A9s%2C_%C3%89tienne_Bazeries%2C_1901.pdf) · [Viaris](https://www.apprendre-en-ligne.net/crypto/bibliotheque/PDF/De_la_cryptographie.pdf) · [Kerckhoffs](https://archive.org/details/lacryptographie00kercgoog) · [Delastelle 1893](https://archive.org/details/BR43743) · [Delastelle 1902](https://archive.org/details/8VSUP3207b) |
| Landais, Littré et ELTeC-fra | Le petit dictionnaire de Napoléon Landais existe en PDF et OCR. Deep Littré est livré en TEI compressé avec SHA-256 conforme à celui de l’éditeur. ELTeC-fra v1.0.1 est un corpus de romans de 1840–1920, à compléter par la presse pour le registre des petites annonces. [Landais](https://archive.org/details/bub_gb_nST0CrtfIkEC) · [Deep Littré](https://github.com/myersm0/deep-littre/releases/tag/v0.3.0) · [ELTeC-fra](https://github.com/COST-ELTeC/ELTeC-fra/tree/v1.0.1) |
| ELTeC-eng | La version 1.0.1 est conservée dans les deux copies. L’archive contient cent romans en XML-TEI, dont 87 au niveau 1 et 13 au niveau 0. Elle a servi à comparer des tournures anglaises abrégées dans les annonces chiffrées de la série 42. [Corpus ELTeC-eng](https://github.com/COST-ELTeC/ELTeC-eng) · [Publication ELTeC](https://github.com/COST-ELTeC/ELTeC) |
| Lettres anglaises, Project Gutenberg | Les deux tomes de la correspondance de Robert Browning et Elizabeth Barrett Browning et le recueil *An Englishwoman’s Love-Letters* sont conservés dans les deux copies. Les fichiers texte du miroir britannique de Project Gutenberg ont été contrôlés par titre, marques de début et de fin, et empreinte. Les métadonnées distinguent deux textes ISO-8859-1 et un texte UTF-8. [Browning, tome I](https://www.gutenberg.org/ebooks/16182) · [Tome II](https://www.gutenberg.org/ebooks/73891) · [An Englishwoman’s Love-Letters](https://www.gutenberg.org/ebooks/15941) |
| Alice Clay et DECODE | Le recueil britannique permet des comparaisons avec les annonces du *Times*. DECODE fournit un modèle de métadonnées et une collection comparée de chiffres historiques. L’article de présentation est sauvegardé. [Clay, Gutenberg](https://www.gutenberg.org/ebooks/54658) · [Projet DECRYPT](https://www.de-crypt.org/) · [Article DECODE](https://ep.liu.se/ecp/158/ecp19158.pdf) |
| Brunswik, 1869 | Référence prioritaire. Le répertoire Müller attribue 76 fiches à `Brunswik-300`. La notice et la référence de réédition sont sauvegardées. Le PDF de Gallica a répondu 403. [Fac-similé indiqué par Müller](https://gallica.bnf.fr/ark:/12148/bpt6k164245m.image) · [Hachette BnF](https://www.hachettebnf.fr/livre/dictionnaire-pour-la-correspondance-telegraphique-secrete-2e-ed-9782011929815/) |
| N.-C. Louis, 1871 | Référence pour les huit LS. Une archive rassemble les 115 images accessibles dans le lecteur Google Livres, dont les 114 folios énumérés et le feuillet supplémentaire PT9. Les dimensions, URLs et empreintes figurent dans le manifeste interne. Les entrées MES et la case vide p. 97, ligne 64, colonne 8 ont été contrôlées dans le fac-similé. [Édition Jouaust](https://books.google.fr/books?id=sdKXD3rwCTUC) · [Contrôles du dictionnaire](dechiffrements/preuves/louis-1871.md) |
| Sittler, éditions du XIXᵉ siècle | Les deux copies locales contiennent les 114 images de 1879 et les 130 images de 1889 énumérées par le lecteur Google Livres. Les archives `Sittler-1879-facsimiles.zip` et `Sittler-1889-facsimiles.zip` contiennent les images, leurs empreintes, les URL de chaque folio et un index OCR des cases. Les scans comprennent des couvertures et des folios répétés. Le relevé OCR reste à contrôler sur les pages. La BnF signale aussi une édition physique de 1896. [Sittler 1879](https://books.google.com/books/about/Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9.html?id=lFZ9RQuvWCMC) · [Sittler 1889](https://play.google.com/store/books/details/F_J_Sittler_Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9?id=EUVEmRN_BjMC) · [Notice BnF 1896](https://catalogue.bnf.fr/ark:/12148/cb31374854k) · [Étude de Jip Boer](https://dspace.ut.ee/server/api/core/bitstreams/244f000b-8bf0-4ec7-b23a-03a00bad8274/content) · [Archives diplomatiques](https://archivesdiplomatiques.diplomatie.gouv.fr/media/b53f1627-fa13-40c6-b6d6-a1a13859af7c.pdf) |
| Mamert Gallian, 1874 | Les deux copies contiennent les 288 images énumérées par le lecteur Google Livres. L’archive `Gallian-1874-facsimiles.zip` conserve les URL, les dimensions et les empreintes de chaque image. Le fichier local `Gallian-1874-index-ocr.tsv` associe 13 448 groupes à leur folio et à une définition OCR. Les essais documentent les entrées contrôlées sur les scans. [Édition numérisée](https://books.google.fr/books?id=d0kIDWY86PEC) · [Référence Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k9610980p) · [Index et essai Nᴱ](dechiffrements/preuves/gallian-ne.md) · [Comparaison avec V.](dechiffrements/preuves/v-corps.md#comparaison-avec-les-groupes-de-gallian) |
| Armand Coste, 1888 | HathiTrust a répondu 403. La notice et l’inventaire McVey sont conservés. [Coste, HathiTrust](https://babel.hathitrust.org/cgi/pt?id=nyp.33433019287253&seq=10) · [Inventaire McVey](https://jmcvey.net/cable/codescan_notes.htm) |
| Camille Lestienne, *Le Figaro*, 2025 | Page et texte public sauvegardés. La suite de l’article est réservée aux abonnés. [Page de l’article](https://www.lefigaro.fr/histoire/archives/a-1-franc-50-la-ligne-il-y-a-150-ans-la-naissance-des-petites-annonces-du-figaro-20250118) |
| Frantext | Documentation conservée. Le téléchargement des textes éligibles passe par l’accès Frantext et la sélection des œuvres du domaine public. [Conditions et documentation](https://blog.frantext.fr/informations-generales/) |

Le [rapport de validation](audit/donnees/validation.json) consigne les contrôles de format, les liens des deux copies et les empreintes des archives BnF. Les journaux `collecte-*.jsonl` indiquent pour chaque téléchargement l’URL, le statut HTTP, la taille et l’empreinte, ou le motif de l’échec. Les notices publiques et les OCR sont identifiés comme tels. Les fichiers historiques restent associés à leur bibliothèque ou à leur édition numérisée. [Conditions de Gallica](https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica)

## Détail annuel

| Année | Décryptées selon la source | Texte partiel publié | Sans texte clair publié dans le filtre non décrypté | Total |
|---:|---:|---:|---:|---:|
| 1875 | 35 | 1 | 15 | 51 |
| 1876 | 53 | 5 | 23 | 81 |
| 1877 | 67 | 1 | 28 | 96 |
| 1878 | 26 | 2 | 26 | 54 |
| 1879 | 88 | 1 | 86 | 175 |
| 1880 | 97 | 2 | 21 | 120 |
| 1881 | 143 | 3 | 35 | 181 |
| 1882 | 45 | 3 | 50 | 98 |
| 1883 | 29 | 0 | 52 | 81 |
| 1884 | 79 | 4 | 79 | 162 |
| 1885 | 63 | 2 | 47 | 112 |
| 1886 | 43 | 7 | 77 | 127 |
| 1887 | 23 | 0 | 78 | 101 |
| 1888 | 58 | 2 | 101 | 161 |
| 1889 | 133 | 1 | 114 | 248 |
| 1890 | 379 | 10 | 37 | 426 |
| 1891 | 138 | 1 | 19 | 158 |
| 1892 | 123 | 1 | 24 | 148 |
| 1893 | 193 | 2 | 73 | 268 |
| 1894 | 170 | 1 | 14 | 185 |
| 1895 | 66 | 1 | 19 | 86 |
| 1896 | 270 | 1 | 111 | 382 |
| 1897 | 220 | 0 | 15 | 235 |
| 1898 | 155 | 0 | 23 | 178 |
| 1899 | 55 | 4 | 21 | 80 |
| 1900 | 50 | 4 | 6 | 60 |
| **Total** | **2 801** | **59** | **1 194** | **4 054** |
