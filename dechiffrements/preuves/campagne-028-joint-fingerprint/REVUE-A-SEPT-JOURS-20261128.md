# V 1896 — sept jours dans l'alphabet A et témoin AKO

Revue et calcul du 28 novembre 2026. **Statut : clé temporelle partielle conditionnelle, non déchiffrement lexical.** Le préenregistrement `PREREGISTER-AKO-MONDAY-20261128.md` a été publié au commit `7993ee9bfb948826e0fd6e3258b8775ffed62d0c` **avant la nouvelle inspection de l'image** `18960811b-V.jpg`. La transcription `Ako` et la date 11 août 1896 étaient déjà connues du TSV original, donc la vérification n'est pas aveugle quant à la présence du groupe.

## Code à sept positions fondé sur la série B indépendante

La série numérique B utilise les consonnes `BCDFGJKLMNPRSTVXZ`. Les six premiers préfixes des messages A, `ABO ACO ADO AFO AGO AJO`, correspondent aux six premières consonnes dans cet ordre. Leur correspondance avec le jour de semaine, observée sur les annonces publiées, est `ABO=mardi, ACO=mercredi, ADO=jeudi, AFO=vendredi, AGO=samedi, AJO=dimanche`. La septième consonne est **K**, donnant la prédiction **`AKO = lundi`**, sans modifier la règle pour satisfaire un mot attendu.

L'annonce `18960811b-V.jpg` montre matériellement en première position **« V Ako larco driso apo flero cagro drivo drizo mizo larvo larmo que pourrais et larzo. V. »**; la date d'édition est **mardi 11 août 1896**. L'hypothèse A-index-journalier interpréterait `AKO` comme **lundi 10 août**, antérieur d'un jour. La date de rédaction ou de dépôt n'a pas été constatée par une pièce indépendante. **On ne peut donc pas affirmer que le message a effectivement été écrit le lundi.**

| Fac-similé contrôlé | Octets | SHA-256 |
|---|---:|---|
| `1896/18960811b-V.jpg` | 38 604 | `836ce55f6c04b177aec57f7da2da1f510ef19df0a86907a7238ee159d0fba745` |

L'image a été ouverte visuellement, sans OCR comme validation. Les fichiers sources V/A16, VTA et catalogues n'ont pas été modifiés.

## Test sur toute la sélection et deux modèles concurrents

Script `v_weekday_seven.py` sur GitHub Actions `46154988207` (success), source gelée `v-corps-source-20261128.tsv`, **12 965 octets**, SHA-256 `3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8`, sortie intégrale `v-week7-results-46154988207.json` archivée au commit `ce121357e7788c5ea2e7bc465ff07f9d744d4180`.

Parmi les 54 annonces V, **44** possèdent l'un des sept préfixes en position initiale. En comparant chaque code au jour de **publication**, les écarts minimaux non négatifs sont :

| Écart entre jour codé et publication | Nombre d'annonces |
|---|---:|
| 0 jour | 39 |
| 1 jour | 4 |
| 3 jours | 1 |

Les cinq décalages exacts sont :

| Annonce publiée | Code initial | Jour que prédirait le code | Retard conditionnel |
|---|---|---|---:|
| 11 août 1896 (mardi) | AKO | lundi 10 août | 1 jour |
| 15 septembre 1896 (mardi) | AGO | samedi 12 septembre | 3 jours |
| 30 septembre 1896 (mercredi) | ABO | mardi 29 septembre | 1 jour |
| 3 octobre 1896 (samedi) | AFO | vendredi 2 octobre | 1 jour |
| 4 octobre 1896 (dimanche) | AGO | samedi 3 octobre | 1 jour |

La **règle stricte** « code = jour de publication » est contredite par ces cinq témoins, dont les quatre exceptions de septembre/octobre déjà matériellement vérifiées. La règle concurrente « code = jour de rédaction/d'émission » rendrait tous ces cas compatibles avec des délais allant de 0 à 3 jours, mais **n'est pas démontrée**, car aucune date indépendante de rédaction n'est actuellement connue. La construction du retard minimal modulo sept sur des données déjà consultées est une interprétation rétrospective, non une prédiction aveugle. Un autre modèle de compteur cyclique reste possible et n'est pas écarté par ces résultats.

Il ne faut pas interpréter le groupe `AGO` **interne** de V/A16 (`FRATA ATT AGO MIVO`) comme une date sans démontrer que l'opérateur temporel s'applique ailleurs qu'en tête d'annonce. Les groupes FRATA/DRIZO/FLEBO et les fragments ATT/MIVO ne reçoivent aucun clair supplémentaire par ce test.

## Transfert futur réellement falsifiable

Sur un fac-similé authentique extérieur aux 54 V, **avant lecture du contexte clair et de la date de transmission**, appliquer exactement cette table aux sept préfixes en première position. Prédire le jour de publication si le modèle strict est adopté, ou le jour de dépôt si la preuve historique indépendante existe. Inclure les contre-exemples plutôt que les modifier. Une date de rédaction/expédition attestée indépendante serait le meilleur témoin de confirmation.

CPU utilisateur GitHub Actions 0,02 s, RSS maximal **17 992 Kio**. Confiance élevée : présence matérielle de `AKO`, concordances de calendrier du corpus et relation alphabétique A/B. Confiance insuffisante : sens exact du jour codé, causalité des délais, identification du répertoire et nouvelle traduction. **Catalogue 295 conservé.**
