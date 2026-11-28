# Addendum — certification persistante incrémentale (28 novembre 2026)

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46118563040
- Run : `46118563040`
- Job : `140897753795`
- Commit exact testé : `865022c0a1a88036169f8a6a776ab3a214e8ee93`
- Branche isolée : `mix25l-v6-certification-20261128`
- Environnement : GitHub Actions, Ubuntu, CPython 3.12.16
- Conclusion observée : `success`

Cette itération reprend les modifications locales postérieures au commit v6 précédent, les isole sur une nouvelle branche et ajoute la certification terminale persistante. Le chemin `EnumeratedUV.batch()` traite maintenant explicitement l'état `certifying` et ne signale la fin qu'après la dernière page du certificat. Les pages de certificat sont lues en flux, sans concaténation en une liste globale. La validation indépendante distingue l'existence d'un témoin numérique de son choix concret par le solveur ; elle vérifie ensuite l'arithmétique et la couverture du témoin conservé. Les témoins physiques restent comparés exactement à l'oracle indépendant.

## Suites exécutées sur le commit ci-dessus

- MIX25j : 1 260 cas.
- MIX25k : 140 cas.
- MIX25l coefficientiel : 72 cas.
- MIX25l translations/fibres physiques : 96 cas.
- Associations physiques partagées : 72 cas, 1 587 solutions.
- Pagination JSON : 12 cas, 1 448 solutions, 6 998 checkpoints intermédiaires.
- `miss + 1`, répétitions de codes, budget d'omissions, association globale négative et rejet de faux terminaux re-scellés : PASS.
- Reprise froide au milieu de la certification terminale avec un nouveau solver/store, puis vérification des pages et matérialisation du résultat : PASS.
- Lecture des pages de certificat en flux : PASS dans la suite intégrée.

## Empreintes du code exact testé

| Fichier | SHA-256 | Octets |
|---|---|---:|
| `chatgpt_mix25l_uv.py` | `9ece85afee031cb8c4bdf24ce77e15bfdcd1bfee229432c215643c163d805225` | 57577 |
| `test_mix25l_uv.py` | `cab8a25b0be49146255c4384daf67da920cc800489c302296f5c61a2c8a31ec7` | 23067 |

## Limites restantes

Ce PASS est limité aux suites synthétiques du workflow. Il ne certifie pas encore la pagination à échelle corpus de tous les catalogues/références et métadonnées, les budgets cumulatifs globaux, la résistance exhaustive aux curseurs arbitrairement re-scellés dans toutes les phases, toutes les transformations adversariales, la migration/reprise de checkpoints émis par les codecs antérieurs, ni l'intégration des gateways et du scheduler. Le stockage des index de pages et certains catalogues de références restent des métadonnées en mémoire. Aucun calcul scientifique Android n'a été exécuté. `main` et le catalogue des 295 déchiffrements confirmés restent inchangés.

---

# MIX25l / MIX25k — résultats distants v6

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46117326826
- Run : `46117326826`
- Job : `140893952503`
- Commit exact testé : `a2394530fe739e22064b7e44ffc0073b30d23203`
- Environnement : GitHub Actions, Ubuntu, CPython 3.12.16
- Conclusion observée : `success`

## Suites exécutées

- MIX25j : 1 260 cas d'oracle d'offsets, témoins, plafonds et contrôle de portée.
- MIX25k : 140 cas de divisibilité, coefficients signés, reprise, garde et intégrité.
- MIX25l coefficientiel : 72 cas, comparaison exacte à l'oracle fini indépendant.
- MIX25l physique : 96 cas, égalité des translations et fibres.
- MIX25l associations physiques partagées : 72 cas et 1 587 solutions exactes.
- Pagination JSON : 12 cas, 1 448 solutions et 6 998 checkpoints intermédiaires sérialisés/revalidés.
- Contrôles `miss + 1`, répétitions de codes, budget d'omissions, association globale négative et faux terminaux re-scellés : PASS.
- Reprise froide de l'index : buckets de projections immuables SHA-256, reprise par nouvel objet `Blocks`/solver : PASS.
- Index de projections paginé : pages triées et scindées sur 96 coordonnées, reprise froide au milieu de l'index par une nouvelle instance : PASS.
- Reprise froide des facteurs : translations et fibres conservées en blocs immuables, références seules dans le checkpoint, puis matérialisation contrôlée pour `result()` : PASS.
- Associations globales : curseur mixed-radix sérialisable ; les reprises relisent seulement les traductions/fibres sélectionnées au lieu de reconstruire tout le produit à chaque page : PASS.
- Intégrité après certification : corruption d'un bloc de traduction après un premier résultat certifié rejetée lors du second accès : PASS.
- Faux curseur re-scellé : augmentation de `row` sans bucket correspondant rejetée : PASS.
- Base étendue : 96 coordonnées, huit codes distincts, coefficients copremiers non unitaires `(7, 11)` ; égalité exacte entre alternatives paginées et oracle physique indépendant : PASS.

## Empreintes du code testé

Valeurs calculées par `hashlib.sha256` sur le runner, sur le contenu exact du commit ci-dessus :

| Fichier | SHA-256 | Octets |
|---|---|---:|
| `chatgpt_mix25l_uv.py` | `b3ac171e491048c2ac0fce87f059e8f5ba2f46f8c1f2f1bd00dff84b8cb3b6c7` | 49323 |
| `test_mix25l_uv.py` | `617c903b42e53285c62baa0464433d18f04a586eca632d8bdf12025f5773ddbd` | 21667 |
| `chatgpt_mix25d_store.py` | `b25e50d9a99c1eb3d5c99809e3047f2c6d182ee21423e7eb6c8e39f313841a51` | 6350 |
| `chatgpt_mix25k_numeric.py` | `41b97c42f3989be92dd303aa9d7487a266c0fee53231743c526d3360f2e457ec` | 12934 |
| `chatgpt_mix25j_physical.py` | `85ec91516a671d8e54b8dd262b208b50fe92f983a6aa022efc9ff2b4dcaf6d3d` | 5989 |
| `chatgpt_mix25h_radix.py` | `866ff0f11c5ea199e0b888242e021ffd5c58c95c49eaf8d9bf48b273e1adff42` | 7330 |
| `run_tests.py` | `69c0d41539a3569ceab235644dfde9b099018f6b4d47322a1d1bd4d8984940d6` | 441 |

## Limites non levées

Ce succès valide uniquement les suites synthétiques et domaines finis ci-dessus. Il ne démontre toujours pas : certificat terminal externe indépendant vérifiable à froid sans rejouer la recherche ; pagination du catalogue de références et des métadonnées de fibres/alternatives à échelle corpus ; budgets cumulés globaux sur très grandes bases ; validation intégrée des gateways c/d/e/f/i ; scheduler sur capteur réel ou stockage Android ; ni aucune clé historique. L'index de références et les références d'alternatives restent des métadonnées en mémoire. Le dossier `v6` est une branche candidate isolée, pas une publication sur `main`. Aucun catalogue ni compteur de 295 déchiffrements confirmés n'a été modifié.

## Extension de l'oracle long signé — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46118780433
- Run : `46118780433`
- Job : `140898427484`
- Commit exact testé : `ed718c3eb228d675e3f8f99a57254e6c52a2e6db`
- Conclusion : `success`

Le test de reprise froide de l'index paginé a été étendu à 96 coordonnées pour les quatre couples copremiers non unitaires `(7,11)`, `(7,-11)`, `(-7,11)` et `(-7,-11)`. Chaque cas construit des codes positifs via translation, interrompt l'indexation après 48 coordonnées, reprend avec un nouveau solver et un nouveau `Blocks`, puis compare exactement les facteurs matérialisés à `oracle_physical()`.

SHA-256 du test étendu : `85cf5b5c6e17ec4d620b07d308d431a8653ad04bdd7c0fff399ddf6452c7f5d4` (23 277 octets). Le moteur testé reste identique : `9ece85afee031cb8c4bdf24ce77e15bfdcd1bfee229432c215643c163d805225` (57 577 octets).

Ce résultat renforce la couverture des signes et coefficients copremiers non unitaires, mais ne couvre pas à lui seul tous les cas adversariaux de la demande globale.

---


## Validation mathématique du curseur d'ancres — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46119023055
- Run : `46119023055`
- Job : `140899191605`
- Commit exact testé : `b9f6f2e6256999761c1f175052124b2b5c3bd902`
- Conclusion : `success`

Le curseur `factor_page()` est maintenant contrôlé contre l'ensemble exact des offsets produits par le préfixe d'ancres déjà parcouru. Une reprise froide reconstruit cet invariant une fois ; les validations suivantes du même solver réutilisent le préfixe vérifié et ne recalculent que les nouvelles ancres. `factor_page()` valide aussi directement tout état de reprise fourni, au lieu de compter uniquement sur son appelant. Un test forge un checkpoint d'ancres re-scellé, le fait rejeter par une instance déjà chaude puis par une nouvelle instance froide.

SHA-256 du moteur : `d1acbf4edffd42d0bb77c937a60c631a3630c38f75e995ef34cf9229877d79be` (58 901 octets). SHA-256 des tests : `1d2476e8e05d03eb55716435f51959c9afc1f9f5c08cd37eb213d7aacb2ee565` (24 329 octets).

Cette vérification couvre le curseur d'ancres de la pagination des facteurs. Elle ne constitue pas encore une certification de tous les curseurs, index et répertoires à échelle corpus.

---


## Curseur global d'associations vérifiable à froid — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46119692723
- Run : `46119692723`
- Job : `140901248614`
- Commit exact testé : `e16cf3c92733ca859eb46c0804629f6cd29d68ae`
- Conclusion : `success`

Le curseur mixed-radix de `shared_page()` est lié à un hash roulant de chaque ordinal traité, y compris les ordinals sans association valide. Une reprise froide recalcule ce préfixe une fois et le compare ; une instance chaude conserve uniquement le dernier état vérifié, en mémoire bornée. Les radices sont recalculés depuis les alternatives/fibres référencées puis comparés exactement au checkpoint. La validation des checkpoints pending appelle aussi ce contrôle sans avancer le curseur.

Les tests re-scellent volontairement un curseur avancé et un répertoire de radices modifié, puis vérifient leur rejet par une instance chaude et une instance froide. Les suites d'égalité oracle/pagination/reprise restent PASS.

SHA-256 du moteur : `40c531b0e45b0d1653e233f50b4c04ba30ad5597399fc322eba17edb4c7c6daa` (59 966 octets). SHA-256 des tests : `b9372e6378d1e5aea2514d42578c56f893ece151a965d25b5f46cee83a387614` (26 179 octets).

Le contrôle froid réénumère le préfixe des associations, pas la recherche coefficientielle. Il ne prouve toujours pas la pagination à échelle corpus de toutes les métadonnées ni les budgets globaux.

---


## Interruptions de garde et reprise exacte — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46119804063
- Run : `46119804063`
- Job : `140901597316`
- Commit exact testé : `8de9a19be135dcfb0d2fb748cd9fd20bfab0e3da`
- Conclusion : `success`

Les tests interrompent volontairement `factor_page()` pendant la progression des ancres et la certification terminale pendant la vérification d'un couple. Dans les deux cas, le checkpoint d'entrée reste strictement inchangé ; la reprise à partir de ce checkpoint aboutit ensuite au même résultat certifié. Les tests de reprise froide et de curseurs re-scellés précédemment décrits restent PASS.

SHA-256 du moteur : `40c531b0e45b0d1653e233f50b4c04ba30ad5597399fc322eba17edb4c7c6daa` (59 966 octets). SHA-256 des tests : `1461496bee2713c545926f6f79f073b5ddd28965541282c319cc448f34d07933` (27 434 octets).

---


## Schémas stricts des témoins — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46120002975
- Run : `46120002975`
- Job : `140902215311`
- Commit exact testé : `63d3f8c69e8ef3adb647a9746d5b94aa6d114c7c`
- Conclusion : `success`

Les certificats numériques imposent maintenant des entiers stricts pour `U,V,C`, coordonnées et omissions ; les témoins physiques imposent également des coefficients, codes de fibre et coordonnées entiers. Des témoins contenant des flottants numériquement égaux à des entiers sont rejetés après re-scellement. Les tests d'interruption de garde sur les facteurs et la certification restent PASS.

SHA-256 du moteur : `6d5ac69529408b0b0c3c99f6006986c8191e0573e5f4e2bdae04d4ef11f31f21` (60 593 octets). SHA-256 des tests : `fc3aa2e9d8cc069cf18abfc7b9ae8528df3d0fb7687383a2fa1a5e9cbdc26833` (28 527 octets).

---


## Rejet des témoins non entiers après re-scellement — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46120002975
- Run : `46120002975`
- Job : `140902215311`
- Commit exact testé : `63d3f8c69e8ef3adb647a9746d5b94aa6d114c7c`
- Conclusion : `success`

Les tests re-scellent des témoins numériques contenant une coordonnée flottante égale à un entier, ainsi que des témoins physiques contenant un coefficient ou une coordonnée flottante. Les deux familles sont rejetées par les contrôles de schéma stricts et le certificat terminal indépendant.

SHA-256 du moteur : `6d5ac69529408b0b0c3c99f6006986c8191e0573e5f4e2bdae04d4ef11f31f21` (60 593 octets). SHA-256 des tests : `fc3aa2e9d8cc069cf18abfc7b9ae8528df3d0fb7687383a2fa1a5e9cbdc26833` (28 527 octets).

---


## Validation terminale sans reconstruction répétée du catalogue accepté — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46120380241
- Run : `46120380241`
- Job : `140903359693`
- Commit exact testé : `5bf63e46c1abda0c7e27643b9812954918bf2587`
- Conclusion : `success`

La certification n'alloue plus un dictionnaire complet des témoins acceptés à chaque batch. Elle recherche chaque témoin dans la liste ordonnée par dichotomie, ce qui supprime la reconstruction répétée du préfixe accepté à chaque tranche de certification. Les contrôles de schéma rejettent proprement les enregistrements acceptés mal formés, y compris un témoin `None` re-scellé. Les tests de types stricts et les reprises précédentes restent PASS.

SHA-256 du moteur : `79fb0b7a23a982e23af0126b8919be3feb06a9d598ceb4e375781ccc944132dc` (61 342 octets). SHA-256 des tests : `9526a8489b61c5a2bcb0fada143f038bfaae968348e5c05a65d5a0b77cdebe3b` (29 113 octets).

Limite : la liste des témoins acceptés reste elle-même intégrée au checkpoint ; sa pagination persistante et celle des catalogues de métadonnées ne sont pas encore achevées.

---


## Schéma terminal strict et reprises de test isolées — validation distante

- Commit exact testé : `8492084e37bd015ab2d348019f6ed24522fa6360`
- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46120382015
- Job : `140903364938`
- Conclusion : `success` (28 novembre 2026, 07:16 UTC)

Le validateur terminal exige maintenant des lignes d'acceptation de forme stricte, un curseur de certification entier égal au curseur de recherche, une liste de pages de certificat et une page active vide. Les tests re-scellent des certificats avec témoin accepté absent et curseur flottant ; ils sont rejetés.

Le premier run du durcissement (`2c3187618d0b0dcf82f9c529946a415e8de02c24`, run `46120305030`) a échoué dans le test lui-même : le helper de scellement avait invalidé l'enveloppe du checkpoint réutilisé entre deux mutations de fixture. Le test a été corrigé pour conserver une copie immuable du corps initial, puis chaque falsification est faite sur une copie indépendante. Le moteur n'a pas été modifié entre les deux runs.

Résultats complets du run réussi :
- MIX25j : 1 260 cas.
- MIX25k : 140 cas.
- MIX25l oracle coefficientiel indépendant : 72 cas.
- Translations/fibres physiques : 96 cas.
- Associations physiques partagées : 72 cas, 1 587 solutions.
- Pagination JSON : 12 cas, 1 448 solutions, 6 998 checkpoints intermédiaires.
- Budget `miss + 1`, codes répétés, association globale négative, faux terminaux re-scellés, corruption de pages de certificat et reprises froides : PASS.

Empreintes du code exact exécuté :
- `chatgpt_mix25l_uv.py` : `79fb0b7a23a982e23af0126b8919be3feb06a9d598ceb4e375781ccc944132dc`, 61 342 octets.
- `test_mix25l_uv.py` : `47760aea217c2de66cc1c80f54818bbda88247a62e8fd7e0cc5ee20855b69f35`, 29 177 octets.

Ce run certifie les suites présentes, pas l'intégralité des exigences adversariales et des budgets globaux de la mission.

---


## Validation des témoins acceptés sans copie intégrale par batch — validation distante

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46120380241
- Run : `46120380241`
- Job : `140903359693`
- Commit exact testé : `5bf63e46c1abda0c7e27643b9812954918bf2587`
- Conclusion : `success`

La certification utilise désormais une recherche dichotomique dans la liste acceptée ordonnée, au lieu de reconstruire un dictionnaire de tous les témoins à chaque tranche. Le contrôle de checkpoint rejette aussi explicitement les enregistrements acceptés dont la forme n'est pas une paire valide ou dont le témoin n'est pas un objet. Les attaques de re-scellement couvertes dans les suites restent rejetées.

SHA-256 du moteur : `79fb0b7a23a982e23af0126b8919be3feb06a9d598ceb4e375781ccc944132dc` (61 342 octets). SHA-256 des tests : `9526a8489b61c5a2bcb0fada143f038bfaae968348e5c05a65d5a0b77cdebe3b` (29 113 octets).

La liste acceptée demeure intégrée au checkpoint ; sa pagination persistante reste une limite ouverte.

---



## Réconciliation adversariale — essai distant du 28 novembre 2026

- Branche d'essai : `mix25l-v6-adversarial-reconcile-20261128`, issue de `92836d056b1571306476a805ef434f0a16a3fa21`. Au contrôle préalable, certification était 79 commits devant main, 0 derrière ; 39 devant integrated, 0 derrière.
- Commit exact testé : `c82770617b10f4b85ef25f840788494e01426edb`.
- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46135995187 ; job `140951305821`, success.
- Moteur : blob `99a0f72cfd89884688062dd265e6c2e89908e5e6`, SHA-256 `6dc916b4c69e751572125958980c2195fe64f1b3cfb5d4d26ef14e806039d12d`, 64 848 octets.
- Tests : blob `d22f8c0ef8073760aa48fd1e63fef8031ff1fdf1`, SHA-256 `11fe30ca2a219f0ad521e850c7ce6e9ff6354d218e2bc0d0806fb4a2403cae42`, 32 797 octets.

Conservation des 18 lignes locales de preuve d'index par préfixe et vérification supplémentaire des coordonnées réellement stockées (ordre, projection, appartenance au préfixe, cardinalité et unicité). Les pages immuables déjà vérifiées sont mémorisées par descripteur ; leurs accès effectifs restent contrôlés par le store. Une substitution de coordonnée à cardinalité constante et empreinte de préfixe inchangée est rejetée en mode inline et paginé.

Les fixtures de suppression partent de cinq codes distincts ; les réassociations et segmentations admissibles conservent au moins quatre codes distincts avec miss=1. Les groupes hors domaine sont testés séparément et rejetés comme non pris en charge, non comme impossibilités géométriques.

Sortie : MIX25j 1260 cas ; MIX25k 140 ; MIX25l coefficientiel 72, translations/fibres 96, associations partagées 72 (1587 solutions), pagination JSON 34 (6874 solutions, 23022 checkpoints intermédiaires, 30 reprises à froid), contrôles miss+1 et falsifications PASS. Temps utilisateur 34,87 s, système 0,20 s, mur 37,06 s, RSS maximale 25 772 Kio, sortie 0.

Limites : environnement historique de preuve v6 utilise encore des shims de scope synthétiques (611/67/78 octets), et non les modules actifs complets ; validation du scope de production à effectuer séparément sans VTA réelle. La liste acceptée, les descripteurs de pages et certaines validations restent non bornés par une taille de bloc. La certification intermédiaire doit vérifier la couverture mathématique avant promotion terminale, y compris les préfixes re-scellés. Aucun test Python Android, aucun merge main, aucun nouveau déchiffrement confirmé. PAUSE conservée ; le capteur ponctuel Termux n'a pas répondu dans un délai de trois secondes.


## Certification intermédiaire et contrôle du scope de production

- Commit exact testé : `279ece6d44ad19e5579c8509d96342dad0635d36`.
- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46136211205 ; job `140951983698` success.
- Moteur blob `0a9cc78bed5d39e8e5b99e14f70b8299537d5e9c`, SHA256 `604636142b2e6af44226d68069a002a5d91d402b4fed8ae871ddc4e4e7a425a9`, 67 773 octets.
- Tests blob `6c7160abccdeee84b2e2b1f4e2944af96965c979`, SHA256 `411c686d109c5420138603ae762f23b2b3e9a04b4f505646995cff5ea626b854`, 35 981 octets.
- Scope, moteur B, et dépendances de production importés depuis le workspace ; contrôles synthétiques ID, aliases VTA/Valentin, copie du clair/cipher PASS. Aucune donnée VTA réelle.
- Rejets de certificats actifs et pages terminées re-scellés, y compris reprise froide ; bloc de certificat corrompu rejeté malgré cache chaud ; compteur d'oracles par paire <=3 dans le contrôle de certification unitaire.
- MIX25j 1260, MIX25k 140, MIX25l 72/96/72/34 (1587 et 6874 solutions, 23022 checkpoints, 30 reprises froides). CPU utilisateur 36,53 s, système 0,21 s, mur 37,61 s, RSS 26 248 Kio, sortie 0.

Le module de stockage distant comportait 6350 octets, le local 6351 (saut de ligne final, contenu des 131 lignes identique). La différence d'empreinte doit être réconciliée avant l'intégration exacte. Les anciennes archives et checkpoints restent intacts ; l'identité dépendante des sources change volontairement entre versions, ce n'est pas une migration automatique. Le banc reste synthétique ; aucune nouvelle lecture historique confirmée.


## Vecteurs persistants bornés et intégration dans le workspace actif

- Commit exact testé : `0227020bf75489c386652ce54d9bea0cdaceaa5a`.
- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46136414416 ; job `140952606811` success.
- Moteur blob `abf5801500c3094af59b35df639f6e963232e890`, SHA256 `19d4ebd4e13d0a5c81e15782e96040a9d83f8f2aab5bc2d3eb335ec363e98639`, 71 564 octets.
- Tests blob `22aa02ec5ed80662f6d15d89d7f982583d992395`, SHA256 `309f1b060cf898a8b54cf03bebfdd2e7bc2d89c4ace747222d6c798ecad795b2`, 38 054 octets.
- Store de production réconcilié octet pour octet : SHA256 `3f9bda787b2dcb3551dc18335a817a0b1e30f19b7c0ed595f650277ea5cd644b`, 6351 octets.
- Vecteurs immuables avec cardinalités d'arbre vérifiées, écriture de la frontière droite logarithmique et lecture sous guard/SHA-256. Tests nouveaux : collision de 160 coordonnées, translation à 40 codes, blocs <=512 octets, reprise froide au milieu des projections ou fibres, interruption et égalité avec oracle physique indépendant. Les trois suites et scope de production passent ; 34 cas de pagination, 6874 solutions, 23022 checkpoints, 30 reprises froides. CPU utilisateur 64,11 s, système 0,78 s ; mur 69,03 s ; RSS 27204 Kio, sortie 0. Le surcoût des écritures content-addressed est observé ; aucune accélération globale revendiquée.
- Workspace Android : snapshot des deux fichiers antérieurs sous `experiments/snapshots/mix25l-pre-reconcile-caf3c18` (moteur SHA256 caf3c18f936a98ee851b8850c29e01d440eb463eb9f748c0107c698a0efaf336, tests e3a26599184f65994f5f8fa83378a140508d3d9e1e48feae0be2111084fb1ab9). Le moteur et les tests actifs ont été remplacés par les deux blobs exacts, vérifiés par sha256sum et wc, aucun test Python Android. PAUSE conservée.

**Limites ouvertes.** Listes de témoins acceptés et de descripteurs/radices toujours intégrées dans certains checkpoints ; l'API matérialise les résultats complets sur demande. Relecture indépendante d'un historique de jointure en reprise froide encore proportionnelle au préfixe. Cache des sous-arbres borné par entrées (4096), pas une borne RSS ni une garantie universelle de non-relecture. Certificats indépendants synthétiques, aucune nouvelle preuve historique, pas de validation physique du stockage Android, aucun merge sur main.

## Shared-association radix vectors — 2026-11-28

- Isolated branch: mix25l-v6-shared-radix-pages-20261128; based on translation-pages candidate commit 7e028b8515cd7389f352abcdd4f9dcf0081c7b40. No merge to main.
- Final code/test commit: d8567052a030adb4a42c011d03015e51cd2d510e; workflow: https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46146737057 (success).
- Engine SHA-256 d2df562fe7eb1c31bff8f4886493e386bc6b705add82e33155d3dfb2f922baad, 76,305 bytes. Test SHA-256 b3fc876ed5d62acc4d690341a85b1176a954484e858a4ba1c358b29da3138542, 41,248 bytes.
- shared_page now builds cumulative radices in the existing bounded persistent vector store and checkpoints only the root references. _vector_at provides guarded logarithmic random access for binary search and mixed-radix selection. Old checkpoints with inline prefixes are accepted only after exact comparison with reconstructed vectors, then migrated to prefix_refs.
- New tests cover an 88-translation association, 512-byte block bounds, cold reconstruction, forged root rejection, exact branch equality with the inline oracle, and legacy cursor migration. Public signatures and existing translation/factor cursor formats remain unchanged.
- Remote Python 3.12.16 suite: PASS. MIX25 production StrictScope PASS; MIX25j 1,260 cases; MIX25k 140 signed/resumed witnesses; MIX25l coefficient oracle 72 cases, translation/fiber equality 96 cases, shared physical assignments 72 cases / 1,587 solutions; codec-3 paging 34 cases / 6,874 solutions / 23,022 pending checkpoints / 30 cold restarts; miss+1, repeated-code budget, negative global join and re-sealed terminal rejection PASS.
- Actual GitHub runner measurements: user CPU 73.55 s, system CPU 1.79 s, wall 78.78 s, maximum RSS 27,924 KiB, exit 0. These are remote runner measurements, not Android measurements.
- Preserved failed runs: 46146610109 and 46146613876 exposed an outdated adversarial test expecting the old prefixes field. The test was adapted to forge the new prefix_refs root; final run 46146737057 passes. The earlier workflow-only run 46146605484 is not counted as code validation.

Remaining limits: this change pages only the shared-association radix vectors. Other descriptor collections (projection-index page descriptors, message/alternative references, seen anchors, accepted witnesses and certificate-page metadata), cumulative global budgets, independent cross-process cold certificates, explicit scheduler pending/finished/error states, gateways c/d/e/f/i, Compiler/Fusion/PagedFusion, the candidate_scales → StrictScope → ResumablePhysical → Scheduler.run_one pipeline, and effective validation of all ten scheduled_batch paths remain open. No historical key or new Figaro clear is established by this synthetic codec validation.