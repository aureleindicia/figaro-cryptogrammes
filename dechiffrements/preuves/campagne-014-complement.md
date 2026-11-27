# Campagne 014 — complément scientifique et documentaire
Date : 2026-11-27. Continuité du commit a771bef5bf16d68c124308e32de4cf6ca102fd31. Le rapport initial reste intact pour préserver son empreinte ; ce complément corrige explicitement ses lectures matérielles erronées. Aucune campagne 015. Aucun changement de catalogue.

## AIM-Landais — règle physique, contradictions et transfert
Sources : Landais 1860, pagination imprimée, 21 images haute résolution sous experiments/landais14_supp_pages (15 nouvelles pages distinctes par rapport aux 24 du lot initial, six nouvelles vues de pages déjà étudiées). Transcriptions manuelles sur fac-similés ; fichiers et empreintes au manifeste. Les 19 correspondances historiques, sept valeurs documentaires 013 et 13 répétitions préexistantes restent des acquis, pas des découvertes supplémentaires ; la présente passe ne constitue pas leur revalidation indépendante exhaustive.
Corrections qui remplacent celles du premier lot : 317.23 JE (entrée omise), 317.24 JEANNETTE ; 532a28 TE, 532a29 TÉ (TAUROCOLLE avait été introduit par erreur). Pas de décalage cryptographique. À 328a23 LETTRE, le début de colonne en gras LESQUELLES occupe un rang, bien qu'il continue LEQUEL de la colonne précédente ; en le supprimant on obtient LETTRÉ. Distinguer accents et formes grammaticales. Les autres corrections de fixed.py demeurent, notamment BIChette et les deux RÉPONDRE ; aucun retour aux dix décalages rejetés.
Deux règles comparées sur 30/31 décembre 1881 : autonomie lexicale stricte 10/12, début typographique en gras 11/12. Contrôle strict dans chatgpt_landais14_supp_strict.py/json, qui remplace le score accent-insensible du script exploratoire supplement.py : 7/9 et 8/9 coordonnées distinctes hors deux contrôles ; 0/20000 maxima nuls atteignant 8/9 (Monte-Carlo conditionnel 1/20001, ne mesure pas une probabilité globale de découverte). 184a18 DOUTEUSEMENT, 184a28 DOUZE : contre-exemple maintenu, pas de correction tacite du chiffre. 199.5 EMBRASSE est le nom imprimé, non une conjugaison démontrée. 177a4 DIMANCHE, 523.14 SUR, 282a8 HEURE : valeurs issues du comptage, reproduisent les lectures historiques.
Application aux cinq dates 27/06, 05/07, 07/07, 09/08, 04/10 1882 : 34/34 occurrences à séparateur explicite et 14/14 ensembles à séparateur absent contenant la lecture historique ; trois valeurs de contrôle 353.12,406a9,543a1 reprises du lot antérieur. Total 51 occurrences ; avec les 12 de décembre, 63 sur sept dates. Les scripts messages et messages_extended enregistrent les deux colonnes lorsque le séparateur manque, sans sélection grammaticale cachée. Exemples 102?22 CHAT / CHAUD, 317?23 JE / JOINT, 193?24 ÉCRIRE / ÉCUMER. 428a12 POSTE et 356a2 MIGNONNE : formes du livre, non accord flexionnel automatique. Le qualificatif unambiguous_new dans le JSON distingue les trois contrôles repris, pas des valeurs inédites.
Les lectures historiques étaient connues et les annonces sont liées à la même correspondance : séparation par date seulement, pas validation prospective indépendante, pas preuve d'un nouveau cryptosystème ni nouvelle annonce déchiffrée. Les lectures contextuelles des lots précédents ne sont pas promues. 19 historiques, sept documentaires et 13 répétitions non recomptées comme nouvelles.
Transfert : neuf coordonnées exactes (rangs et séparateurs explicites) sur 902 OCR d'annonces non résolues sans AIM dans le nom : 0 rapprochement, maximum 0 ; contrôle brut 1253 OCR : aucun positif AIM connu retrouvé, donc couverture/sensibilité insuffisante. 2000 simulations de rang, pages et séparateurs fixés, maxima 0 (1802) et 1 (198) ; p=1 pour maximum observé 0. Pas de preuve d'absence historique du système hors AIM. Ne répéter qu'avec transcription authentique de nouveaux témoins ou meilleure couverture OCR.

## Duckett — neuf contrôles matériels supplémentaires
La recherche Internet Archive 1832–1855 renvoie 86 notices, non 86 éditions indépendantes. Trois volumes réellement inspectés, pages 236–238 et pages de titre :
- bub_gb_Pg87AAAAcAAJ : première édition, tome X, Belin-Mandar, titre imprimé 1833 (métadonnées 1832). Numéro centré.
- bub_gb_8cAFAAAAQAAJ : seconde édition, tome VII, Comptoirs de la direction / Michel Lévy frères, titre imprimé 1854 (métadonnées 1853). Numéro extérieur.
- bub_gb_3r8FAAAAQAAJ : seconde édition, tome I, même éditeur, titre imprimé 1853 ; numéro extérieur.
Pour ces trois exemplaires, route /page/237/ correspond matériellement à la page imprimée 237. Les neuf quatrièmes lignes de la deuxième colonne sont transcrites et comparées à la phrase OCR « En amour, elle était idiote » : 0/9 concordance exacte, 0 inclusion normalisée ; 15 contrôles cumulés avec les six du lot initial, cinq volumes. Les pages 236/238 sont des contrôles d'erreur de page, non des témoins indépendants de cryptographie. Ne pas exclure les autres volumes, réimpressions, paraphrase ou plaisanterie. Les deux éditions à numérotation extérieure montrent p.237 à droite ; le volume 1833 à numéro centré ne décide pas du côté de reliure.
Tome II 1832 bub_gb_SyVCAAAAcAAJ : titre de notice seulement, routes de pages 404, non testé. La requête IA exacte Le Figaro / 1875 / texts donne zéro notice ; les holdings microfilm et bibliothèques signalés ne fournissent pas l'image recherchée. Le 30 mai 1875 no149 p7 n'a pas été authentifié ; sa phrase reste une donnée OCR. Aucun mécanisme sélectionné. Les exclusions sont locales, non générales.

## Swift — chronologie réellement documentée
Bibliographie de la France 1887, IA BibliographieDeLaFrance1887Part1 : fac-similé du no12 du 19 mars (n480 p165), notice 2663 n491 p176 : Hachette, nouvelle édition abrégée, VIII-269 p., 57 vignettes, 2fr25, Bibliothèque rose. Existence bibliographique avant 24 avril attestée, mais pas de lien avec Ducret ni avec la brochure pointée.
No30 du 23 juillet (n753 p437), notices 6680/6681 (n762 p446/n763 p447) : Gautier, Brobdignac/Lilliput, chacune 32 p., collection populaire à 10 centimes. Enregistrement postérieur au 24 avril ; la date exacte de mise en vente n'est pas prouvée. Leurs formats sont des candidats documentaires, pas des clés. OCR intégral et index conservés ; l'absence de Ducret dans les occurrences pertinentes n'exclut pas sa disponibilité antérieure. Les 4 vues Ducret du lot initial restent acquises. Aucune marque authentifiée, aucune extraction de lettres.

## Ar H — réemploi inter-format
Deux annonces de mars 1884, 51 combinaisons (26/25 lettres et décalages), sélection unique alphabet sans W, décalage 1 en chiffrement. Sur quatre annonces authentiques postérieures, fragments sélectionnés visuellement : 4/4 concordances avec les clairs historiques ; les autres combinaisons atteignent au plus 3/4. Exemples 02/01/1888 VOUS POUVIEZ ME LE DONNER ; 07/12/1888 JE T'AIME TE BISE ; 09/04/1889 PARIS ; 16/08/1890 T'EMBRASSE. Contrôle négatif sur texte abrégé clair 28/04/1889, déchiffrement global inapproprié. 15/04/1886 inédit non résolu : kf→je, deux caractères insuffisants. La clé 9A est déjà connue ; le réemploi après la déclaration de suppression de 1886 est documenté, contre-exemple à une interdiction permanente universelle. Pas de nouvelle clé, fragment confirmé, ni promotion. Huit fac-similés consultés sur cet axe. Sélection rétrospective, clairs historiques disponibles : pas de validation prospective cryptographique indépendante.

## Bilan et limites
Huit nouveaux scripts exécutés, huit JSON, 19 expériences/scripts cumulés en 014 (les scripts exploratoires et correctifs ne sont pas des validations indépendantes). 21 vues Landais (15 pages nouvelles), neuf pages Duckett et trois titres, cinq vues décisives de la Bibliographie de la France ; sources et paramètres au manifeste et JSON. 63 occurrences Landais sur sept dates ; 4 fragments Ar H historiques reproduits ; 0 nouvelle clé indépendante, 0 annonce nouvellement résolue, 295 confirmations conservées. Pas de relance de verifier_OK/catalogue_OK, entrées inchangées. Aucun worker relancé. V-EXTERNAL réservé à Codex, LC15-SEG/CROSS13 et DOC14 préservés.
La priorité résiduelle nécessite témoins indépendants non étiquetés, ou annonces originales nouvelles avec séparateurs et contrôle extérieur ; la règle Landais a un contre-exemple, n'est pas un déchiffreur universel. Duckett : rechercher fac-similé 30 mai et autres tomes pertinents par nouveaux canaux d'archives. Swift : chercher date Ducret par catalogues éditeur et exemplaire effectivement pointé. Ne pas interpréter une indisponibilité comme une réfutation. Clôture de cette extension expérimentale, non résolution du projet scientifique global.

## Annexe de reproductibilité
Sources binaires conservées dans le laboratoire ; empreintes, scripts et résultats ci-dessous. Les résultats anciens ne sont pas republiés.

### experiments/chatgpt_campagne14_complement_manifest.tsv

```text
sha256	bytes	path
86cfd7bdbb04c554cb421ebde5f1c7be8b1d9c0a3d380fbe7708c20e34418c42	8865	reports/chatgpt-campagne-014-complement.md
7583368ac842a0afccc01828d5481c4751417fe53c5aace255097da51c8e29e4	6623	experiments/chatgpt_landais14_supplement.py
a1001465f196748b71032a79a9730b3a7d4c38181461ed1682be7c20a148610d	17776	experiments/chatgpt_landais14_supplement.json
af83d6d1890355e8065d3b59ba41573d330f290732163de5a3d689d282e1d01e	2596	experiments/chatgpt_landais14_supp_strict.py
b852cf256c8ccef3f62c963f98339a874810df522732d9684ebdce1a50d547fc	4945	experiments/chatgpt_landais14_supp_strict.json
dc84097616d79cee4310b91aa400148d8088ae9c334650031180c56d14d853da	2749	experiments/chatgpt_landais14_transfer.py
66ccfba64def3a1d5bc481f7c72978c6cb8cc7cb9e695b728ca794e8ca6d3e13	1169	experiments/chatgpt_landais14_transfer.json
c5432d6f40ceddc85ad358cb504c2d91fc9afecbe073693cd24a5eb488e112cf	6286	experiments/chatgpt_landais14_messages.py
f07117113a4fb652c4631e5ca23dee367656249aec9ab79671e96c346fb13226	22689	experiments/chatgpt_landais14_messages.json
8548c4ec5601e2af3b7135f4ac57ae3b3a061451f8c368f3b8b7f7ff82466c12	4899	experiments/chatgpt_landais14_messages_extended.py
adf5feb1128bd1ab3c6ecb2893dd1b3f7427cee543375c9d24045c61799c42c1	7199	experiments/chatgpt_landais14_messages_extended.json
c9948e6271d5722410fca3d43070c0815bdb7bc21dba1c2f28674e71b7ece5ce	2999	experiments/chatgpt_arh14_mixed.py
e2d69f7d880e8b3dceddd723d3d6d5903c96518f49ae5b3992d0b53c653c84a8	12725	experiments/chatgpt_arh14_mixed.json
d492eb4afe3d269ae278b6743e3d5ed27b350d2997a10c4b2bd2cad2e53ea16b	2846	experiments/chatgpt_duckett14_supplement.py
9193e1704ce6d01f09cc0016093481d6aaa10e11f7efed3e8a71d89702a4bb2d	9459	experiments/chatgpt_duckett14_supplement.json
41728743a66e3814f6565d8f35d18f5ea762e01a4c1c75b53f17035660dcb417	2117	experiments/chatgpt_swift14_dating.py
5ea475b0d2e8148f8c7e5ea9a1c3ac1713f08beeb9069f11852ef820dfe60a6d	3661	experiments/chatgpt_swift14_dating.json
1da386f87727fdcc0301ce29c3dbc0bf9786e8f40fc89169cf516c63bf37da9a	873258	experiments/landais14_supp_pages/10.png
d3d12b0dd350a4371abf6f59c3d51cc82406e0835d52523cd605d119df422032	726393	experiments/landais14_supp_pages/104.png
907e163fc88f530b90182ee59e16ccf3f4080be31bdf93bb18f4b5c44e2a057b	723201	experiments/landais14_supp_pages/138.png
7c7cb576edf77ebf9ee68e684dcd44ec2749664e4442d5a0174ddedc510450ee	702281	experiments/landais14_supp_pages/156.png
e189afe7b0aaa37db335fa229b368f94497437de736533f016c3284771208df0	833955	experiments/landais14_supp_pages/166.png
2bc15c99773eda8ad6bc284d685e8d618b3afb266ac65c6387d0e81bd4e1500e	843652	experiments/landais14_supp_pages/177.png
51f8f9ffa79474ac2bac08607b4a6e3bef977b6cd172de793f8ca4d9d7927439	840467	experiments/landais14_supp_pages/184.png
f515a6feb897a72c749869426802ae91fbb0d0b4e6378f82d97e4cb62bd6a74f	728018	experiments/landais14_supp_pages/193.png
38369379d688f570b6c279c46a652a94604f47a17b8b165e6adc55273f184392	850595	experiments/landais14_supp_pages/199.png
ea4d49d60eebebeefc83974e9c2445d2c798d91a927522d734e0bbfd074a51cd	686378	experiments/landais14_supp_pages/230.png
6901e5b1692d8ed514221d05b235dfed9a6e94dd33e919225928068f98a58f58	840422	experiments/landais14_supp_pages/282.png
322150c84fd4c1bc3a6c9c5eece4b51ec2003f0df5fcff684d1fa09ad309e5e1	815646	experiments/landais14_supp_pages/317.png
0b65adc1ecd4d0a192ace1b84145b6f914676dcad324c33d7530ab364a8b05a2	803338	experiments/landais14_supp_pages/328.png
b550c560aaff103d7f46a375a1e4c619431a4ab9dd47143e8153cdf3e88aa7dc	714803	experiments/landais14_supp_pages/356.png
8758b478313e9e76abd351930914045fc2b7950195e46a9e0ac10367146a37b2	676329	experiments/landais14_supp_pages/359.png
ee6545e666ed30a74cbb4fd7e14f639d2c6af31a9e34b78f6223548b3768503d	704661	experiments/landais14_supp_pages/37.png
fe13d2167902e374051e84f20a5996675faaab7f7d1e786aa190f7cc5e0b2bb5	711247	experiments/landais14_supp_pages/428.png
01343df221fbce1760939ed18db72883baf43f9389062ec65986b58b32ff0a89	683865	experiments/landais14_supp_pages/491.png
6ba923fd7b4e9fffa0c0183db12696d8cea728eafd35234531395339b4566ba1	857932	experiments/landais14_supp_pages/523.png
6516b8d751b354ea9a5731543f2760849e4ffda1b61d9e29797a322370cd51aa	831633	experiments/landais14_supp_pages/532.png
2f2a802f3c3e6ea05034ff7b954786c829f702d90b9b9a173e16376fc086be7b	674935	experiments/landais14_supp_pages/540.png
50f8c9ef2b80054d4c7f7eb3ef0e7dce8377b866d7c1da757853ec28b0af80ab	164854	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.metadata.json
442912d6453c01571df697493805a83fc9ec173cc76eb0b0616500e444e113e4	120573	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n10.title-test.jpg
dd92181dbffe24c88118ec372ffe6d81bb4de4fb4bf30b4f97ae8a3fa380e857	14104	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n10.title-test.preview.jpg
0d85242f9154c841500aa6f9133fee828dc7a134aa9d325d4838e4b4e9122694	157657	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n12.title-test.jpg
671f5a928c29cf2778fa7e6c82e472b8929fd0f4a00dd1388c16d930a7384ba7	22570	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n12.title-test.preview.jpg
84f9a92080fe8205a264757620ca17feb1a23eb894c281956c6fbc8e88f8eca4	302834	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n14.title-test.jpg
b1c56f466cb64ff09afcfe2a1cabe235110a276690c1209044c19101fc32fd14	61843	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n14.title-test.preview.jpg
bd9b2a499c79c2189bceb4b4a1f001f1b7acf314622357dbbc33d1eca04971b2	1619426	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n8.title-test.jpg
0f18f1b432bc79132e61ece44ddbc7917a88c461eea4a45388f78e58640dd8b8	238135	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n8.title-test.preview.jpg
7ea74e41bff4473f3ea8bfb7d1a73ab5bd22b1063975a0d2551792041aec3c6d	1525026	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p236.jpg
0552bade6cdb89bd673a4324614d26d0d56f5fe436fba9d44f25cfb29fc70eb3	207078	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p236.top.jpg
e743ef2988d9bf708efbc0e16b2f215ed8c991eeb63a19068d240209a6204a6b	1686415	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p237.jpg
0c208cb4877485dc651358a62dee54aaa7976d19e090ad32b3b45fd4af61c2c1	221142	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p237.top.jpg
a7c450bdf9fbea8019adcb6b44118e06ffa805195b29f7ae77b100e27e143db0	1578557	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p238.jpg
f98e68644871772ccf803279e0e80e190515f8c8860da39c3eedca2a95f4b97d	226354	experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p238.top.jpg
1dbb71f599e72f858ccde8753ddb17d8e175d92a06e7e1fb62d0a1462701bb38	162412	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.metadata.json
dc6cc1aa5f9cd4ccbb690e6a6307a9d38c448934022c873bed27f3674d405fe4	290902	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.n8.title-test.jpg
7064b7d5e274c6b51b79e8cec89a40e7e71b3b82647798fc837f414407f26d6a	52674	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.n8.title-test.preview.jpg
a2a74e50891656d1c0af73a5f158fbebdb1596e684c0c88c4096090d0739ea75	1305498	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p236.jpg
0f1315f5d60150fbbad3f95f393e579858151473bade5f0f7f9b81017c4350bb	214962	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p236.top.jpg
b7d2be6f88638bd796c6f48de3fc54e2f1d2640bbe287dee6a34b87bd0cd966d	1291194	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p237.jpg
642b3689bdaf6d5ff0cd158f0d1878861011c182f330c6aa0be222f4ab2c1c15	204188	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p237.top.jpg
36d5002c3723e79a1d8da26bb3bcaea20bbdcc03ea33bdc01e28a94b39a53b0d	1278090	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p238.jpg
094a7a732a5813584e5593c2457b90532d83208c943ee3056e7840eea52ec81e	194059	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p238.top.jpg
4efe2689da5413c10b40902901c4927da565ded0857945e7227ffe56437a32c0	272657	experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.scandata.xml
0eeeda662f896091b4c37f4d5d7e06b15861ba7367e37631260771bb0a8d4655	103141	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.metadata.json
fe26ed837ce3dd3a81747dd2ac9cb53e5022e7b33ffcbe0d738d68c6788c92eb	165292	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.n4.title-test.jpg
379fa037ee003c15e4ed2b6e453e15df9234e5c956a707e0a24248feae7d84e2	47979	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.n4.title-test.preview.jpg
0a985ed734aa82bef2c1fd249de7571d22797f0a203919b9eb43ff45c5f6dd6e	526793	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p236.jpg
55e59ee56df06aa3bb1b7413e1e3ce08c0b9598b2ba659f36e0bbdb04cef4287	153403	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p236.top.jpg
ee2fd12d0718e6c5490380e5ec0a7e3bb66093321a2ffe9957c8c9a1692f750c	590008	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p237.jpg
f9a1558a5d6db92c66fce15abc02fd9d60c2e7aa33143a002fdd2ab8c0db478c	178763	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p237.top.jpg
6236e829f8d62b96135927cd56f132bb9c7a85329e2af818f30d2bbbdb13f5a9	549123	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p238.jpg
59ba8340a94dd1d634a80966a9706a66fb9521e26a24a288d05442faccf8da53	168612	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p238.top.jpg
4e56002d7af7867e55e831b83b4d54edc886d63ea3467b8bce183ec2fcc05bf1	170105	experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.scandata.xml
c6601948971354875c9e53ff177e688dd9733192fd88c2e7db7f7e856a501098	95268	experiments/duckett14_supp/bub_gb_SyVCAAAAcAAJ.metadata.json
19afb2c733f4e62a79238f825c2ac745b699c192a13ac8d0450733dc657b1768	153623	experiments/duckett14_supp/bub_gb_SyVCAAAAcAAJ.scandata.xml
4d5a04af0d59131c58de0a570f46ea9e4582cc1bab97a40cb33c820e745bbc67	369	experiments/duckett14_supp/figaro-ia-search.json
6137e038f1d1220a0338d1bc217e6607b4d39f0cf12e219ef34b7dc0c7971228	19484	experiments/duckett14_supp/ia-search.json
3e79d4a13366f222c3a147a6c765333d544fe2754439c64167707d416064dcc5	8722	experiments/swift14_supp/BibliographieDeLaFrance1887Part1.metadata.json
b01f6f588c5190c8962f6c8d256352938094dcf50cc9eb42fd14cd63eebc1727	2253929	experiments/swift14_supp/biblio1887.n480.jpg
34040172add908d4fc5de1d303f9963df2a6543a56538b5963312d77543404da	518198	experiments/swift14_supp/biblio1887.n480.preview.jpg
fd6f3d928ea874b6324cd274831a3c37d933804ac68bf94bec46163ac4d256cc	2753356	experiments/swift14_supp/biblio1887.n484.jpg
916166fad54786714d1d0d2f3a2d9ac8e2b360bffbbdce23c8f9406a550bdcc0	632795	experiments/swift14_supp/biblio1887.n484.preview.jpg
2dda3099359135ccff69213cd36b0be2ff2381911d4e9c74cb4e2f5846c6fc8f	2567188	experiments/swift14_supp/biblio1887.n490.jpg
cded980c1cdc46cd03007b2408ac1d42b19e1d517bec6b8ee0d873287b7f537f	609149	experiments/swift14_supp/biblio1887.n490.preview.jpg
81db8432ef1a304bee2ff4f269ead34de3e37ba46a54e70b1553bf4dc873d840	2957746	experiments/swift14_supp/biblio1887.n491.jpg
2798ff9335ba6194d25676b51c569b6aa0c6b5e6153ccf82010e64763601d0c3	411563	experiments/swift14_supp/biblio1887.n491.preview.jpg
aa08984da3d86ed2fc2dc9d4fc8a49f12e02b88279a949a5e3ec7d52800aff61	2775932	experiments/swift14_supp/biblio1887.n492.jpg
fb65d7321aa21a1428168ee8971b1b74acbc097326f8e22a2cd42d9f1ac7371b	634706	experiments/swift14_supp/biblio1887.n492.preview.jpg
c9eae0e2d2ad519d1417a7b9afc10c50420e6df32e36897bb9e2f22d01f30236	2375612	experiments/swift14_supp/biblio1887.n496.jpg
7038e96e984d0a236d086cb744d04c722b95c35f42fa993bc7cee001e19f3dc4	537484	experiments/swift14_supp/biblio1887.n496.preview.jpg
d1400c237b3007d8e6707bafd35735cd72007510616e4b6166bc475ed404b9df	2369314	experiments/swift14_supp/biblio1887.n753.jpg
5d733baedda4f1994585a542d3cf64113bf368807d9698f43ad744b63da91af5	527252	experiments/swift14_supp/biblio1887.n753.preview.jpg
ab1a70724589e3cbea6e779652ae6851be7f26be3f9406434b6a6c227fd96338	3045760	experiments/swift14_supp/biblio1887.n754.jpg
f00a4ef236d05c92fb3b440cda5e2b2463b40f326c9f4c124dbf71c7531a64a5	664514	experiments/swift14_supp/biblio1887.n754.preview.jpg
6411de9642b10d53b31f2dd8b232e6864e0845b1e8ac6a1271eb5aa81e423063	3033765	experiments/swift14_supp/biblio1887.n760.jpg
25a0861bb87580b47e46befa12c4961aef9325f7b595c2d3cbfbf2073209c193	664654	experiments/swift14_supp/biblio1887.n760.preview.jpg
27e0a790d671ba358728ba99301169815613b005d0393646d40ccbd64a64c74a	2984657	experiments/swift14_supp/biblio1887.n762.jpg
8bb9212afd8e8e3b2e469483e6910d922df6c9df52c15633f66528632037e5e8	656863	experiments/swift14_supp/biblio1887.n762.preview.jpg
ccf27e61dab4c6b3c64739625444910e2105764fb332b0d00d8e94430fc87479	2900735	experiments/swift14_supp/biblio1887.n763.jpg
7e77dee59e934756185259a0406f25eeedbdd93fe7576ef2f5ca1ba8f7b5f508	640001	experiments/swift14_supp/biblio1887.n763.preview.jpg
8d7a90db471d51e4e623ab2a1d0c7fb654e9c3f5e0d9ede23456451ac786cebf	3158228	experiments/swift14_supp/biblio1887.n771.jpg
22ada5aa751759ea27759cbafc536daf1af223b6232bfe16c290b65e60efe8e4	704418	experiments/swift14_supp/biblio1887.n771.preview.jpg
e33c1f01792184463670bedfdf2e05759d10318209868994a04937d75254f041	347135	experiments/swift14_supp/biblio1887.scandata.xml
f5c6ffafd6cd4f4c71a2b391eccfce4733d1a8ff16aa93125994e26586dedac3	7707477	experiments/swift14_supp/biblio1887.txt
1cb9c8afbee45621f9de406cbc770041f8c5262a969e2427d2252d8493541802	660	experiments/swift14_supp/bibliographie-search.json
9d124dcd4fabca6f62dee943b340192cc7064c06560f61591a5dd4cfec437ea8	14949	experiments/swift14_supp/hocr_pageindex.json.gz
d84410c2e93ca06fc089b764c0d6a5628e30eed6ab4b02aea28b7acd6fda2933	2914456	experiments/swift14_supp/hocr_searchtext.txt.gz
a4b333df86e0040dda5eee1a874518ad910b0391c598a8a6dc7e6e9589aa159a	194134	experiments/swift14_supp/page_numbers.json
```

### experiments/chatgpt_landais14_supplement.py

```python
"""Fixed physical lookup on two earlier AIM witnesses (retrospective holdout).
No fit to plaintext. Two rules differ only on a bold headword continuation.
Reference labels previously published, hence not blind; same correspondent.
Null samples column ranks independently per distinct coordinate, preserving
repetitions; maximum across two rules corrects that comparison only.
"""
import json,hashlib,unicodedata,re,random,collections
from pathlib import Path
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'
P=R/'07_Decouvertes'
base=json.loads((E/'chatgpt_landais14_fixed.json').read_text())
cols={k:list(v) for k,v in base['columns'].items()}
cols['317.'].insert(cols['317.'].index('Jeannette'),'Je')
cols['532a'].remove('Taurocolle')
cols['532a'][cols['532a'].index('Tautochrome')]='Tautochrone'
cols['199.']='Embrancher|Embraquer|Embrasement|Embraser|Embrasse|Embrassade|Embrassement|Embrasser|Embrasseur|Embrassure|Embrasure|Embrenner|Embrèvement|Embrever|Embrigader|Embrocation|Embrocher|Embrouillement|Embrouiller|Embruiné|Embrumé|Embruncher|Embrunir|Embryon|Embûche|Embu|Embuscade|Embusquer|Émender|Émeraude|Émergent|Émeri|Émérillon'.split('|')
cols['328a']='Lesquelles|Lérot|Les|Lèse|Léser|Lésine|Lésiner|Lésinerie|Lésineur|Lésion|Lessivage|Lessive|Lessiver|Lest|Lestage|Leste|Lestement|Lester|Lesteur|Léthargie|Léthargique|Léthifère|Lettre|Lettré|Lettrine|Leucée|Leucome|Leucorrhée|Leude'.split('|')
cols['166.']='Départir|Dépasser|Dépavage|Dépaver|Dépayser|Dépècement|Dépecer|Dépeceur|Dépêche|Dépêcher|Dépeçoir|Dépeindre|Dépenaillé|Dépenaillement|Dépendamment|Dépendance|Dépendant|Dépendre|Dépens|Dépense|Dépenser|Dépensier|Déperdition|Dépérir|Dépérissement|Dépêtrer|Dépeuplement|Dépeupler|Dépiécer|Dépilatif|Dépilation|Dépilatoire|Dépiler|Dépiquage|Dépiquer'.split('|')
cols['10.']='Admonition|Adné|Adolescence|Adolescent|Adonien|Adonis|Adoniser|Adonner|Adoptable|Adoptant|Adopter|Adoptif|Adoption|Adorable|Adorateur|Adoratif|Adoration|Adorer|Ados|Adosser|Adouber|Adouci|Adoucir|Adoucissage|Adoucissant|Adoucissement|Adoucisseur|Adoué|Ad patres|Adragant|Ad rem|Adresse|Adresser|Adroit|Adroitement|Adulaire|Adulateur|Adulation'.split('|')
cols['523.']='Supposer|Supposition|Suppositoire|Suppôt|Suppression|Supprimer|Suppuratif|Suppuration|Suppurer|Supputation|Supputer|Suprématie|Suprême|Sur|Sur (adj)|Sûr|Surabondamment|Surabondance|Surabondant|Surabonder|Suracheter|Suraigu|Surajouter|Sural|Suraller|Surandouiller|Surannation|Suranné|Suranner|Sur-arbitre'.split('|')
cols['177a']='Diligent|Diligenter|Diluvien|Dimanche|Dîme|Dimension|Dîmer|Dimètre|Dîmeur|Diminuer|Diminutif|Diminution|Dimissoire|Dimissorial|Dinanderie|Dinandier|Dinatoire|Dinde|Dindon|Dindonneau|Dindonnier|Dinée|Dîner ou Dîné|Dîner (v)|Dînette|Dîneur|Diocésain|Diocèse|Dioecie'.split('|')
cols['184a']='Doucin|Doucine|Doucir|Doué|Douelle|Douer|Douille|Douillet|Douillette|Douillettement|Douillon|Douleur|Douloir|Douloureusement|Douloureux|Doute|Douter|Douteusement|Douteux|Douvain|Douve|Douvée|Douvelle|Doux|Doux (adv)|Douzain|Douzaine|Douze|Douzième|Douzièmement|Doxologie|Doyen|Doyenne'.split('|')
cols['282a']='Hétérophylle|Hétéroptère|Hétéroscien|Hetman|Hêtre|Heu|Heur|Heure|Heureusement|Heureux|Heurt|Heurtement|Heurtequin|Heurter|Heurtoir|Heuse|Hexaèdre|Hexagone|Hexagynie|Hexagynique|Hexaméron|Hexamètre|Hexandrie|Hexandrique|Hexapétale|Hexaphylle'.split('|')
# Only prefixes available for 575a and 400.; treat these as fixed controls,
# exclude from null calibration rather than pretending full columns.
cols['575a']='Vouge|Vouloir (v)|Vouloir (n)|Vous'.split('|')
def norm(v):return ''.join(c for c in unicodedata.normalize('NFKD',v.lower()) if not unicodedata.combining(c)).split(' (')[0]
def split(k):
 m=re.fullmatch(r'(\d+[.a])(\d+)',k);return m[1],int(m[2])
def lookup(k,rule):
 c,i=split(k);v=cols[c]
 if c=='328a' and rule=='autonomous':v=v[1:]
 return v[i-1] if i<=len(v) else None
# The scan of 31 December prints 184A18, not 28; preserve.
ads={'18811230':[('317.23','je'),('575a4','vous'),('199.5','embrasse'),('400.10','partout')],
'18811231':[('328a23','lettre'),('166.9','dépêche'),('10.18','adorer'),('523.14','sur'),('575a4','vous'),('177a4','dimanche'),('184a18','douze'),('282a8','heure')]}
# Reference labels normalized to dictionary form only where explicitly recorded.
rules=['autonomous','bold_continuation']
rows={r:[dict(date=d,coord=k,expected=v,observed=lookup(k,r),match=norm(lookup(k,r))==norm(v)) for d,pairs in ads.items() for k,v in pairs] for r in rules}
keys={k:v for pairs in ads.values() for k,v in pairs if split(k)[0] not in ('575a','400.')}
# Conditional rank null on transcribed full columns, use distinct coordinates.
rng=random.Random(141881);n=10000
obs=max(sum(norm(lookup(k,r))==norm(v) for k,v in keys.items()) for r in rules)
hits=0
for _ in range(n):
 draw={k:rng.randrange(len(cols[split(k)[0]])) for k in keys}
 score=[]
 for r in rules:
  sc=0
  for k,v in keys.items():
   c,_=split(k);vs=cols[c];i=draw[k]
   if r=='autonomous' and c=='328a':i=i% (len(vs)-1)+1
   sc+=norm(vs[i])==norm(v)
  score.append(sc)
 hits+=max(score)>=obs
prior=base['checks']
targets={k:{r:lookup(k,r) for r in rules} for k in ('317.23','317.24','532a28','532a29','328a23','328a22','184a18','184a28','199.5')}
paths=[E/'landais14_supp_pages'/f'{n}.png' for n in (10,166,177,184,199,282,317,328,523,532)]+[R/'01_Cryptogrammes/1881'/f'{d}-AIM.jpg' for d in ads]+[E/'chatgpt_landais14_fixed.json',R/'Audit/donnees/annonces.jsonl']
out={'columns':cols,'rows':rows,'targets':targets,'prior_controls':prior,'null':{'seed':141881,'trials':n,'distinct_coordinates':len(keys),'max_observed':obs,'exceedances':hits,'conditional_p':(hits+1)/(n+1),'limitations':'Retrospective labels and selected documents; not a global discovery p-value. Partial columns excluded; no independence across correspondent.'},'limitations':'Two additional documents, not blind independent correspondence. Embrasse is a noun in dictionary, homographic contextual verb. 184a18 mismatch retained. No catalogue promotion. Bold continuation Lesquelles belongs to Lequel at bottom left, but counted by typographic model.' ,'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
with (E/'chatgpt_landais14_supplement.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print('targets',targets);print('scores',{r:sum(x['match'] for x in rows[r]) for r in rules},'of',len(rows[rules[0]]));print('null',out['null']);print('mismatches',{r:[x for x in rows[r] if not x['match']] for r in rules})
```

### experiments/chatgpt_landais14_supp_strict.py

```python
"""Accent-sensitive comparison, conditional random-rank test; repairs
accent folding and incomplete columns in the exploratory supplement.
The same random uniform draw maps into each candidate rule's column;
the max statistic controls the two compared rules. Not blind."""
import json,re,random,unicodedata,hashlib
from pathlib import Path
E=Path(__file__).resolve().parent
src=E/'chatgpt_landais14_supplement.json'
old=json.loads(src.read_text())
cols=old['columns']
# Full left column 317 from the high-resolution printed page.
cols['317.']='Jasminé|Jaspe|Jasper|Jaspure|Jatte|Jattée|Jauge|Jaugeage|Jauger|Jaugeur|Jaunâtre|Jaune|Jaunir|Jaunissant|Jaunisse|Javart|Javeau|Javeler|Javeleur|Javeline|Javelle|Javelot|Je|Jeannette|Jécoraire|Jectigation|Jectisses|Jéhovah|Jéjunum|Jérémiade|Jésuite|Jésuitique|Jésuitisme|Jésus|Jet|Jeté'.split('|')
# Normalization preserves accent distinctions; explicit dictionary lemmas
# for verb/noun contextual inflections are recorded in prior result.
def norm(s):return unicodedata.normalize('NFC',s.lower()).split(' (')[0]
def col(k,r):
 c,i=re.fullmatch(r'(\d+[.a])(\d+)',k).groups()
 v=cols[c]
 return (v[1:] if c=='328a' and r=='autonomous' else v),int(i)
rules=['autonomous','bold_continuation']
rows={}
for r in rules:
 rows[r]=[]
 for z in old['rows'][r]:
  v,i=col(z['coord'],r); observed=v[i-1]
  rows[r].append({**z,'observed':observed,'match':norm(observed)==norm(z['expected'])})
keys={z['coord']:z['expected'] for z in rows[rules[0]] if not z['coord'].startswith(('400.','575a'))}
obs={r:sum(z['match'] for z in rows[r] if z['coord'] in keys) for r in rules}
N=20000;rng=random.Random(141882);exceed=0
for _ in range(N):
 u={k:rng.random() for k in keys}
 scores=[]
 for r in rules:
  scores.append(sum(norm(col(k,r)[0][int(u[k]*len(col(k,r)[0]))])==norm(v) for k,v in keys.items()))
 exceed+=max(scores)>=max(obs.values())
out={'rows':rows,'full_317_left':cols['317.'],'observed_distinct_noncontrol':obs,'null':{'seed':141882,'trials':N,'exceedances':exceed,'max_stat_p':(1+exceed)/(N+1),'conditional_only':True},'sha256':{str(src):hashlib.sha256(src.read_bytes()).hexdigest()},'limits':'Retrospective selection, same correspondent; null conditioned on inspected columns, not a prospective or global discovery significance. Embrasse is a noun. No new confirmed plaintext.'}
with (E/'chatgpt_landais14_supp_strict.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print({r:sum(z['match'] for z in rows[r]) for r in rules},'of 12')
print({r:[z for z in rows[r] if not z['match']] for r in rules})
print(out['null'],obs)
```

### experiments/chatgpt_landais14_transfer.py

```python
"""New-coordinate transfer outside AIM: exact groups, not language scoring.
Family-wise max over documents, empirical rank-permutation null conditional
on page, separator, distinct ranks and OCR coverage. No reopening old families."""
import json,re,random,collections,hashlib
from pathlib import Path
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'
a=R/'Audit/donnees/annonces.jsonl';o=P/'ocr.jsonl';l=P/'preuves/lectures.jsonl'
meta={x['image']:x for x in map(json.loads,a.open())}
ocr={x['image']:x['ocr'] for x in map(json.loads,o.open())}
confirmed={x['image'] for x in map(json.loads,l.open()) if x['niveau']=='confirme'}
unresolved={k for k,x in meta.items() if not x['texte_clair'] and k not in confirmed and k in ocr}
# Newly inspected coordinates not the 19 reused in campaign 013.
target={'317.23','199.5','328a23','166.9','10.18','523.14','177a4','282a8','532a28'}
# Preserve explicit separators; OCR missing separators are not silently restored.
pat=re.compile(r'(?<!\d)([1-9]\d{0,2})\s*([aA.])\s*(\d{1,2})(?!\d)')
def groups(s):
 return {f'{int(p)}{t.lower()}{int(r)}' for p,t,r in pat.findall(s) if int(p)<=590 and 1<=int(r)<=40}
docs={k:groups(ocr[k]) for k in sorted(unresolved) if 'aim' not in k.lower()}
all_docs={k:groups(s) for k,s in ocr.items()}
def score(t):
 return max((len(t&v) for v in docs.values()),default=0)
observed=score(target)
matches=[{'image':k,'groups':sorted(target&v),'all_groups':sorted(v)} for k,v in docs.items() if len(target&v)>=2]
# Fixed two-group filter, require one a separator for candidate promotion.
qualified=[x for x in matches if any('a' in t for t in x['groups'])]
# Page/rank-conditioned null: randomized rank, same page and separator.
rng=random.Random(141883);n=2000;hist=collections.Counter()
for _ in range(n):
 t={re.sub(r'\d+$',str(rng.randint(1,40)),k) for k in sorted(target)}
 hist[score(t)]+=1
out={'target':sorted(target),'reference_unresolved_ocr':len(unresolved),'non_aim_documents':len(docs),'all_ocr_documents':len(all_docs),'max_overlap':observed,'matches_at_least_two':matches,'qualified':qualified,'aim_positive_controls':[{'image':k,'groups':sorted(target&v)} for k,v in all_docs.items() if 'aim' in k.lower() and target&v],'null':{'seed':141883,'trials':n,'max_overlap_histogram':dict(hist),'p':(1+sum(v for k,v in hist.items() if k>=observed))/(1+n),'limit':'Rank 1..40 as common approximate support; retrospective and conditional, not a global discovery p-value.'},'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (a,o,l,E/'chatgpt_landais14_supplement.json')}}
with (E/'chatgpt_landais14_transfer.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print({k:v for k,v in out.items() if k!='sha256'})
```

### experiments/chatgpt_landais14_messages.py

```python
"""Generate dictionary readings of three held-out-in-this-pass messages.
December rule fixed first. Historical clear labels were previously seen:
this is retrospective document reproduction, not blind decipherment.
Keep both sides for missing separators and never select by language score."""
import json,re,hashlib,unicodedata
from pathlib import Path
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'
s=E/'chatgpt_landais14_supplement.json';q=E/'chatgpt_landais14_supp_strict.json'
cols=json.loads(s.read_text())['columns']
cols['317.']=json.loads(q.read_text())['full_317_left']
# For this lookup, prefixes through the greatest relevant coordinate suffice.
cols.update({k:v.split('|') for k,v in {
'61a':'Bien-fonds|Bienheureux|Biennal|Bienséamment|Bienséance|Bienséant|Bien-tenu|Bientôt|Bienveillance|Bienveillant|Bienvenu|Bienvenue|Bigal|Bière (cercueil)|Bière (boisson)|Biez|Biffer|Biffure|Bifide|Bifolié|Biforme|Bifteck|Bifurcation|Bifurqué|Bifurquer',
'317a':'Jetée|Jeter|Jeton|Jeu|Jeudi|Jeun|Jeune|Jeûne|Jeunement|Jeûner|Jeunesse|Jeunet|Jeûneur|Joaillerie|Joaillier|Jobard|Jockey|Jocko|Jocrisse|Joie|Joignant|Joindre|Joint',
'10a':'Aduler|Adulte|Adultération|Adultère|Adultérer|Adultérin|Aduste|Adustion|Advenir|Adventice|Adventif|Adverbe|Adverbial|Adverbialement|Adverbialité|Adversaire|Adversatif|Adverse',
'349.':'Maternel|Maternellement|Maternité|Mathématicien|Mathématique (n)|Mathématique (adj)|Mathématiquement|Matière|Matin (chien)|Matin (jour)',
'349a':'Maturation|Mature|Maturité|Matutinal|Maudire|Maudisson|Maudit|Maugréer|Maupiteux|Maure',
'66.':'Boiteux|Boîtier|Bol ou Bolus|Bolaire|Bolero|Bolet|Bolide|Bollandiste|Bombardon|Bombance|Bombarde|Bombardement|Bombarder|Bombardier|Bombasin|Bombe|Bombé|Bomber|Bon (adj)|Bon (interj)',
'575a':'Vouge|Vouloir (v)|Vouloir (n)|Vous|Voussoir|Voussure|Voûte|Voûté|Voûter|Voûture|Voyage',
'119a':'Compagnie|Compagnon|Compagnonnage|Comparable|Comparaison|Comparaître|Comparant|Comparatif|Comparativement|Comparer|Comparoir|Comparse|Compartiment|Compartiteur|Comparution|Compas|Compassé|Compassement|Compasser|Compassion|Compatibilité|Compatible|Compatir',
'98.':'Chabraque|Chacal|Chacart|Chachacha|Chaconne|Chacun|Chaféronnée|Chafouin|Chagrin (affliction)|Chagrin (cuir)|Chagrin (adj)',
'98a':'Châle|Chalet (Alpes)|Chalet (maison)|Chaleur|Chaleureusement|Chaleureux|Chalier|Chalit|Chalon|Chaloupe|Chalumeau',
'450a':'Quittance|Quittancer|Quitte|Quittement|Quitter',
'204a':'Endosseur|Endroit|Enduire|Enduit|Endurant|Endurcir|Endurcissement|Endurer|Énergie|Énergique|Énergiquement|Énergumène|Énervation|Énerver|Enfaîteau|Enfaîtement|Enfaîter|Enfance|Enfant',
'462.':'Rectum|Reçu',
'173.':'Détumescence|Deuil|Deutéronome|Deutéropathie|Deuve|Deux',
'397a':'Parasitisme|Parasol|Parasitaire|Paratitles|Paratonnerre|Paravent|Parbleu|Parc|Parcage|Parcellaire|Parcelle|Parceller|Parce que|Parchemin|Parcheminerie|Parcheminier|Parcimonie|Parcimonieux|Parcourir|Parcours|Pardessus|Pardon',
'462a':'Redescendre|Redevable|Redevance|Redevancier|Redevenir|Redevoir|Rédhibition|Rédhibitoire|Rédiger|Rédimer|Redingote|Redire|Rediseur|Redite|Redondance|Redondant|Redonder|Redonner|Redorer|Redormir|Redoublement|Redoubler|Redoutable|Redoute|Redouter',
'302a':'Indiscernable|Indisciplinable|Indiscipline|Indiscipliné|Indiscret|Indiscrètement|Indiscrétion',
'50a':'Bajoque|Bairam|Baisemain|Baisement|Baiser (nom)|Baiser (verbe)',
'102.':'Chasse|Châsse|Chassé|Chasse-avant|Chasse-cousins|Chasselas|Chasse-marée|Chasse-mouches|Chasse-mulet|Chasse-pointes|Chasser|Chasseresse|Chasseur|Chassie|Chassieux|Châssis|Chaste|Chastement|Chasteté|Chasuble|Chasublier|Chat',
'102a':'Châtellenie|Chat-huant|Chatiable|Châtier|Chatière|Châtiment|Chatoiement|Chaton (chat)|Chaton (bague)|Chatouillement|Chatouiller|Chatouilleux|Chatoyant|Chatoyer|Châtrer|Chatte|Chattée|Chattemite|Chatter|Chatterie|Chaud (adj)|Chaud (adv)'
}.items()})
ads={'18820705':'61?15 61?25 317?23 10?18 328a23 317a5 349?10','18820707':'66.20 575a11 61?25 119a23 98?11 450a5 204a19','18821004':'462.2 173.6 166.9 397a22 400.17 471a32 462.a25 302a7 532a28 10.18 50a6 102?22'}
def lookup(k):
 m=re.fullmatch(r'(\d+)([.a?]|\.a)(\d+)',k)
 p,t,r=m.groups();r=int(r);t=t.replace('.a','a')
 def get(c):
  v=cols.get(p+c,[]);return v[r-1] if r<=len(v) else None
 return {c:get(c) for c in ('.','a')} if t=='?' else get(t)
out={d:[{'coord':k,'reading':lookup(k)} for k in text.split()] for d,text in ads.items()}
# Reference lemmas (from published catalogue, no claim of novelty).
ref={'18820705':'bichette|bien-aimé|je|adorer|lettre|jeudi|matin','18820707':'bon|voyage|bien-aimé|compatir|chagrin|quitter|enfant','18821004':'reçu|deux|dépêche|pardon|pas|répondre|redouter|indiscrétion|te|adorer|baiser|chaud'}
def norm(s):return unicodedata.normalize('NFC',s.lower()).split(' (')[0]
counts={'unambiguous_total':0,'unambiguous_match':0,'ambiguous_total':0,'ambiguous_contains_reference':0}
for d,rows in out.items():
 for z,v in zip(rows,ref[d].split('|'),strict=True):
  z['reference_lemma']=v;x=z['reading']
  if isinstance(x,dict):
   counts['ambiguous_total']+=1;match=any(y and norm(y)==v for y in x.values());counts['ambiguous_contains_reference']+=match
  else:
   counts['unambiguous_total']+=1;match=bool(x and norm(x)==v);counts['unambiguous_match']+=match
  z['matches_reference']=match
paths=[s,q]+[R/'01_Cryptogrammes/1882'/f'{d}-AIM.jpg' for d in ads]
for p in sorted({int(re.match(r'\d+',k)[0]) for t in ads.values() for k in t.split()}):
 f=E/'landais14_supp_pages'/f'{p}.png'
 if not f.exists():f=E/'landais14_pages'/f'{p}.png'
 paths.append(f)
result={'rules':'Count bold beginnings, including Lesquelles, excluding nonbold continuation. Keep both columns where separator missing. No contextual choice.','columns':cols,'ads':out,'counts':counts,'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'limits':'Retrospective reproduction of already published plaintext, same correspondent; ambiguous coordinates not solved, no new confirmed decryptions.'}
with (E/'chatgpt_landais14_messages.json').open('x') as f:json.dump(result,f,indent=2,ensure_ascii=False)
print(counts)
for d,rows in out.items():print(d,[(z['coord'],z['reading'],z['matches_reference']) for z in rows])
```

### experiments/chatgpt_landais14_messages_extended.py

```python
"""Generate two further AIM messages under the same fixed typographic rule.
No fitted offsets, no contextual choice of missing separators. Preserve
homographic nouns (Poste, Mignonne) rather than silently conjugating them."""
import json,re,hashlib,unicodedata
from pathlib import Path
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro'
src=E/'chatgpt_landais14_messages.json'
old=json.loads(src.read_text());cols=old['columns']
cols.update({k:v.split('|') for k,v in {
'428a':'Possesseur|Possessif|Possession|Possessoire|Possibilité|Possible|Postal|Postcommunion|Postdate|Postdater|Postdiluvien|Poste',
'37a':'Arrivage|Arrivée',
'156a':'Décheveler|Déchevêtrer|Déchiffrable|Déchiffrement|Déchiffrer',
'230.':'Fâcher|Fâcherie|Fâcheusement|Fâcheux|Facial|Facies|Facile|Facilement|Facilité|Faciliter|Façon|Faconde|Façonné|Façonner|Façonnier|Fac-simile|Factage|Facteur|Factice|Factieux|Faction|Factionnaire|Factorage|Factorerie|Factotum|Factum|Facture',
'138.':'Coudre|Coudrer|Coudrette|Coudrier|Couenne|Couenneux|Couet|Couette|Couguar|Coulage|Coulammment|Coulant (n)|Coulant (adj)|Coulé|Coulée|Couler|Coulette|Couleur',
'540a':'Titubation|Tituber|Titulaire|Tmèse|Toast|Toaster|Toc|Tocan|Tocane|Tocsin|Toddi|Toge|Tohu-bohu|Toi',
'491a':'Sanglier|Sanglon|Sanglot|Sangloter|Sangsue|Sanguification|Sanguifier|Sanguin|Sanguinaire|Sanguine|Sanguinolent|Sanguisorbe|Sanhédrin|Sanicle|Sanie|Sanieux|Sanitaire|Sans|Sans-cœur|Sans-culotte|Sanscrit|Sansonnet|Sans-peau|Sans-souci',
'359a':'Modérateur|Modération|Modéré|Modérément|Modérer|Moderne|Moderner|Modeste|Modestement|Modestie|Modicité|Modificatif|Modification|Modifier|Modillon|Modique|Modiquement|Modiste|Modulation|Module|Moduler|Moelle|Moelleusement|Moelleux|Moellon|Moellonnier|Mœurs|Mofette|Mogilalisme|Moi',
'193.':'Écoutillon|Écouvillon|Écouvillonner|Ecphractique|Ecpiésme|Écraigne|Écran|Écrancher|Écrasant|Écraser|Écrémage|Écrémer|Écrémoire|Écrénage|Écréner|Écrénoir|Écrêter|Écrevisse|Écrier (s\')|Écrier|Écrieur|Écrille|Écrin|Écrire',
'193a':'Écrouir|Écrouissement|Écroulement|Écrouler|Écroûter|Écru|Écrues|Ecsarcome|Ecthymose|Ectopocyste|Ectropion|Ectylotique|Ectype|Écu|Écubier|Écueil|Écuelle|Écuellée|Écuisser|Éculer|Éculan|Écumant|Écume|Écumer',
'356a':'Mignon|Mignonne',
'104.':'Chêneau|Chènevière|Chènevis|Chènevotte|Chènevotter|Chenil|Chenille|Chenillette|Chénopodée|Chenu|Cheptel|Cheptelier|Cher',
'104a':'Chevaler|Chevaleresque|Chevalerie|Chevalet|Chevalier|Chevalière|Chevaline|Chevance|Chevauchée|Chevauchement|Chevaucher|Chevau-légers|Chevêche'
}.items()})
# Previously documented controls only, not treated as fresh lookup.
prior={'353.12':'Merci','406a9':'Penser','543a1':'Toujours'}
def lookup(k):
 if k in prior:return prior[k]
 p,t,i=re.fullmatch(r'(\d+)([.a?])(\d+)',k).groups();i=int(i)
 def get(c):
  v=cols.get(p+c,[]);return v[i-1] if i<=len(v) else None
 return {c:get(c) for c in ('.','a')} if t=='?' else get(t)
ads={'18820627':'328a23 428a12 61.24 37a2 353.12 61.25 156a5 230.27 138.18 317?23 406a9 540a14 543a1',
'18820809':'575a11 491a24 462?2 328a23 359a30 193?24 317a5 356a2 104?13 317?23 575a4 10?18'}
ref={'18820627':'lettre|poste|bien|arrivée|merci|bien-aimé|déchiffrer|facture|couleur|je|penser|toi|toujours',
'18820809':'voyage|sans-souci|reçu|lettre|moi|écrire|jeudi|mignonne|cher|je|vous|adorer'}
def norm(s):return unicodedata.normalize('NFC',s.lower()).split(' (')[0]
counts={'unambiguous_new':0,'unambiguous_new_match':0,'prior_contextual':0,'ambiguous':0,'ambiguous_contains_reference':0}
out={}
for d,s in ads.items():
 out[d]=[]
 for k,v in zip(s.split(),ref[d].split('|'),strict=True):
  x=lookup(k);match=(any(z and norm(z)==v for z in x.values()) if isinstance(x,dict) else bool(x and norm(x)==v))
  if k in prior:counts['prior_contextual']+=1
  elif isinstance(x,dict):counts['ambiguous']+=1;counts['ambiguous_contains_reference']+=match
  else:counts['unambiguous_new']+=1;counts['unambiguous_new_match']+=match
  out[d].append({'coordinate':k,'reading':x,'reference_lemma':v,'match':match,'prior_documentary':k in prior})
paths=[src]+[E/'landais14_supp_pages'/f'{n}.png' for n in (428,37,156,230,138,540,491,359,193,356,104)]+[R/'01_Cryptogrammes/1882'/f'{d}-AIM.jpg' for d in ads]
result={'ads':out,'counts':counts,'new_prefixes':{k:v for k,v in cols.items() if k not in old['columns']},'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'limits':'Retrospective reproduction of historical clear labels. Post(e) noun and Mignonne noun require grammatical interpretation; 3 prior values are not new observations. No new confirmed decryptions.'}
with (E/'chatgpt_landais14_messages_extended.json').open('x') as f:json.dump(result,f,indent=2,ensure_ascii=False)
print(counts)
for d,rows in out.items():print(d,[(z['coordinate'],z['reading'],z['match']) for z in rows])
```

### experiments/chatgpt_arh14_mixed.py

```python
"""Cross-format reuse of an already catalogued Caesar family.
Calibrate on 1884, test later physically read fragments without re-fitting.
The dates and signatures are independent documents, not independent
correspondents or unseen historical plaintext. This tests a permanent ban
claim and alphabet choice, not a new secret key."""
import re,hashlib,unicodedata,json
from pathlib import Path
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro'
alphabets={'latin26':'abcdefghijklmnopqrstuvwxyz','no_w25':'abcdefghijklmnopqrstuvxyz'}
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c) and c.isalnum())
def dec(s,alphabet,shift):return ''.join(alphabet[(alphabet.index(c)-shift)%len(alphabet)] if c in alphabet else c for c in s.lower())
train=[('18840303','xpvt sfnfuusf bv 17 nbst xjtjuf','vous remettre au 17 mars visite'),('18840308','u fncsbttf 1000 gpjt qpvs df pvj cfoj u bepsf','t embrasse 1000 fois pour ce oui béni t adore')]
held=[('18880102','xpvt qpvxjfa nf mf epoofs','vous pouviez me le donner'),('18881207','kf u bjnf uf cjt f','je t aime te bise'),('18890409','qbsjt','paris'),('18900816','u fncsbttf','t embrasse')]
# 7 December print 'cjt f' contiguous; normalization ignores whitespace.
def score(rows,al,sh):return sum(norm(dec(s,al,sh))==norm(t) for d,s,t in rows)
models=[{'alphabet':k,'shift':i,'train_matches':score(train,a,i)} for k,a in alphabets.items() for i in range(len(a))]
best=[x for x in models if x['train_matches']==len(train)]
out={}
for x in best:
 a=alphabets[x['alphabet']];sh=x['shift']
 out[x['alphabet']+':'+str(sh)]=[{'date':d,'cipher':s,'decoded':dec(s,a,sh),'reference':t,'match':norm(dec(s,a,sh))==norm(t)} for d,s,t in held]
# Compare every nonselected alphabet/shift against whole test set.
null=[{**x,'hold_matches':score(held,alphabets[x['alphabet']],x['shift'])} for x in models if x not in best]
negative={'date':'18890428','plain_print':'ec m p r bourse ou pourrai t voir','shift1_no_w':dec('ec m p r bourse ou pourrai t voir',alphabets['no_w25'],1)}
uncertain={'date':'18860415','printed_segment':'kf','decoded':dec('kf',alphabets['no_w25'],1),'status':'two letters insufficient; no new decryption'}
paths=[R/'01_Cryptogrammes'/d[:4]/f'{d}-ArH.jpg' for d in [x[0] for x in train+held]+['18890428','18860415']]
result={'train':train,'models':models,'selected':best,'test':out,'other_models':null,'negative':negative,'unresolved':uncertain,'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'limits':'Known catalogue family 9A. Segments selected by visible mixed format and known historical clear, no blind discovery; supports actual later reuse and contradicts a permanent universal ban. No new key or confirmed ad.'}
with (E/'chatgpt_arh14_mixed.json').open('x') as f:json.dump(result,f,indent=2,ensure_ascii=False)
print('selected',best,'held',out,'max alternative',max(x['hold_matches'] for x in null))
print('negative',negative,'unresolved',uncertain)
```

### experiments/chatgpt_duckett14_supplement.py

```python
"""Audit manually read top-of-page lines against the reported OCR phrase.
No OCR/facsimile equivalence is assumed. The page titles are physical, not catalogue dates."""
import json, hashlib, unicodedata, re
from pathlib import Path
from PIL import Image
D=Path('experiments/duckett14_supp')
def artifact(p):
    p=Path(p); out={'file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
    if p.suffix=='.jpg':
        with Image.open(p) as im: out['pixels']=list(im.size)
    return out
def norm(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',s.lower()))
target="En amour, elle était idiote"
volumes=[
('bub_gb_Pg87AAAAcAAJ',1833,'X',4,'Belin-Mandar','center',[
'la condition de faire prêcher l’Évangile','mites de leurs territoires respectifs. Ces','sulaires consistaient particulièrement']),
('bub_gb_8cAFAAAAQAAJ',1854,'VII',8,'Comptoirs de la direction et Michel Lévy frères','outer',[
'fréquemment les eaux pour se répandre en grande abondance','se sentir trop à l’étroit dans l’étude enfumée de son père,','et qui malheureusement trouva de l’écho jusqu’au sein de']),
('bub_gb_3r8FAAAAQAAJ',1853,'I',14,'Comptoirs de la direction et Michel Lévy frères','outer',[
"statue de Pallas, l’en arracha par les cheveux, et se livra","donna les plus grands soins à l’administration de ses États.","de la ville et son état de presque entière destruction, a dé-"])]
rows=[]
for id,year,tome,leaf,ed,position,lines in volumes:
    title=D/f'{id}.n{leaf}.title-test.jpg'
    metadata=json.loads((D/f'{id}.metadata.json').read_text())['metadata']
    for p,line in zip((236,237,238),lines):
        im=D/f'{id}.p{p}.jpg'
        rows.append(dict(identifier=id,printed_year=year,volume=tome,publisher=ed,metadata_year=metadata.get('date'),page=p,number_position=position,title=artifact(title),source=artifact(im),url=f'https://archive.org/download/{id}/page/{p}/mode/1up',right_column_line_4=line,exact=norm(line)==norm(target),contains=norm(target) in norm(line)))
out={'target_ocr_unverified':target,'comparisons':rows,'exact_matches':sum(r['exact'] for r in rows),'contains_matches':sum(r['contains'] for r in rows),'failed_volume':{'id':'bub_gb_SyVCAAAAcAAJ','reason':'page/236,237,238 unavailable (HTTP 404); no comparison'},'figaro_ia_query':artifact(D/'figaro-ia-search.json'),'limits':'Manual transcription of fourth printed body line, not arbitrary line resegmentation. No access to original May 30 response. Adjacent pages are error controls, not independent messages. No exclusion beyond inspected lines and no proof of a joke.'}
assert len(rows)==9 and not out['exact_matches']
Path('experiments/chatgpt_duckett14_supplement.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f"{len(rows)} lines; {out['exact_matches']} exact matches; 3 title pages inspected.")
```

### experiments/chatgpt_swift14_dating.py

```python
"""Record bibliographic registration dates from inspected issue covers and pages."""
import hashlib,json,re
from pathlib import Path
from PIL import Image
D=Path('experiments/swift14_supp')
def image(n):
    p=D/f'biblio1887.n{n}.jpg'
    with Image.open(p) as im: size=list(im.size)
    return {'leaf':n,'file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pixels':size,'url':f'https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n{n}/mode/1up'}
ocr=D/'biblio1887.txt'
text=ocr.read_text(errors='replace')
out={'advertisement_date':'1887-04-24','entries':[
{'date':'1887-03-19','issue':12,'page':176,'number':2663,'publisher':'Hachette et Cie','title':'Voyages de Gulliver à Lilliput, à Brobdingnag et au pays des Houyhnhnms','description':'Nouvelle édition, in-18 jésus, VIII-269 p., 57 vignettes, 2 fr. 25, Bibliothèque rose illustrée','cover':image(480),'entry':image(491)},
{'date':'1887-07-23','issue':30,'page':446,'number':6680,'publisher':'Gautier','title':'Voyage de Gulliver à Brobdignac','description':'In-8, 32 p., Nouvelle bibliothèque populaire à 10 cent.','cover':image(753),'entry':image(762)},
{'date':'1887-07-23','issue':30,'page':447,'number':6681,'publisher':'Gautier','title':'Voyage de Gulliver à Lilliput','description':'In-8, 32 p., Nouvelle bibliothèque populaire à 10 cent.','cover':image(753),'entry':image(763)}],
'ocr_sha256':hashlib.sha256(ocr.read_bytes()).hexdigest(),'ocr_ducret_context':[text[max(0,m.start()-80):m.end()+80] for m in re.finditer(r'\bDucret\b',text,re.I)],'limits':'Registration dates, not exact first sale dates. Hachette is not demonstrated to be Ducret. Gautier registrations after advertisement do not establish nonexistence before registration. No annotated specimen, no extraction of dotted letters. OCR non-hit cannot exclude Ducret.'}
assert out['entries'][0]['date']<out['advertisement_date']<out['entries'][1]['date']
Path('experiments/chatgpt_swift14_dating.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('3 entries, 1 attestation before advertisement, 2 registrations after; no key.')
```

### experiments/chatgpt_landais14_supplement.json

```json
{
  "columns": {
    "61.": [
      "Bibliomancie",
      "Bibliomane",
      "Bibliomanie",
      "Bibliophile",
      "Bibliothécaire",
      "Bibliothèque",
      "Biblique",
      "Bibracté",
      "Bibus",
      "Bicéphale",
      "Biceps",
      "Biche",
      "Bicheries",
      "Bichet",
      "Bichette",
      "Bichon",
      "Bichonner",
      "Bicoque",
      "Bicornu",
      "Bicuspidé",
      "Bidet",
      "Bidon",
      "Bief",
      "Bien",
      "Bien-aimé",
      "Bien-dire",
      "Bien-disant",
      "Bien-être",
      "Bienfaisance",
      "Bienfaisant",
      "Bienfait",
      "Bienfaiteur"
    ],
    "532a": [
      "Taupe-grillon",
      "Taupier",
      "Taupière",
      "Taupin",
      "Taupinée ou Taupinière",
      "Taure",
      "Taureador",
      "Taureau",
      "Taurobole",
      "Tauromachie",
      "Tautochrone",
      "Tautochronisme",
      "Tautogramme",
      "Tautologie",
      "Tautologique",
      "Taux",
      "Tavaïolle",
      "Taveler",
      "Tavelure",
      "Taverne",
      "Tavernier",
      "Taxateur",
      "Taxation",
      "Taxe",
      "Taxer",
      "Taxidermie",
      "Taxis",
      "Te",
      "Té",
      "Technique",
      "Technologie",
      "Technologique"
    ],
    "471a": [
      "Répercuter",
      "Reperdre",
      "Repère",
      "Répertoire",
      "Repeser",
      "Répétailler",
      "Répéter",
      "Répétiteur",
      "Répétition",
      "Repêtrer",
      "Repeuplement",
      "Repeupler",
      "Repic",
      "Repiquage",
      "Repiquer",
      "Répit",
      "Replacer",
      "Replanter",
      "Replâtrage",
      "Replâtrer",
      "Replet",
      "Réplétion",
      "Repli",
      "Replier",
      "Réplique",
      "Répliquer",
      "Replonger",
      "Repolir",
      "Repolon",
      "Répondant",
      "Répondre (vn.)",
      "Répondre (va. n.)"
    ],
    "46.": [
      "Avarice",
      "Avaricieux",
      "Avarie (dommage)",
      "Avarie (dommage par avarie)",
      "A-vau-l'eau",
      "Ave ou Ave Maria",
      "Avec",
      "Aveindre"
    ],
    "400.": [
      "Particulièrement",
      "Partie",
      "Partiel",
      "Partiellement",
      "Partir",
      "Partisan",
      "Partitif",
      "Partition",
      "Partiner",
      "Partout",
      "Parturition",
      "Parulie",
      "Parure",
      "Parvenir",
      "Parvenu",
      "Parvis",
      "Pas (nom)",
      "Pas (adv.)"
    ],
    "317.": [
      "Jasminé",
      "Jaspe",
      "Jasper",
      "Jaspure",
      "Jatte",
      "Jattée",
      "Jauge",
      "Jaugeage",
      "Jauger",
      "Jaugeur",
      "Jaunâtre",
      "Jaune",
      "Jaunir",
      "Jaunissement",
      "Jaunisse",
      "Javart",
      "Javeau",
      "Javeler",
      "Javeleur",
      "Javeline",
      "Javelle",
      "Javelot",
      "Je",
      "Jeannette"
    ],
    "317a": [
      "Jetée",
      "Jeter",
      "Jeton",
      "Jeu",
      "Jeudi"
    ],
    "199.": [
      "Embrancher",
      "Embraquer",
      "Embrasement",
      "Embraser",
      "Embrasse",
      "Embrassade",
      "Embrassement",
      "Embrasser",
      "Embrasseur",
      "Embrassure",
      "Embrasure",
      "Embrenner",
      "Embrèvement",
      "Embrever",
      "Embrigader",
      "Embrocation",
      "Embrocher",
      "Embrouillement",
      "Embrouiller",
      "Embruiné",
      "Embrumé",
      "Embruncher",
      "Embrunir",
      "Embryon",
      "Embûche",
      "Embu",
      "Embuscade",
      "Embusquer",
      "Émender",
      "Émeraude",
      "Émergent",
      "Émeri",
      "Émérillon"
    ],
    "328a": [
      "Lesquelles",
      "Lérot",
      "Les",
      "Lèse",
      "Léser",
      "Lésine",
      "Lésiner",
      "Lésinerie",
      "Lésineur",
      "Lésion",
      "Lessivage",
      "Lessive",
      "Lessiver",
      "Lest",
      "Lestage",
      "Leste",
      "Lestement",
      "Lester",
      "Lesteur",
      "Léthargie",
      "Léthargique",
      "Léthifère",
      "Lettre",
      "Lettré",
      "Lettrine",
      "Leucée",
      "Leucome",
      "Leucorrhée",
      "Leude"
    ],
    "166.": [
      "Départir",
      "Dépasser",
      "Dépavage",
      "Dépaver",
      "Dépayser",
      "Dépècement",
      "Dépecer",
      "Dépeceur",
      "Dépêche",
      "Dépêcher",
      "Dépeçoir",
      "Dépeindre",
      "Dépenaillé",
      "Dépenaillement",
      "Dépendamment",
      "Dépendance",
      "Dépendant",
      "Dépendre",
      "Dépens",
      "Dépense",
      "Dépenser",
      "Dépensier",
      "Déperdition",
      "Dépérir",
      "Dépérissement",
      "Dépêtrer",
      "Dépeuplement",
      "Dépeupler",
      "Dépiécer",
      "Dépilatif",
      "Dépilation",
      "Dépilatoire",
      "Dépiler",
      "Dépiquage",
      "Dépiquer"
    ],
    "10.": [
      "Admonition",
      "Adné",
      "Adolescence",
      "Adolescent",
      "Adonien",
      "Adonis",
      "Adoniser",
      "Adonner",
      "Adoptable",
      "Adoptant",
      "Adopter",
      "Adoptif",
      "Adoption",
      "Adorable",
      "Adorateur",
      "Adoratif",
      "Adoration",
      "Adorer",
      "Ados",
      "Adosser",
      "Adouber",
      "Adouci",
      "Adoucir",
      "Adoucissage",
      "Adoucissant",
      "Adoucissement",
      "Adoucisseur",
      "Adoué",
      "Ad patres",
      "Adragant",
      "Ad rem",
      "Adresse",
      "Adresser",
      "Adroit",
      "Adroitement",
      "Adulaire",
      "Adulateur",
      "Adulation"
    ],
    "523.": [
      "Supposer",
      "Supposition",
      "Suppositoire",
      "Suppôt",
      "Suppression",
      "Supprimer",
      "Suppuratif",
      "Suppuration",
      "Suppurer",
      "Supputation",
      "Supputer",
      "Suprématie",
      "Suprême",
      "Sur",
      "Sur (adj)",
      "Sûr",
      "Surabondamment",
      "Surabondance",
      "Surabondant",
      "Surabonder",
      "Suracheter",
      "Suraigu",
      "Surajouter",
      "Sural",
      "Suraller",
      "Surandouiller",
      "Surannation",
      "Suranné",
      "Suranner",
      "Sur-arbitre"
    ],
    "177a": [
      "Diligent",
      "Diligenter",
      "Diluvien",
      "Dimanche",
      "Dîme",
      "Dimension",
      "Dîmer",
      "Dimètre",
      "Dîmeur",
      "Diminuer",
      "Diminutif",
      "Diminution",
      "Dimissoire",
      "Dimissorial",
      "Dinanderie",
      "Dinandier",
      "Dinatoire",
      "Dinde",
      "Dindon",
      "Dindonneau",
      "Dindonnier",
      "Dinée",
      "Dîner ou Dîné",
      "Dîner (v)",
      "Dînette",
      "Dîneur",
      "Diocésain",
      "Diocèse",
      "Dioecie"
    ],
    "184a": [
      "Doucin",
      "Doucine",
      "Doucir",
      "Doué",
      "Douelle",
      "Douer",
      "Douille",
      "Douillet",
      "Douillette",
      "Douillettement",
      "Douillon",
      "Douleur",
      "Douloir",
      "Douloureusement",
      "Douloureux",
      "Doute",
      "Douter",
      "Douteusement",
      "Douteux",
      "Douvain",
      "Douve",
      "Douvée",
      "Douvelle",
      "Doux",
      "Doux (adv)",
      "Douzain",
      "Douzaine",
      "Douze",
      "Douzième",
      "Douzièmement",
      "Doxologie",
      "Doyen",
      "Doyenne"
    ],
    "282a": [
      "Hétérophylle",
      "Hétéroptère",
      "Hétéroscien",
      "Hetman",
      "Hêtre",
      "Heu",
      "Heur",
      "Heure",
      "Heureusement",
      "Heureux",
      "Heurt",
      "Heurtement",
      "Heurtequin",
      "Heurter",
      "Heurtoir",
      "Heuse",
      "Hexaèdre",
      "Hexagone",
      "Hexagynie",
      "Hexagynique",
      "Hexaméron",
      "Hexamètre",
      "Hexandrie",
      "Hexandrique",
      "Hexapétale",
      "Hexaphylle"
    ],
    "575a": [
      "Vouge",
      "Vouloir (v)",
      "Vouloir (n)",
      "Vous"
    ]
  },
  "rows": {
    "autonomous": [
      {
        "date": "18811230",
        "coord": "317.23",
        "expected": "je",
        "observed": "Je",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "199.5",
        "expected": "embrasse",
        "observed": "Embrasse",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "400.10",
        "expected": "partout",
        "observed": "Partout",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "328a23",
        "expected": "lettre",
        "observed": "Lettré",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "166.9",
        "expected": "dépêche",
        "observed": "Dépêche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "10.18",
        "expected": "adorer",
        "observed": "Adorer",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "523.14",
        "expected": "sur",
        "observed": "Sur",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "177a4",
        "expected": "dimanche",
        "observed": "Dimanche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "184a18",
        "expected": "douze",
        "observed": "Douteusement",
        "match": false
      },
      {
        "date": "18811231",
        "coord": "282a8",
        "expected": "heure",
        "observed": "Heure",
        "match": true
      }
    ],
    "bold_continuation": [
      {
        "date": "18811230",
        "coord": "317.23",
        "expected": "je",
        "observed": "Je",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "199.5",
        "expected": "embrasse",
        "observed": "Embrasse",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "400.10",
        "expected": "partout",
        "observed": "Partout",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "328a23",
        "expected": "lettre",
        "observed": "Lettre",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "166.9",
        "expected": "dépêche",
        "observed": "Dépêche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "10.18",
        "expected": "adorer",
        "observed": "Adorer",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "523.14",
        "expected": "sur",
        "observed": "Sur",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "177a4",
        "expected": "dimanche",
        "observed": "Dimanche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "184a18",
        "expected": "douze",
        "observed": "Douteusement",
        "match": false
      },
      {
        "date": "18811231",
        "coord": "282a8",
        "expected": "heure",
        "observed": "Heure",
        "match": true
      }
    ]
  },
  "targets": {
    "317.23": {
      "autonomous": "Je",
      "bold_continuation": "Je"
    },
    "317.24": {
      "autonomous": "Jeannette",
      "bold_continuation": "Jeannette"
    },
    "532a28": {
      "autonomous": "Te",
      "bold_continuation": "Te"
    },
    "532a29": {
      "autonomous": "Té",
      "bold_continuation": "Té"
    },
    "328a23": {
      "autonomous": "Lettré",
      "bold_continuation": "Lettre"
    },
    "328a22": {
      "autonomous": "Lettre",
      "bold_continuation": "Léthifère"
    },
    "184a18": {
      "autonomous": "Douteusement",
      "bold_continuation": "Douteusement"
    },
    "184a28": {
      "autonomous": "Douze",
      "bold_continuation": "Douze"
    },
    "199.5": {
      "autonomous": "Embrasse",
      "bold_continuation": "Embrasse"
    }
  },
  "prior_controls": {
    "258a17": {
      "expected": "Gelée",
      "observed": null,
      "match": null
    },
    "102.2": {
      "expected": "Châsse",
      "observed": null,
      "match": null
    },
    "437.6": {
      "expected": "Probable",
      "observed": null,
      "match": null
    },
    "565.21": {
      "expected": "Vendredi",
      "observed": null,
      "match": null
    },
    "373.3": {
      "expected": "Neuf, adjectif numéral",
      "observed": null,
      "match": null
    },
    "163a17": {
      "expected": "Demi, adverbe",
      "observed": null,
      "match": null
    },
    "448.14": {
      "expected": "Quatre",
      "observed": null,
      "match": null
    },
    "406a7": {
      "expected": "Pensée",
      "observed": null,
      "match": null
    },
    "411a6": {
      "expected": "Petit, e",
      "observed": null,
      "match": null
    },
    "353.12": {
      "expected": "Merci",
      "observed": null,
      "match": null
    },
    "401a19": {
      "expected": "Pâté",
      "observed": null,
      "match": null
    },
    "535a24": {
      "expected": "Terrine",
      "observed": null,
      "match": null
    },
    "575a4": {
      "expected": "Vous",
      "observed": null,
      "match": null
    },
    "15a28": {
      "expected": "Ajustement",
      "observed": null,
      "match": null
    },
    "61.21": {
      "expected": "Bidet",
      "observed": "Bidet",
      "match": true
    },
    "534.23": {
      "expected": "Tendrement",
      "observed": null,
      "match": null
    },
    "50a5": {
      "expected": "Baiser, nom",
      "observed": null,
      "match": null
    },
    "329.25": {
      "expected": "Lèvre",
      "observed": null,
      "match": null
    },
    "400.10": {
      "expected": "Partout",
      "observed": "Partout",
      "match": true
    },
    "15.28": {
      "expected": "aimer",
      "observed": null,
      "match": null
    },
    "114a27": {
      "expected": "coeur",
      "observed": null,
      "match": null
    },
    "406a9": {
      "expected": "penser",
      "observed": null,
      "match": null
    },
    "46.7": {
      "expected": "avec",
      "observed": "Avec",
      "match": true
    },
    "66a2": {
      "expected": "bonheur",
      "observed": null,
      "match": null
    },
    "419.5": {
      "expected": "plaire",
      "observed": null,
      "match": null
    },
    "543a1": {
      "expected": "toujours",
      "observed": null,
      "match": null
    }
  },
  "null": {
    "seed": 141881,
    "trials": 10000,
    "distinct_coordinates": 9,
    "max_observed": 8,
    "exceedances": 0,
    "conditional_p": 9.999000099990002e-05,
    "limitations": "Retrospective labels and selected documents; not a global discovery p-value. Partial columns excluded; no independence across correspondent."
  },
  "limitations": "Two additional documents, not blind independent correspondence. Embrasse is a noun in dictionary, homographic contextual verb. 184a18 mismatch retained. No catalogue promotion. Bold continuation Lesquelles belongs to Lequel at bottom left, but counted by typographic model.",
  "sha256": {
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/10.png": "1da386f87727fdcc0301ce29c3dbc0bf9786e8f40fc89169cf516c63bf37da9a",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/166.png": "e189afe7b0aaa37db335fa229b368f94497437de736533f016c3284771208df0",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/177.png": "2bc15c99773eda8ad6bc284d685e8d618b3afb266ac65c6387d0e81bd4e1500e",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/184.png": "51f8f9ffa79474ac2bac08607b4a6e3bef977b6cd172de793f8ca4d9d7927439",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/199.png": "38369379d688f570b6c279c46a652a94604f47a17b8b165e6adc55273f184392",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/282.png": "6901e5b1692d8ed514221d05b235dfed9a6e94dd33e919225928068f98a58f58",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/317.png": "322150c84fd4c1bc3a6c9c5eece4b51ec2003f0df5fcff684d1fa09ad309e5e1",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/328.png": "0b65adc1ecd4d0a192ace1b84145b6f914676dcad324c33d7530ab364a8b05a2",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/523.png": "6ba923fd7b4e9fffa0c0183db12696d8cea728eafd35234531395339b4566ba1",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/532.png": "6516b8d751b354ea9a5731543f2760849e4ffda1b61d9e29797a322370cd51aa",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1881/18811230-AIM.jpg": "22bea161557b5821380969a63961aefac96cfea2a25fd3a2cfb1ed3d3efd2c9a",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1881/18811231-AIM.jpg": "91267a88d732f6fae581934ae53ef8c5bb692b19b65839b463e435317676efd2",
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_fixed.json": "4954a48e011bef7bf4a0e7f2bc2623ffae7523648d072ca8874c6d13c61e235c",
    "/mnt/sdcard/Download/Figaro/Audit/donnees/annonces.jsonl": "a8cbafcf2f8eae2cc6550e1b0116c88951ddf98900bb7cce96389a6055742bdc"
  }
}
```

### experiments/chatgpt_landais14_supp_strict.json

```json
{
  "rows": {
    "autonomous": [
      {
        "date": "18811230",
        "coord": "317.23",
        "expected": "je",
        "observed": "Je",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "199.5",
        "expected": "embrasse",
        "observed": "Embrasse",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "400.10",
        "expected": "partout",
        "observed": "Partout",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "328a23",
        "expected": "lettre",
        "observed": "Lettré",
        "match": false
      },
      {
        "date": "18811231",
        "coord": "166.9",
        "expected": "dépêche",
        "observed": "Dépêche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "10.18",
        "expected": "adorer",
        "observed": "Adorer",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "523.14",
        "expected": "sur",
        "observed": "Sur",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "177a4",
        "expected": "dimanche",
        "observed": "Dimanche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "184a18",
        "expected": "douze",
        "observed": "Douteusement",
        "match": false
      },
      {
        "date": "18811231",
        "coord": "282a8",
        "expected": "heure",
        "observed": "Heure",
        "match": true
      }
    ],
    "bold_continuation": [
      {
        "date": "18811230",
        "coord": "317.23",
        "expected": "je",
        "observed": "Je",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "199.5",
        "expected": "embrasse",
        "observed": "Embrasse",
        "match": true
      },
      {
        "date": "18811230",
        "coord": "400.10",
        "expected": "partout",
        "observed": "Partout",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "328a23",
        "expected": "lettre",
        "observed": "Lettre",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "166.9",
        "expected": "dépêche",
        "observed": "Dépêche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "10.18",
        "expected": "adorer",
        "observed": "Adorer",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "523.14",
        "expected": "sur",
        "observed": "Sur",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "575a4",
        "expected": "vous",
        "observed": "Vous",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "177a4",
        "expected": "dimanche",
        "observed": "Dimanche",
        "match": true
      },
      {
        "date": "18811231",
        "coord": "184a18",
        "expected": "douze",
        "observed": "Douteusement",
        "match": false
      },
      {
        "date": "18811231",
        "coord": "282a8",
        "expected": "heure",
        "observed": "Heure",
        "match": true
      }
    ]
  },
  "full_317_left": [
    "Jasminé",
    "Jaspe",
    "Jasper",
    "Jaspure",
    "Jatte",
    "Jattée",
    "Jauge",
    "Jaugeage",
    "Jauger",
    "Jaugeur",
    "Jaunâtre",
    "Jaune",
    "Jaunir",
    "Jaunissant",
    "Jaunisse",
    "Javart",
    "Javeau",
    "Javeler",
    "Javeleur",
    "Javeline",
    "Javelle",
    "Javelot",
    "Je",
    "Jeannette",
    "Jécoraire",
    "Jectigation",
    "Jectisses",
    "Jéhovah",
    "Jéjunum",
    "Jérémiade",
    "Jésuite",
    "Jésuitique",
    "Jésuitisme",
    "Jésus",
    "Jet",
    "Jeté"
  ],
  "observed_distinct_noncontrol": {
    "autonomous": 7,
    "bold_continuation": 8
  },
  "null": {
    "seed": 141882,
    "trials": 20000,
    "exceedances": 0,
    "max_stat_p": 4.999750012499375e-05,
    "conditional_only": true
  },
  "sha256": {
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_supplement.json": "a1001465f196748b71032a79a9730b3a7d4c38181461ed1682be7c20a148610d"
  },
  "limits": "Retrospective selection, same correspondent; null conditioned on inspected columns, not a prospective or global discovery significance. Embrasse is a noun. No new confirmed plaintext."
}
```

### experiments/chatgpt_landais14_transfer.json

```json
{
  "target": [
    "10.18",
    "166.9",
    "177a4",
    "199.5",
    "282a8",
    "317.23",
    "328a23",
    "523.14",
    "532a28"
  ],
  "reference_unresolved_ocr": 902,
  "non_aim_documents": 902,
  "all_ocr_documents": 1253,
  "max_overlap": 0,
  "matches_at_least_two": [],
  "qualified": [],
  "aim_positive_controls": [],
  "null": {
    "seed": 141883,
    "trials": 2000,
    "max_overlap_histogram": {
      "0": 1802,
      "1": 198
    },
    "p": 1.0,
    "limit": "Rank 1..40 as common approximate support; retrospective and conditional, not a global discovery p-value."
  },
  "sha256": {
    "/mnt/sdcard/Download/Figaro/Audit/donnees/annonces.jsonl": "a8cbafcf2f8eae2cc6550e1b0116c88951ddf98900bb7cce96389a6055742bdc",
    "/mnt/sdcard/Download/Figaro/07_Decouvertes/ocr.jsonl": "e2fc9c374f6179c9f9fdcacbefc56a0298c9270501ba752b4e2db95517b8ff6e",
    "/mnt/sdcard/Download/Figaro/07_Decouvertes/preuves/lectures.jsonl": "291840521a2d2cce124fe53f187c248cf777900a7fd630ee8110343e44b5593e",
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_supplement.json": "a1001465f196748b71032a79a9730b3a7d4c38181461ed1682be7c20a148610d"
  }
}
```

### experiments/chatgpt_landais14_messages.json

```json
{
  "rules": "Count bold beginnings, including Lesquelles, excluding nonbold continuation. Keep both columns where separator missing. No contextual choice.",
  "columns": {
    "61.": [
      "Bibliomancie",
      "Bibliomane",
      "Bibliomanie",
      "Bibliophile",
      "Bibliothécaire",
      "Bibliothèque",
      "Biblique",
      "Bibracté",
      "Bibus",
      "Bicéphale",
      "Biceps",
      "Biche",
      "Bicheries",
      "Bichet",
      "Bichette",
      "Bichon",
      "Bichonner",
      "Bicoque",
      "Bicornu",
      "Bicuspidé",
      "Bidet",
      "Bidon",
      "Bief",
      "Bien",
      "Bien-aimé",
      "Bien-dire",
      "Bien-disant",
      "Bien-être",
      "Bienfaisance",
      "Bienfaisant",
      "Bienfait",
      "Bienfaiteur"
    ],
    "532a": [
      "Taupe-grillon",
      "Taupier",
      "Taupière",
      "Taupin",
      "Taupinée ou Taupinière",
      "Taure",
      "Taureador",
      "Taureau",
      "Taurobole",
      "Tauromachie",
      "Tautochrone",
      "Tautochronisme",
      "Tautogramme",
      "Tautologie",
      "Tautologique",
      "Taux",
      "Tavaïolle",
      "Taveler",
      "Tavelure",
      "Taverne",
      "Tavernier",
      "Taxateur",
      "Taxation",
      "Taxe",
      "Taxer",
      "Taxidermie",
      "Taxis",
      "Te",
      "Té",
      "Technique",
      "Technologie",
      "Technologique"
    ],
    "471a": [
      "Répercuter",
      "Reperdre",
      "Repère",
      "Répertoire",
      "Repeser",
      "Répétailler",
      "Répéter",
      "Répétiteur",
      "Répétition",
      "Repêtrer",
      "Repeuplement",
      "Repeupler",
      "Repic",
      "Repiquage",
      "Repiquer",
      "Répit",
      "Replacer",
      "Replanter",
      "Replâtrage",
      "Replâtrer",
      "Replet",
      "Réplétion",
      "Repli",
      "Replier",
      "Réplique",
      "Répliquer",
      "Replonger",
      "Repolir",
      "Repolon",
      "Répondant",
      "Répondre (vn.)",
      "Répondre (va. n.)"
    ],
    "46.": [
      "Avarice",
      "Avaricieux",
      "Avarie (dommage)",
      "Avarie (dommage par avarie)",
      "A-vau-l'eau",
      "Ave ou Ave Maria",
      "Avec",
      "Aveindre"
    ],
    "400.": [
      "Particulièrement",
      "Partie",
      "Partiel",
      "Partiellement",
      "Partir",
      "Partisan",
      "Partitif",
      "Partition",
      "Partiner",
      "Partout",
      "Parturition",
      "Parulie",
      "Parure",
      "Parvenir",
      "Parvenu",
      "Parvis",
      "Pas (nom)",
      "Pas (adv.)"
    ],
    "317.": [
      "Jasminé",
      "Jaspe",
      "Jasper",
      "Jaspure",
      "Jatte",
      "Jattée",
      "Jauge",
      "Jaugeage",
      "Jauger",
      "Jaugeur",
      "Jaunâtre",
      "Jaune",
      "Jaunir",
      "Jaunissant",
      "Jaunisse",
      "Javart",
      "Javeau",
      "Javeler",
      "Javeleur",
      "Javeline",
      "Javelle",
      "Javelot",
      "Je",
      "Jeannette",
      "Jécoraire",
      "Jectigation",
      "Jectisses",
      "Jéhovah",
      "Jéjunum",
      "Jérémiade",
      "Jésuite",
      "Jésuitique",
      "Jésuitisme",
      "Jésus",
      "Jet",
      "Jeté"
    ],
    "317a": [
      "Jetée",
      "Jeter",
      "Jeton",
      "Jeu",
      "Jeudi",
      "Jeun",
      "Jeune",
      "Jeûne",
      "Jeunement",
      "Jeûner",
      "Jeunesse",
      "Jeunet",
      "Jeûneur",
      "Joaillerie",
      "Joaillier",
      "Jobard",
      "Jockey",
      "Jocko",
      "Jocrisse",
      "Joie",
      "Joignant",
      "Joindre",
      "Joint"
    ],
    "199.": [
      "Embrancher",
      "Embraquer",
      "Embrasement",
      "Embraser",
      "Embrasse",
      "Embrassade",
      "Embrassement",
      "Embrasser",
      "Embrasseur",
      "Embrassure",
      "Embrasure",
      "Embrenner",
      "Embrèvement",
      "Embrever",
      "Embrigader",
      "Embrocation",
      "Embrocher",
      "Embrouillement",
      "Embrouiller",
      "Embruiné",
      "Embrumé",
      "Embruncher",
      "Embrunir",
      "Embryon",
      "Embûche",
      "Embu",
      "Embuscade",
      "Embusquer",
      "Émender",
      "Émeraude",
      "Émergent",
      "Émeri",
      "Émérillon"
    ],
    "328a": [
      "Lesquelles",
      "Lérot",
      "Les",
      "Lèse",
      "Léser",
      "Lésine",
      "Lésiner",
      "Lésinerie",
      "Lésineur",
      "Lésion",
      "Lessivage",
      "Lessive",
      "Lessiver",
      "Lest",
      "Lestage",
      "Leste",
      "Lestement",
      "Lester",
      "Lesteur",
      "Léthargie",
      "Léthargique",
      "Léthifère",
      "Lettre",
      "Lettré",
      "Lettrine",
      "Leucée",
      "Leucome",
      "Leucorrhée",
      "Leude"
    ],
    "166.": [
      "Départir",
      "Dépasser",
      "Dépavage",
      "Dépaver",
      "Dépayser",
      "Dépècement",
      "Dépecer",
      "Dépeceur",
      "Dépêche",
      "Dépêcher",
      "Dépeçoir",
      "Dépeindre",
      "Dépenaillé",
      "Dépenaillement",
      "Dépendamment",
      "Dépendance",
      "Dépendant",
      "Dépendre",
      "Dépens",
      "Dépense",
      "Dépenser",
      "Dépensier",
      "Déperdition",
      "Dépérir",
      "Dépérissement",
      "Dépêtrer",
      "Dépeuplement",
      "Dépeupler",
      "Dépiécer",
      "Dépilatif",
      "Dépilation",
      "Dépilatoire",
      "Dépiler",
      "Dépiquage",
      "Dépiquer"
    ],
    "10.": [
      "Admonition",
      "Adné",
      "Adolescence",
      "Adolescent",
      "Adonien",
      "Adonis",
      "Adoniser",
      "Adonner",
      "Adoptable",
      "Adoptant",
      "Adopter",
      "Adoptif",
      "Adoption",
      "Adorable",
      "Adorateur",
      "Adoratif",
      "Adoration",
      "Adorer",
      "Ados",
      "Adosser",
      "Adouber",
      "Adouci",
      "Adoucir",
      "Adoucissage",
      "Adoucissant",
      "Adoucissement",
      "Adoucisseur",
      "Adoué",
      "Ad patres",
      "Adragant",
      "Ad rem",
      "Adresse",
      "Adresser",
      "Adroit",
      "Adroitement",
      "Adulaire",
      "Adulateur",
      "Adulation"
    ],
    "523.": [
      "Supposer",
      "Supposition",
      "Suppositoire",
      "Suppôt",
      "Suppression",
      "Supprimer",
      "Suppuratif",
      "Suppuration",
      "Suppurer",
      "Supputation",
      "Supputer",
      "Suprématie",
      "Suprême",
      "Sur",
      "Sur (adj)",
      "Sûr",
      "Surabondamment",
      "Surabondance",
      "Surabondant",
      "Surabonder",
      "Suracheter",
      "Suraigu",
      "Surajouter",
      "Sural",
      "Suraller",
      "Surandouiller",
      "Surannation",
      "Suranné",
      "Suranner",
      "Sur-arbitre"
    ],
    "177a": [
      "Diligent",
      "Diligenter",
      "Diluvien",
      "Dimanche",
      "Dîme",
      "Dimension",
      "Dîmer",
      "Dimètre",
      "Dîmeur",
      "Diminuer",
      "Diminutif",
      "Diminution",
      "Dimissoire",
      "Dimissorial",
      "Dinanderie",
      "Dinandier",
      "Dinatoire",
      "Dinde",
      "Dindon",
      "Dindonneau",
      "Dindonnier",
      "Dinée",
      "Dîner ou Dîné",
      "Dîner (v)",
      "Dînette",
      "Dîneur",
      "Diocésain",
      "Diocèse",
      "Dioecie"
    ],
    "184a": [
      "Doucin",
      "Doucine",
      "Doucir",
      "Doué",
      "Douelle",
      "Douer",
      "Douille",
      "Douillet",
      "Douillette",
      "Douillettement",
      "Douillon",
      "Douleur",
      "Douloir",
      "Douloureusement",
      "Douloureux",
      "Doute",
      "Douter",
      "Douteusement",
      "Douteux",
      "Douvain",
      "Douve",
      "Douvée",
      "Douvelle",
      "Doux",
      "Doux (adv)",
      "Douzain",
      "Douzaine",
      "Douze",
      "Douzième",
      "Douzièmement",
      "Doxologie",
      "Doyen",
      "Doyenne"
    ],
    "282a": [
      "Hétérophylle",
      "Hétéroptère",
      "Hétéroscien",
      "Hetman",
      "Hêtre",
      "Heu",
      "Heur",
      "Heure",
      "Heureusement",
      "Heureux",
      "Heurt",
      "Heurtement",
      "Heurtequin",
      "Heurter",
      "Heurtoir",
      "Heuse",
      "Hexaèdre",
      "Hexagone",
      "Hexagynie",
      "Hexagynique",
      "Hexaméron",
      "Hexamètre",
      "Hexandrie",
      "Hexandrique",
      "Hexapétale",
      "Hexaphylle"
    ],
    "575a": [
      "Vouge",
      "Vouloir (v)",
      "Vouloir (n)",
      "Vous",
      "Voussoir",
      "Voussure",
      "Voûte",
      "Voûté",
      "Voûter",
      "Voûture",
      "Voyage"
    ],
    "61a": [
      "Bien-fonds",
      "Bienheureux",
      "Biennal",
      "Bienséamment",
      "Bienséance",
      "Bienséant",
      "Bien-tenu",
      "Bientôt",
      "Bienveillance",
      "Bienveillant",
      "Bienvenu",
      "Bienvenue",
      "Bigal",
      "Bière (cercueil)",
      "Bière (boisson)",
      "Biez",
      "Biffer",
      "Biffure",
      "Bifide",
      "Bifolié",
      "Biforme",
      "Bifteck",
      "Bifurcation",
      "Bifurqué",
      "Bifurquer"
    ],
    "10a": [
      "Aduler",
      "Adulte",
      "Adultération",
      "Adultère",
      "Adultérer",
      "Adultérin",
      "Aduste",
      "Adustion",
      "Advenir",
      "Adventice",
      "Adventif",
      "Adverbe",
      "Adverbial",
      "Adverbialement",
      "Adverbialité",
      "Adversaire",
      "Adversatif",
      "Adverse"
    ],
    "349.": [
      "Maternel",
      "Maternellement",
      "Maternité",
      "Mathématicien",
      "Mathématique (n)",
      "Mathématique (adj)",
      "Mathématiquement",
      "Matière",
      "Matin (chien)",
      "Matin (jour)"
    ],
    "349a": [
      "Maturation",
      "Mature",
      "Maturité",
      "Matutinal",
      "Maudire",
      "Maudisson",
      "Maudit",
      "Maugréer",
      "Maupiteux",
      "Maure"
    ],
    "66.": [
      "Boiteux",
      "Boîtier",
      "Bol ou Bolus",
      "Bolaire",
      "Bolero",
      "Bolet",
      "Bolide",
      "Bollandiste",
      "Bombardon",
      "Bombance",
      "Bombarde",
      "Bombardement",
      "Bombarder",
      "Bombardier",
      "Bombasin",
      "Bombe",
      "Bombé",
      "Bomber",
      "Bon (adj)",
      "Bon (interj)"
    ],
    "119a": [
      "Compagnie",
      "Compagnon",
      "Compagnonnage",
      "Comparable",
      "Comparaison",
      "Comparaître",
      "Comparant",
      "Comparatif",
      "Comparativement",
      "Comparer",
      "Comparoir",
      "Comparse",
      "Compartiment",
      "Compartiteur",
      "Comparution",
      "Compas",
      "Compassé",
      "Compassement",
      "Compasser",
      "Compassion",
      "Compatibilité",
      "Compatible",
      "Compatir"
    ],
    "98.": [
      "Chabraque",
      "Chacal",
      "Chacart",
      "Chachacha",
      "Chaconne",
      "Chacun",
      "Chaféronnée",
      "Chafouin",
      "Chagrin (affliction)",
      "Chagrin (cuir)",
      "Chagrin (adj)"
    ],
    "98a": [
      "Châle",
      "Chalet (Alpes)",
      "Chalet (maison)",
      "Chaleur",
      "Chaleureusement",
      "Chaleureux",
      "Chalier",
      "Chalit",
      "Chalon",
      "Chaloupe",
      "Chalumeau"
    ],
    "450a": [
      "Quittance",
      "Quittancer",
      "Quitte",
      "Quittement",
      "Quitter"
    ],
    "204a": [
      "Endosseur",
      "Endroit",
      "Enduire",
      "Enduit",
      "Endurant",
      "Endurcir",
      "Endurcissement",
      "Endurer",
      "Énergie",
      "Énergique",
      "Énergiquement",
      "Énergumène",
      "Énervation",
      "Énerver",
      "Enfaîteau",
      "Enfaîtement",
      "Enfaîter",
      "Enfance",
      "Enfant"
    ],
    "462.": [
      "Rectum",
      "Reçu"
    ],
    "173.": [
      "Détumescence",
      "Deuil",
      "Deutéronome",
      "Deutéropathie",
      "Deuve",
      "Deux"
    ],
    "397a": [
      "Parasitisme",
      "Parasol",
      "Parasitaire",
      "Paratitles",
      "Paratonnerre",
      "Paravent",
      "Parbleu",
      "Parc",
      "Parcage",
      "Parcellaire",
      "Parcelle",
      "Parceller",
      "Parce que",
      "Parchemin",
      "Parcheminerie",
      "Parcheminier",
      "Parcimonie",
      "Parcimonieux",
      "Parcourir",
      "Parcours",
      "Pardessus",
      "Pardon"
    ],
    "462a": [
      "Redescendre",
      "Redevable",
      "Redevance",
      "Redevancier",
      "Redevenir",
      "Redevoir",
      "Rédhibition",
      "Rédhibitoire",
      "Rédiger",
      "Rédimer",
      "Redingote",
      "Redire",
      "Rediseur",
      "Redite",
      "Redondance",
      "Redondant",
      "Redonder",
      "Redonner",
      "Redorer",
      "Redormir",
      "Redoublement",
      "Redoubler",
      "Redoutable",
      "Redoute",
      "Redouter"
    ],
    "302a": [
      "Indiscernable",
      "Indisciplinable",
      "Indiscipline",
      "Indiscipliné",
      "Indiscret",
      "Indiscrètement",
      "Indiscrétion"
    ],
    "50a": [
      "Bajoque",
      "Bairam",
      "Baisemain",
      "Baisement",
      "Baiser (nom)",
      "Baiser (verbe)"
    ],
    "102.": [
      "Chasse",
      "Châsse",
      "Chassé",
      "Chasse-avant",
      "Chasse-cousins",
      "Chasselas",
      "Chasse-marée",
      "Chasse-mouches",
      "Chasse-mulet",
      "Chasse-pointes",
      "Chasser",
      "Chasseresse",
      "Chasseur",
      "Chassie",
      "Chassieux",
      "Châssis",
      "Chaste",
      "Chastement",
      "Chasteté",
      "Chasuble",
      "Chasublier",
      "Chat"
    ],
    "102a": [
      "Châtellenie",
      "Chat-huant",
      "Chatiable",
      "Châtier",
      "Chatière",
      "Châtiment",
      "Chatoiement",
      "Chaton (chat)",
      "Chaton (bague)",
      "Chatouillement",
      "Chatouiller",
      "Chatouilleux",
      "Chatoyant",
      "Chatoyer",
      "Châtrer",
      "Chatte",
      "Chattée",
      "Chattemite",
      "Chatter",
      "Chatterie",
      "Chaud (adj)",
      "Chaud (adv)"
    ]
  },
  "ads": {
    "18820705": [
      {
        "coord": "61?15",
        "reading": {
          ".": "Bichette",
          "a": "Bière (boisson)"
        },
        "reference_lemma": "bichette",
        "matches_reference": true
      },
      {
        "coord": "61?25",
        "reading": {
          ".": "Bien-aimé",
          "a": "Bifurquer"
        },
        "reference_lemma": "bien-aimé",
        "matches_reference": true
      },
      {
        "coord": "317?23",
        "reading": {
          ".": "Je",
          "a": "Joint"
        },
        "reference_lemma": "je",
        "matches_reference": true
      },
      {
        "coord": "10?18",
        "reading": {
          ".": "Adorer",
          "a": "Adverse"
        },
        "reference_lemma": "adorer",
        "matches_reference": true
      },
      {
        "coord": "328a23",
        "reading": "Lettre",
        "reference_lemma": "lettre",
        "matches_reference": true
      },
      {
        "coord": "317a5",
        "reading": "Jeudi",
        "reference_lemma": "jeudi",
        "matches_reference": true
      },
      {
        "coord": "349?10",
        "reading": {
          ".": "Matin (jour)",
          "a": "Maure"
        },
        "reference_lemma": "matin",
        "matches_reference": true
      }
    ],
    "18820707": [
      {
        "coord": "66.20",
        "reading": "Bon (interj)",
        "reference_lemma": "bon",
        "matches_reference": true
      },
      {
        "coord": "575a11",
        "reading": "Voyage",
        "reference_lemma": "voyage",
        "matches_reference": true
      },
      {
        "coord": "61?25",
        "reading": {
          ".": "Bien-aimé",
          "a": "Bifurquer"
        },
        "reference_lemma": "bien-aimé",
        "matches_reference": true
      },
      {
        "coord": "119a23",
        "reading": "Compatir",
        "reference_lemma": "compatir",
        "matches_reference": true
      },
      {
        "coord": "98?11",
        "reading": {
          ".": "Chagrin (adj)",
          "a": "Chalumeau"
        },
        "reference_lemma": "chagrin",
        "matches_reference": true
      },
      {
        "coord": "450a5",
        "reading": "Quitter",
        "reference_lemma": "quitter",
        "matches_reference": true
      },
      {
        "coord": "204a19",
        "reading": "Enfant",
        "reference_lemma": "enfant",
        "matches_reference": true
      }
    ],
    "18821004": [
      {
        "coord": "462.2",
        "reading": "Reçu",
        "reference_lemma": "reçu",
        "matches_reference": true
      },
      {
        "coord": "173.6",
        "reading": "Deux",
        "reference_lemma": "deux",
        "matches_reference": true
      },
      {
        "coord": "166.9",
        "reading": "Dépêche",
        "reference_lemma": "dépêche",
        "matches_reference": true
      },
      {
        "coord": "397a22",
        "reading": "Pardon",
        "reference_lemma": "pardon",
        "matches_reference": true
      },
      {
        "coord": "400.17",
        "reading": "Pas (nom)",
        "reference_lemma": "pas",
        "matches_reference": true
      },
      {
        "coord": "471a32",
        "reading": "Répondre (va. n.)",
        "reference_lemma": "répondre",
        "matches_reference": true
      },
      {
        "coord": "462.a25",
        "reading": "Redouter",
        "reference_lemma": "redouter",
        "matches_reference": true
      },
      {
        "coord": "302a7",
        "reading": "Indiscrétion",
        "reference_lemma": "indiscrétion",
        "matches_reference": true
      },
      {
        "coord": "532a28",
        "reading": "Te",
        "reference_lemma": "te",
        "matches_reference": true
      },
      {
        "coord": "10.18",
        "reading": "Adorer",
        "reference_lemma": "adorer",
        "matches_reference": true
      },
      {
        "coord": "50a6",
        "reading": "Baiser (verbe)",
        "reference_lemma": "baiser",
        "matches_reference": true
      },
      {
        "coord": "102?22",
        "reading": {
          ".": "Chat",
          "a": "Chaud (adv)"
        },
        "reference_lemma": "chaud",
        "matches_reference": true
      }
    ]
  },
  "counts": {
    "unambiguous_total": 18,
    "unambiguous_match": 18,
    "ambiguous_total": 8,
    "ambiguous_contains_reference": 8
  },
  "sha256": {
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_supplement.json": "a1001465f196748b71032a79a9730b3a7d4c38181461ed1682be7c20a148610d",
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_supp_strict.json": "b852cf256c8ccef3f62c963f98339a874810df522732d9684ebdce1a50d547fc",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1882/18820705-AIM.jpg": "fc69e0fb17cf80d95a742f84a7c467d70590119caa2b388ea7a951950b056c11",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1882/18820707-AIM.jpg": "10b1f4f29adc60904c8a190826c37cb243f1d0589be941417099ff9bd23a5599",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1882/18821004-AIM.jpg": "71b3f94b8436a062cbb096e9efded6426ac5ff9f0757f8a8ad48809fd3f3ae56",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/10.png": "1da386f87727fdcc0301ce29c3dbc0bf9786e8f40fc89169cf516c63bf37da9a",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/50.png": "8e2ba3238cc21678e3d2bd5af5f269e580d10465b61110d2a9d41a52e33a53c3",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/61.png": "a2fcb9b2eab7b9b187f3d387525da3d26332d2f4eefd550a054521426c5b0b94",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/66.png": "20e6c9599257d3b9e73c179d6600be314145389d4874be54099bd82d9f023993",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/98.png": "0ab383c54b5391f4ac8bee83839ec6bf434f72812e5c0cd326fed2f494581425",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/102.png": "677637aa29498fccac73eea914a846e4a0b5b30d47dfc08090b076459f8ff4ad",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/119.png": "df854b23a276439dafdf22ebf5b9c5bdd6b57580b1c591650442f21460402f3f",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/166.png": "e189afe7b0aaa37db335fa229b368f94497437de736533f016c3284771208df0",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/173.png": "b660026d0e7754fd28ee5b6ad67c6908f04194a51050cd45b26c98d543bbfe7c",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/204.png": "ea03bc564e157835a2b8c1991f1f55fecf0266645fdcc9873f840ebb95d955cb",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/302.png": "42dedaabed06125473a28a5a7555918bc6767206acdb7373f714df94c4a5c7ce",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/317.png": "322150c84fd4c1bc3a6c9c5eece4b51ec2003f0df5fcff684d1fa09ad309e5e1",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/328.png": "0b65adc1ecd4d0a192ace1b84145b6f914676dcad324c33d7530ab364a8b05a2",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/349.png": "ba56b554de89434b4f391e99440100f66ca4baf9ab728f4dd90e6aa26806ca86",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/397.png": "5cd31d1e522f885de7bc37d3390a03133809f3f46c2a6f98a410efa875a49f7b",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/400.png": "639b30bd10f06d0ac855df992d97e73a1b9c7119d82aa775fe70ab6689827c97",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/450.png": "9747d96d63dcb13eb0b4e77a626edcac31712c6aaa75cfa0abada29dbdfd69c7",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/462.png": "a49d5c715ee4b6ef62df8643fc77a369c8e5739e425887ea8c2b1edab59b8a1a",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/471.png": "67042aae01c937fbb30b55a47cbfd45840b3b197f784cb8f34da70c95b6b23eb",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/532.png": "6516b8d751b354ea9a5731543f2760849e4ffda1b61d9e29797a322370cd51aa",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_pages/575.png": "e7cbcdfaa2363850a00517e03466183f65c4626a469336b403b9c53fda559ac0"
  },
  "limits": "Retrospective reproduction of already published plaintext, same correspondent; ambiguous coordinates not solved, no new confirmed decryptions."
}
```

### experiments/chatgpt_landais14_messages_extended.json

```json
{
  "ads": {
    "18820627": [
      {
        "coordinate": "328a23",
        "reading": "Lettre",
        "reference_lemma": "lettre",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "428a12",
        "reading": "Poste",
        "reference_lemma": "poste",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "61.24",
        "reading": "Bien",
        "reference_lemma": "bien",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "37a2",
        "reading": "Arrivée",
        "reference_lemma": "arrivée",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "353.12",
        "reading": "Merci",
        "reference_lemma": "merci",
        "match": true,
        "prior_documentary": true
      },
      {
        "coordinate": "61.25",
        "reading": "Bien-aimé",
        "reference_lemma": "bien-aimé",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "156a5",
        "reading": "Déchiffrer",
        "reference_lemma": "déchiffrer",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "230.27",
        "reading": "Facture",
        "reference_lemma": "facture",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "138.18",
        "reading": "Couleur",
        "reference_lemma": "couleur",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "317?23",
        "reading": {
          ".": "Je",
          "a": "Joint"
        },
        "reference_lemma": "je",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "406a9",
        "reading": "Penser",
        "reference_lemma": "penser",
        "match": true,
        "prior_documentary": true
      },
      {
        "coordinate": "540a14",
        "reading": "Toi",
        "reference_lemma": "toi",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "543a1",
        "reading": "Toujours",
        "reference_lemma": "toujours",
        "match": true,
        "prior_documentary": true
      }
    ],
    "18820809": [
      {
        "coordinate": "575a11",
        "reading": "Voyage",
        "reference_lemma": "voyage",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "491a24",
        "reading": "Sans-souci",
        "reference_lemma": "sans-souci",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "462?2",
        "reading": {
          ".": "Reçu",
          "a": "Redevable"
        },
        "reference_lemma": "reçu",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "328a23",
        "reading": "Lettre",
        "reference_lemma": "lettre",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "359a30",
        "reading": "Moi",
        "reference_lemma": "moi",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "193?24",
        "reading": {
          ".": "Écrire",
          "a": "Écumer"
        },
        "reference_lemma": "écrire",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "317a5",
        "reading": "Jeudi",
        "reference_lemma": "jeudi",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "356a2",
        "reading": "Mignonne",
        "reference_lemma": "mignonne",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "104?13",
        "reading": {
          ".": "Cher",
          "a": "Chevêche"
        },
        "reference_lemma": "cher",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "317?23",
        "reading": {
          ".": "Je",
          "a": "Joint"
        },
        "reference_lemma": "je",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "575a4",
        "reading": "Vous",
        "reference_lemma": "vous",
        "match": true,
        "prior_documentary": false
      },
      {
        "coordinate": "10?18",
        "reading": {
          ".": "Adorer",
          "a": "Adverse"
        },
        "reference_lemma": "adorer",
        "match": true,
        "prior_documentary": false
      }
    ]
  },
  "counts": {
    "unambiguous_new": 16,
    "unambiguous_new_match": 16,
    "prior_contextual": 3,
    "ambiguous": 6,
    "ambiguous_contains_reference": 6
  },
  "new_prefixes": {},
  "sha256": {
    "/mnt/sdcard/Download/Figaro_collab/experiments/chatgpt_landais14_messages.json": "f07117113a4fb652c4631e5ca23dee367656249aec9ab79671e96c346fb13226",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/428.png": "fe13d2167902e374051e84f20a5996675faaab7f7d1e786aa190f7cc5e0b2bb5",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/37.png": "ee6545e666ed30a74cbb4fd7e14f639d2c6af31a9e34b78f6223548b3768503d",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/156.png": "7c7cb576edf77ebf9ee68e684dcd44ec2749664e4442d5a0174ddedc510450ee",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/230.png": "ea4d49d60eebebeefc83974e9c2445d2c798d91a927522d734e0bbfd074a51cd",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/138.png": "907e163fc88f530b90182ee59e16ccf3f4080be31bdf93bb18f4b5c44e2a057b",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/540.png": "2f2a802f3c3e6ea05034ff7b954786c829f702d90b9b9a173e16376fc086be7b",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/491.png": "01343df221fbce1760939ed18db72883baf43f9389062ec65986b58b32ff0a89",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/359.png": "8758b478313e9e76abd351930914045fc2b7950195e46a9e0ac10367146a37b2",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/193.png": "f515a6feb897a72c749869426802ae91fbb0d0b4e6378f82d97e4cb62bd6a74f",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/356.png": "b550c560aaff103d7f46a375a1e4c619431a4ab9dd47143e8153cdf3e88aa7dc",
    "/mnt/sdcard/Download/Figaro_collab/experiments/landais14_supp_pages/104.png": "d3d12b0dd350a4371abf6f59c3d51cc82406e0835d52523cd605d119df422032",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1882/18820627-AIM.jpg": "c3c41359429a1387930935a496c31565284e2d47d338fbe94f9bda7e56c90f24",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1882/18820809-AIM.jpg": "435b407be18495ade5af4bc5414cef6884e4f0ee7770c0a99219ba4c5d9743f0"
  },
  "limits": "Retrospective reproduction of historical clear labels. Post(e) noun and Mignonne noun require grammatical interpretation; 3 prior values are not new observations. No new confirmed decryptions."
}
```

### experiments/chatgpt_arh14_mixed.json

```json
{
  "train": [
    [
      "18840303",
      "xpvt sfnfuusf bv 17 nbst xjtjuf",
      "vous remettre au 17 mars visite"
    ],
    [
      "18840308",
      "u fncsbttf 1000 gpjt qpvs df pvj cfoj u bepsf",
      "t embrasse 1000 fois pour ce oui béni t adore"
    ]
  ],
  "models": [
    {
      "alphabet": "latin26",
      "shift": 0,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 1,
      "train_matches": 1
    },
    {
      "alphabet": "latin26",
      "shift": 2,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 3,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 4,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 5,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 6,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 7,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 8,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 9,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 10,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 11,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 12,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 13,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 14,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 15,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 16,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 17,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 18,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 19,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 20,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 21,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 22,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 23,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 24,
      "train_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 25,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 0,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 1,
      "train_matches": 2
    },
    {
      "alphabet": "no_w25",
      "shift": 2,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 3,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 4,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 5,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 6,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 7,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 8,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 9,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 10,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 11,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 12,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 13,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 14,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 15,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 16,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 17,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 18,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 19,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 20,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 21,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 22,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 23,
      "train_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 24,
      "train_matches": 0
    }
  ],
  "selected": [
    {
      "alphabet": "no_w25",
      "shift": 1,
      "train_matches": 2
    }
  ],
  "test": {
    "no_w25:1": [
      {
        "date": "18880102",
        "cipher": "xpvt qpvxjfa nf mf epoofs",
        "decoded": "vous pouviez me le donner",
        "reference": "vous pouviez me le donner",
        "match": true
      },
      {
        "date": "18881207",
        "cipher": "kf u bjnf uf cjt f",
        "decoded": "je t aime te bis e",
        "reference": "je t aime te bise",
        "match": true
      },
      {
        "date": "18890409",
        "cipher": "qbsjt",
        "decoded": "paris",
        "reference": "paris",
        "match": true
      },
      {
        "date": "18900816",
        "cipher": "u fncsbttf",
        "decoded": "t embrasse",
        "reference": "t embrasse",
        "match": true
      }
    ]
  },
  "other_models": [
    {
      "alphabet": "latin26",
      "shift": 0,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 1,
      "train_matches": 1,
      "hold_matches": 3
    },
    {
      "alphabet": "latin26",
      "shift": 2,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 3,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 4,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 5,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 6,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 7,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 8,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 9,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 10,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 11,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 12,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 13,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 14,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 15,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 16,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 17,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 18,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 19,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 20,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 21,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 22,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 23,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 24,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "latin26",
      "shift": 25,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 0,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 2,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 3,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 4,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 5,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 6,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 7,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 8,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 9,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 10,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 11,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 12,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 13,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 14,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 15,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 16,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 17,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 18,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 19,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 20,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 21,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 22,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 23,
      "train_matches": 0,
      "hold_matches": 0
    },
    {
      "alphabet": "no_w25",
      "shift": 24,
      "train_matches": 0,
      "hold_matches": 0
    }
  ],
  "negative": {
    "date": "18890428",
    "plain_print": "ec m p r bourse ou pourrai t voir",
    "shift1_no_w": "db l o q antqrd nt ontqqzh s unhq"
  },
  "unresolved": {
    "date": "18860415",
    "printed_segment": "kf",
    "decoded": "je",
    "status": "two letters insufficient; no new decryption"
  },
  "sha256": {
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1884/18840303-ArH.jpg": "16c175d3e28af2eb43a4206347422f27b1a6aadffa0bb6800771b13d4345aac6",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1884/18840308-ArH.jpg": "e168f3776094bef9d940752be7ba9a9b16539f7c47db6d408485701c63f66b53",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1888/18880102-ArH.jpg": "e922a434934497014321c38bcb5e585f77bc802ca79bc68053c656ebb34190b6",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1888/18881207-ArH.jpg": "aee3d939e022b4a025535e4d8a0faf2f7980ec5ab10e00749ed2162a9c0d4f25",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1889/18890409-ArH.jpg": "083075966987a5b3e98aa9561d908f95515004d2484ff9b921f1c68bcdca5e59",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1890/18900816-ArH.jpg": "41c2adda81d3cd052adeb190373304b5bca86e22b8b2a95007feda6e352fa506",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1889/18890428-ArH.jpg": "8f2799c88ae608c5aad4b480f1c995276bfed39befa94399df1c848137ccafc6",
    "/mnt/sdcard/Download/Figaro/01_Cryptogrammes/1886/18860415-ArH.jpg": "34d688778be2528ec0201070d17570c02ae2f31e0b19b83adc4a7b3497dece44"
  },
  "limits": "Known catalogue family 9A. Segments selected by visible mixed format and known historical clear, no blind discovery; supports actual later reuse and contradicts a permanent universal ban. No new key or confirmed ad."
}
```

### experiments/chatgpt_duckett14_supplement.json

```json
{
  "target_ocr_unverified": "En amour, elle était idiote",
  "comparisons": [
    {
      "identifier": "bub_gb_Pg87AAAAcAAJ",
      "printed_year": 1833,
      "volume": "X",
      "publisher": "Belin-Mandar",
      "metadata_year": "1832",
      "page": 236,
      "number_position": "center",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.n4.title-test.jpg",
        "sha256": "fe26ed837ce3dd3a81747dd2ac9cb53e5022e7b33ffcbe0d738d68c6788c92eb",
        "pixels": [
          1527,
          2500
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p236.jpg",
        "sha256": "0a985ed734aa82bef2c1fd249de7571d22797f0a203919b9eb43ff45c5f6dd6e",
        "pixels": [
          1543,
          2500
        ]
      },
      "url": "https://archive.org/download/bub_gb_Pg87AAAAcAAJ/page/236/mode/1up",
      "right_column_line_4": "la condition de faire prêcher l’Évangile",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_Pg87AAAAcAAJ",
      "printed_year": 1833,
      "volume": "X",
      "publisher": "Belin-Mandar",
      "metadata_year": "1832",
      "page": 237,
      "number_position": "center",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.n4.title-test.jpg",
        "sha256": "fe26ed837ce3dd3a81747dd2ac9cb53e5022e7b33ffcbe0d738d68c6788c92eb",
        "pixels": [
          1527,
          2500
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p237.jpg",
        "sha256": "ee2fd12d0718e6c5490380e5ec0a7e3bb66093321a2ffe9957c8c9a1692f750c",
        "pixels": [
          1543,
          2500
        ]
      },
      "url": "https://archive.org/download/bub_gb_Pg87AAAAcAAJ/page/237/mode/1up",
      "right_column_line_4": "mites de leurs territoires respectifs. Ces",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_Pg87AAAAcAAJ",
      "printed_year": 1833,
      "volume": "X",
      "publisher": "Belin-Mandar",
      "metadata_year": "1832",
      "page": 238,
      "number_position": "center",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.n4.title-test.jpg",
        "sha256": "fe26ed837ce3dd3a81747dd2ac9cb53e5022e7b33ffcbe0d738d68c6788c92eb",
        "pixels": [
          1527,
          2500
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_Pg87AAAAcAAJ.p238.jpg",
        "sha256": "6236e829f8d62b96135927cd56f132bb9c7a85329e2af818f30d2bbbdb13f5a9",
        "pixels": [
          1540,
          2500
        ]
      },
      "url": "https://archive.org/download/bub_gb_Pg87AAAAcAAJ/page/238/mode/1up",
      "right_column_line_4": "sulaires consistaient particulièrement",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_8cAFAAAAQAAJ",
      "printed_year": 1854,
      "volume": "VII",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 236,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.n8.title-test.jpg",
        "sha256": "dc6cc1aa5f9cd4ccbb690e6a6307a9d38c448934022c873bed27f3674d405fe4",
        "pixels": [
          2500,
          3744
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p236.jpg",
        "sha256": "a2a74e50891656d1c0af73a5f158fbebdb1596e684c0c88c4096090d0739ea75",
        "pixels": [
          2500,
          3919
        ]
      },
      "url": "https://archive.org/download/bub_gb_8cAFAAAAQAAJ/page/236/mode/1up",
      "right_column_line_4": "fréquemment les eaux pour se répandre en grande abondance",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_8cAFAAAAQAAJ",
      "printed_year": 1854,
      "volume": "VII",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 237,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.n8.title-test.jpg",
        "sha256": "dc6cc1aa5f9cd4ccbb690e6a6307a9d38c448934022c873bed27f3674d405fe4",
        "pixels": [
          2500,
          3744
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p237.jpg",
        "sha256": "b7d2be6f88638bd796c6f48de3fc54e2f1d2640bbe287dee6a34b87bd0cd966d",
        "pixels": [
          2500,
          3919
        ]
      },
      "url": "https://archive.org/download/bub_gb_8cAFAAAAQAAJ/page/237/mode/1up",
      "right_column_line_4": "se sentir trop à l’étroit dans l’étude enfumée de son père,",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_8cAFAAAAQAAJ",
      "printed_year": 1854,
      "volume": "VII",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 238,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.n8.title-test.jpg",
        "sha256": "dc6cc1aa5f9cd4ccbb690e6a6307a9d38c448934022c873bed27f3674d405fe4",
        "pixels": [
          2500,
          3744
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_8cAFAAAAQAAJ.p238.jpg",
        "sha256": "36d5002c3723e79a1d8da26bb3bcaea20bbdcc03ea33bdc01e28a94b39a53b0d",
        "pixels": [
          2500,
          3919
        ]
      },
      "url": "https://archive.org/download/bub_gb_8cAFAAAAQAAJ/page/238/mode/1up",
      "right_column_line_4": "et qui malheureusement trouva de l’écho jusqu’au sein de",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_3r8FAAAAQAAJ",
      "printed_year": 1853,
      "volume": "I",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 236,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n14.title-test.jpg",
        "sha256": "84f9a92080fe8205a264757620ca17feb1a23eb894c281956c6fbc8e88f8eca4",
        "pixels": [
          2500,
          3756
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p236.jpg",
        "sha256": "7ea74e41bff4473f3ea8bfb7d1a73ab5bd22b1063975a0d2551792041aec3c6d",
        "pixels": [
          2500,
          3788
        ]
      },
      "url": "https://archive.org/download/bub_gb_3r8FAAAAQAAJ/page/236/mode/1up",
      "right_column_line_4": "statue de Pallas, l’en arracha par les cheveux, et se livra",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_3r8FAAAAQAAJ",
      "printed_year": 1853,
      "volume": "I",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 237,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n14.title-test.jpg",
        "sha256": "84f9a92080fe8205a264757620ca17feb1a23eb894c281956c6fbc8e88f8eca4",
        "pixels": [
          2500,
          3756
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p237.jpg",
        "sha256": "e743ef2988d9bf708efbc0e16b2f215ed8c991eeb63a19068d240209a6204a6b",
        "pixels": [
          2500,
          4081
        ]
      },
      "url": "https://archive.org/download/bub_gb_3r8FAAAAQAAJ/page/237/mode/1up",
      "right_column_line_4": "donna les plus grands soins à l’administration de ses États.",
      "exact": false,
      "contains": false
    },
    {
      "identifier": "bub_gb_3r8FAAAAQAAJ",
      "printed_year": 1853,
      "volume": "I",
      "publisher": "Comptoirs de la direction et Michel Lévy frères",
      "metadata_year": "1853",
      "page": 238,
      "number_position": "outer",
      "title": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.n14.title-test.jpg",
        "sha256": "84f9a92080fe8205a264757620ca17feb1a23eb894c281956c6fbc8e88f8eca4",
        "pixels": [
          2500,
          3756
        ]
      },
      "source": {
        "file": "experiments/duckett14_supp/bub_gb_3r8FAAAAQAAJ.p238.jpg",
        "sha256": "a7c450bdf9fbea8019adcb6b44118e06ffa805195b29f7ae77b100e27e143db0",
        "pixels": [
          2500,
          3788
        ]
      },
      "url": "https://archive.org/download/bub_gb_3r8FAAAAQAAJ/page/238/mode/1up",
      "right_column_line_4": "de la ville et son état de presque entière destruction, a dé-",
      "exact": false,
      "contains": false
    }
  ],
  "exact_matches": 0,
  "contains_matches": 0,
  "failed_volume": {
    "id": "bub_gb_SyVCAAAAcAAJ",
    "reason": "page/236,237,238 unavailable (HTTP 404); no comparison"
  },
  "figaro_ia_query": {
    "file": "experiments/duckett14_supp/figaro-ia-search.json",
    "sha256": "4d5a04af0d59131c58de0a570f46ea9e4582cc1bab97a40cb33c820e745bbc67"
  },
  "limits": "Manual transcription of fourth printed body line, not arbitrary line resegmentation. No access to original May 30 response. Adjacent pages are error controls, not independent messages. No exclusion beyond inspected lines and no proof of a joke."
}
```

### experiments/chatgpt_swift14_dating.json

```json
{
  "advertisement_date": "1887-04-24",
  "entries": [
    {
      "date": "1887-03-19",
      "issue": 12,
      "page": 176,
      "number": 2663,
      "publisher": "Hachette et Cie",
      "title": "Voyages de Gulliver à Lilliput, à Brobdingnag et au pays des Houyhnhnms",
      "description": "Nouvelle édition, in-18 jésus, VIII-269 p., 57 vignettes, 2 fr. 25, Bibliothèque rose illustrée",
      "cover": {
        "leaf": 480,
        "file": "experiments/swift14_supp/biblio1887.n480.jpg",
        "sha256": "b01f6f588c5190c8962f6c8d256352938094dcf50cc9eb42fd14cd63eebc1727",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n480/mode/1up"
      },
      "entry": {
        "leaf": 491,
        "file": "experiments/swift14_supp/biblio1887.n491.jpg",
        "sha256": "81db8432ef1a304bee2ff4f269ead34de3e37ba46a54e70b1553bf4dc873d840",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n491/mode/1up"
      }
    },
    {
      "date": "1887-07-23",
      "issue": 30,
      "page": 446,
      "number": 6680,
      "publisher": "Gautier",
      "title": "Voyage de Gulliver à Brobdignac",
      "description": "In-8, 32 p., Nouvelle bibliothèque populaire à 10 cent.",
      "cover": {
        "leaf": 753,
        "file": "experiments/swift14_supp/biblio1887.n753.jpg",
        "sha256": "d1400c237b3007d8e6707bafd35735cd72007510616e4b6166bc475ed404b9df",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n753/mode/1up"
      },
      "entry": {
        "leaf": 762,
        "file": "experiments/swift14_supp/biblio1887.n762.jpg",
        "sha256": "27e0a790d671ba358728ba99301169815613b005d0393646d40ccbd64a64c74a",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n762/mode/1up"
      }
    },
    {
      "date": "1887-07-23",
      "issue": 30,
      "page": 447,
      "number": 6681,
      "publisher": "Gautier",
      "title": "Voyage de Gulliver à Lilliput",
      "description": "In-8, 32 p., Nouvelle bibliothèque populaire à 10 cent.",
      "cover": {
        "leaf": 753,
        "file": "experiments/swift14_supp/biblio1887.n753.jpg",
        "sha256": "d1400c237b3007d8e6707bafd35735cd72007510616e4b6166bc475ed404b9df",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n753/mode/1up"
      },
      "entry": {
        "leaf": 763,
        "file": "experiments/swift14_supp/biblio1887.n763.jpg",
        "sha256": "ccf27e61dab4c6b3c64739625444910e2105764fb332b0d00d8e94430fc87479",
        "pixels": [
          4267,
          5776
        ],
        "url": "https://archive.org/download/BibliographieDeLaFrance1887Part1/page/n763/mode/1up"
      }
    }
  ],
  "ocr_sha256": "f5c6ffafd6cd4f4c71a2b391eccfce4733d1a8ff16aa93125994e26586dedac3",
  "ocr_ducret_context": [
    "  M.  Ch.  M.  Limou- \nsin. Suivi  du  Happort  de  la  commission,  par  Leon \nDucret,  et  du  vote  de  la  Chambre.  In-18,  67  p. \nParis,  imp.  Duruy.  (10  no"
  ],
  "limits": "Registration dates, not exact first sale dates. Hachette is not demonstrated to be Ducret. Gautier registrations after advertisement do not establish nonexistence before registration. No annotated specimen, no extraction of dotted letters. OCR non-hit cannot exclude Ducret."
}
```
