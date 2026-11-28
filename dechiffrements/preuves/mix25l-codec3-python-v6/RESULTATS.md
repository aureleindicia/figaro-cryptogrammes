# MIX25l / MIX25k — résultats distants v6

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46115931428
- Run : `46115931428`
- Job : `140889648290`
- Commit exact testé : `ba13fcf77d8fadf23aba48b3188dee7084cdbac6`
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
- Reprise factorisée : projection indexée dans des blocs immuables SHA-256 ; checkpoint interrompu puis relu par une nouvelle instance `Blocks`/solver, sans reconstruction du préfixe depuis les tableaux du checkpoint : PASS.
- Validation incrémentale : facteurs physiques en attente et candidats déjà acceptés vérifiés structurellement ; l'oracle complet reste réservé à la certification terminale.

## Empreintes du code testé

Valeurs calculées par `hashlib.sha256` sur le runner, sur le contenu exact du commit ci-dessus :

| Fichier | SHA-256 | Octets |
|---|---|---:|
| `chatgpt_mix25l_uv.py` | `e8a344d3b19334a2c28c469692ac08f81621687e49f69f4089460581c11fdd73` | 38032 |
| `test_mix25l_uv.py` | `29e9677d79440d449a9552b0b2cc7d69d8751152074e144d6e86c8c8dd8779a6` | 18836 |
| `chatgpt_mix25d_store.py` | `b25e50d9a99c1eb3d5c99809e3047f2c6d182ee21423e7eb6c8e39f313841a51` | 6350 |
| `chatgpt_mix25k_numeric.py` | `41b97c42f3989be92dd303aa9d7487a266c0fee53231743c526d3360f2e457ec` | 12934 |
| `chatgpt_mix25j_physical.py` | `85ec91516a671d8e54b8dd262b208b50fe92f983a6aa022efc9ff2b4dcaf6d3d` | 5989 |
| `chatgpt_mix25h_radix.py` | `866ff0f11c5ea199e0b888242e021ffd5c58c95c49eaf8d9bf48b273e1adff42` | 7330 |
| `run_tests.py` | `69c0d41539a3569ceab235644dfde9b099018f6b4d47322a1d1bd4d8984940d6` | 441 |

## Limites non levées

Ce succès valide uniquement les suites synthétiques et domaines finis ci-dessus. Il ne démontre toujours pas : certificat externe persistant et vérifiable à froid pour les résultats terminaux ; pagination durable des listes d'alternatives/fibres/traductions et associations globales ; absence de relecture cumulative dans tous les chemins de `validate()` ; validation intégrée des gateways c/d/e/f/i ; scheduler sur capteur réel ou stockage Android ; ni aucune clé historique. L'index de projections est stocké par buckets immuables, mais son index de références et les alternatives/fibres actives restent des métadonnées/structures en mémoire. Le dossier `v6` est une branche candidate isolée, pas une publication sur `main`. Aucun catalogue ni compteur de 295 déchiffrements confirmés n'a été modifié.
