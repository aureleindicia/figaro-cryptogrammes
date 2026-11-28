# Campagne 028 — clôture négative des quatre clés additives candidates, après contrôle de la totalité des neuf codes de 1886-07-21

Date 28 novembre 2026. **Résultat négatif littéral, non une réfutation universelle de Brachet.** Les quatre clés `21543, 21544, 21547, 21550` avaient été sélectionnées rétrospectivement parmi **264** offsets survivants avec les pages Brachet 276–277. Pour éviter un nouvel ajustement opportuniste, les prédictions des autres codes ont été gelées avant les inspections successives, puis chacune des **36 entrées** des neuf codes significatifs a été relue sur les fac-similés de l'édition Brachet **Garnier 1851** (`b6NAAAAAcAAJ`).

### Chronologie de la gelée et des témoins

- Gel des quatre clés et de `70119` : commit `fa49e2fe53c22b4757a66a7f280f4083a47370e6`, image page 281 ouverte après gel (TIÈDE/TIC/THÈSE/THÉSAURIS-).
- Gel de `64835/43802` : même commit. Leurs pages originales **237 et 77** ont ensuite été acquises publiquement et contrôlées directement, sans OCR comme preuve.
- Gel indépendant des **deux codes répétés `38101` (deux occurrences) et `34202` (trois occurrences)** du 31 juillet : commit `925c843783ad3cb9a5a0ce63f6e827e5eb97ecd9`. Les pages 38–39 et 6 ont été contrôlées après gel.
- Gel des **cinq codes significatifs restants** du 21 juillet : commit `cafad7c1be22e4c5099bb3cc4bdb9a0ae65c8512`. Les pages 18–19, 105, 187, 197, 236–237 ont été consultées après ce gel. Les pages 17, 103, 110, 186, 190, 235 et 240 ont servi de localisateurs de plages, pas de preuve de lecture pour les numéros cherchés.
- Original du Figaro `18860721-90.jpg` déjà contrôlé ; son contexte explicite est `... 64835 av. 2. 43802 ; 47108 20 23 24 28.30? 35742.57908 64821 surt.59019. j 69536 qu.3019. v 9129 1023 d m.70119.`. Les groupes sont **séparés par du clair**, de la ponctuation et plusieurs nombres à quatre chiffres non interprétés dans le présent test. **La liste ci-dessous n'est pas une phrase continue.**

### Les neuf lectures en ordre des codes significatifs

| Code authentique | Clé 21543 | Clé 21544 | Clé 21547 | Clé 21550 |
|---|---|---|---|---|
| `64835` | PUNCH | PUNAISE | PUN- (préfixe) | PULVÉRISATION |
| `43802` | CULPABILITÉ | CULOTTER | CULOT | CULÉE |
| `47108` | EIG- (préfixe) | EI- (préfixe) | EH- (préfixe) | ÉGYPTIEN-ENNE |
| `35742` | ARGU- (préfixe) | ARGOUSIN | ARGOT- (préfixe) | ARGILE |
| `57908` | MARBRIÈRE | MARBRIER | MARBRÉ | MARBR- (préfixe) |
| `64821` | PULMONIQUE | PULMONIE | PULLUL- (préfixe) | PUISSANT |
| `59019` | MONTRE | MONTR- (préfixe) | MONTÉE | MONTANT |
| `69536` | SURANNÉE | SURANNÉ | SURABONDANT | SUPRÊME |
| `70119` | TIÈDE | TIC | THÈSE | THÉSAURIS- (préfixe) |

Toutes les lignes numérotées ont été identifiées dans les fac-similés, **au moins deux entrées préfixes incompletès par clé** (21547 en fournit quatre). Les quatre suites de mots effectivement imprimés dans le dictionnaire ne donnent **aucun passage littéral cohérent** dans leur environnement d'abréviations du Figaro. La simple existence d'un mot-source au numéro calculé a une **valeur discriminante presque nulle**, puisque le Brachet original possède une numérotation dense sur l'alphabet des cinq chiffres 1–9. Le texte effectivement représenté est donc la contrainte importante, pas la concordance numérique tautologique.

### Test interannonce préenregistré sur les codes répétés du 31 juillet

Les quatre clés, sans changement, donnent aussi les huit lectures physiques suivantes :

| Clé | `38101`, deux occurrences | `34202`, trois occurrences |
|---|---|---|
| 21543 | 16558 BOUTOIR | 12659 ADVERBIAL |
| 21544 | 16557 BOUTISSE | 12658 ADVERBE |
| 21547 | 16554 BOUTE-SELLE | 12655 ADULATIQUE (?) lecture matérielle à graphie incertaine |
| 21550 | 16551 BOUTEILLE | 12652 ADULER |

Ce sont deux codes distincts réellement répétés, donc **deux** entrées-source à confronter, et non cinq témoins indépendants. La transcription du `12655` reste marquée incertaine, sans la corriger. Aucune des quatre combinaisons n'établit un texte cohérent : par exemple `... j. 4513 38101 même 34202` ne se résout pas naturellement en `... BOUTOIR même ADVERBIAL`, `... BOUTISSE même ADVERBE`, `... BOUTE-SELLE même ADULATIQUE` ou `... BOUTEILLE même ADULER` sans inventer des expansions non attestées.

### Certificats et provenance

Transcriptions des 36 entrées (9 codes × 4 clés), **SHA-256 et tailles page par page** dans `brachet-20261128-complete-nine-physical-keys.tsv`, commit `5b5242b07073f63db1f406285f3d9f264ac4643a`. Les seize premières prédictions des deux autres codes de juillet sont également dans `brachet-20261128-preregistered-diplomatic-controls.tsv`, commit `809134544ac976107a2aeddbafe77c84d837c04d`.

Le vérificateur froid indépendant `numeric_complete_nine_verify.py`, CI **`46162965218` réussie**, assure pour **36/36** lignes la conformité des numéros-source aux clés gelées et le rechiffrement exact `(S+k)%100000=C` ; il vérifie aussi les deux codes répétés du 31 juillet, les 264 clés du test d'origine et le nombre de préfixes. Archives : `numeric-complete-nine-results-46162965218.json`, commit `b2eb148f7064856c4875c2128c4e34fe67c0295f`. CPU utilisateur **0,02 s**, RSS maximale **17 500 Kio** sur GitHub Actions. Fichier TSV de preuve **4 207 octets**, SHA-256 `020f71bf5241355a9710594a64b8351fc4f68744dfd006a93ff4fa302aa0f307`.

Images locales exactes et hachées, entre autres :
- Page 77 : **71 234 octets**, SHA-256 `732e3962427e8b9495a24bfde2fa3128bdd2965a4ed06daa752f62d8cfbfc2d6`.
- Page 237 : **74 564 octets**, SHA-256 `c33fb172166ee5d563bcf70bb850efce02a9edb4f454a3947069b7f77a7e1f4b`.
- Page 105 : **74 180 octets**, SHA-256 `dffb1ec96d58998603cee3c5d163ac08c9fbf5c881c92b1ab0fd68b9c753ec0c`.
- Page 187 : **82 353 octets**, SHA-256 `a3fdc8683f48e869e40b64b4110c26d8ee4959ebb77f9669a4bb7f86e62b93f7`.
- Page 197 : **79 252 octets**, SHA-256 `0367ce783fe695b63b2febabd1049bce0acf35c14ecf3f0b2ff96d6043385c14`.

La chaîne de préenregistrements n'est **pas** une validation aveugle complète, car la famille du livre et les clés avaient été choisies rétrospectivement et les contextes du journal étaient connus. Les pages ont néanmoins fourni une preuve indépendante de l'**identité matérielle des mots de dictionnaire** prévus, et surtout une **contre-épreuve textuelle négative**.

### Portée scientifique et décision

**Déconseillé après contre-indices matériels** : interpréter les quatre clés `21543/21544/21547/21550` comme des traductions directes à un seul mot par code, avec une clé inchangée sur les neuf groupes du 21 juillet et sur les deux groupes répétés du 31 juillet. La grammaticalité faible et les préfixes multiples sont des contre-indices, non une contradiction arithmétique.

**Toujours ouverts** : les 260 autres clés sans lecture complète, les dérivations documentées du dictionnaire, les changements de clé explicitement signalés, les systèmes de coordonnées, les renvois et tout mécanisme où les préfixes ont une fonction attestée ou plusieurs codes se combinent en un mot. Il ne faut pas transformer le présent échec de quatre clés rétrospectivement sélectionnées en exclusion universelle de Brachet ou du chiffrement numérique.

**Aucun passage authentiquement déchiffré**, aucune augmentation du catalogue de **295**, aucun changement de `lectures.jsonl`, des exclusions VTA ou des réservations.
