# MIX25l / MIX25k — résultats distants v6

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46115648408
- Run : `46115648408`
- Job : `140888758754`
- Commit exact testé : `bc73e01f27d9e0823a0c7b2c758a8281f98c01a7`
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
- Nouveau contrôle de reprise : la validation d'un facteur physique en attente et d'un candidat déjà accepté n'appelle plus l'oracle complet à chaque checkpoint ; l'oracle indépendant reste utilisé pour la certification terminale.

## Empreintes du code testé

Valeurs calculées par `hashlib.sha256` sur le runner, sur le contenu exact du commit ci-dessus :

| Fichier | SHA-256 | Octets |
|---|---|---:|
| `chatgpt_mix25l_uv.py` | `d2d9fe7c89e2a818616b32df8da7f1589a8eb959a2791cc7d63c20e4c80ea3d1` | 35188 |
| `test_mix25l_uv.py` | `97efcccf152d4666347029d3aecd978be9398a9351f2be85c3f6a4e7193f6fde` | 17600 |
| `chatgpt_mix25d_store.py` | `b25e50d9a99c1eb3d5c99809e3047f2c6d182ee21423e7eb6c8e39f313841a51` | 6350 |
| `chatgpt_mix25k_numeric.py` | `41b97c42f3989be92dd303aa9d7487a266c0fee53231743c526d3360f2e457ec` | 12934 |
| `chatgpt_mix25j_physical.py` | `85ec91516a671d8e54b8dd262b208b50fe92f983a6aa022efc9ff2b4dcaf6d3d` | 5989 |
| `chatgpt_mix25h_radix.py` | `866ff0f11c5ea199e0b888242e021ffd5c58c95c49eaf8d9bf48b273e1adff42` | 7330 |
| `run_tests.py` | `69c0d41539a3569ceab235644dfde9b099018f6b4d47322a1d1bd4d8984940d6` | 441 |

## Limites non levées

Ce succès valide uniquement les suites synthétiques et domaines finis ci-dessus. Il ne démontre toujours pas : certificat externe persistant et vérifiable à froid ; pagination durable des index de projections, fibres et alternatives physiques ; absence de relecture cumulative dans tous les chemins de `validate()` ; validation intégrée des gateways c/d/e/f/i ; scheduler sur capteur réel ou stockage Android ; ni aucune clé historique. Le dossier `v6` est une branche candidate isolée, pas une publication sur `main`. Aucun catalogue ni compteur de 295 déchiffrements confirmés n'a été modifié.
