# MIX25l / MIX25k — résultats Python distants

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46113394937
- Run : `46113394937`
- Commit du snapshot testé : `b4a4a4260434ea3acfe65e97b42d847edb02f585`
- Job : `140881713067`
- Environnement : GitHub Actions, Ubuntu, Python 3.12
- Conclusion observée : `success`

## Résultats effectivement exécutés

- MIX25j : 1 260 cas d'index/signature, oracle d'offsets indépendant, caps, témoins et exclusions de fixture.
- MIX25k : 140 cas de divisibilité/signés/reprise ; faux état terminal `impossible_full_index` re-signé rejeté par l'oracle d'offsets.
- MIX25l coefficientiel : 72 cas.
- MIX25l physique : 96 cas, égalité exacte des ensembles de translations et fibres.
- MIX25l associations globales : 72 cas, 1 587 solutions ; le test négatif multioccurrence rejette deux associations incompatibles pour un code répété.
- Pagination JSON : 12 cas, 1 448 solutions, 6 998 checkpoints intermédiaires sérialisés/revalidés.
- `miss + 1` : répétitions ramenées aux codes numériques distincts, budget d'omission par code distinct, et test d'ancrage exécuté.
- Deux faux états `finished` avec SHA-256 recalculé ont été rejetés ; un curseur de facteur falsifié et un changement de paramètres ont également été rejetés.
- Le cache de certification évite le rejeu du préfixe pour un checkpoint déjà certifié dans la même instance.

## SHA-256 des fichiers exécutés

Les valeurs ci-dessous proviennent de `hashlib.sha256` exécuté dans le runner distant, sur les fichiers présents dans le snapshot testé.

| Fichier | SHA-256 | Octets |
|---|---|---:|
| `chatgpt_mix25l_uv.py` | `7ded3759e740259caaaf87c701a93ea9cc80cf03281722a7c76d6645cb765f95` | 32858 |
| `chatgpt_mix25k_numeric.py` | `41b97c42f3989be92dd303aa9d7487a266c0fee53231743c526d3360f2e457ec` | 12934 |
| `chatgpt_mix25j_physical.py` | `85ec91516a671d8e54b8dd262b208b50fe92f983a6aa022efc9ff2b4dcaf6d3d` | 5989 |
| `chatgpt_mix25h_radix.py` | `866ff0f11c5ea199e0b888242e021ffd5c58c95c49eaf8d9bf48b273e1adff42` | 7330 |
| `chatgpt_mix25d_store.py` | `10795a1e6410899343a8fcc1e38e440743d5567220559831d33e3ed8aa9d2638` | 5135 |
| `test_mix25l_uv.py` | `43da428f2d3fdf1e224629356d07700f3de4ee38fdd1cc53466c02128d7bc803` | 15970 |
| `test_mix25k_numeric.py` | `6f5e5996d9f8126daa747ba23e6cccd87559a5629fa654e61a96e210ddfb992d` | 3713 |
| `test_mix25j_physical.py` | `86ca6b86f26ef31d143c059bc4c0f9f08a1001bc89802a25b9ed702f60e62d62` | 2495 |

## Portée et limites

Il s'agit de tests synthétiques sur domaines finis déclarés, pas de déchiffrements historiques. Le module `StrictScope` est un shim de fixture : l'exclusion de provenance en production n'est donc pas certifiée par ce run. Le cache de certification est en mémoire de processus ; un nouveau processus refait la vérification indépendante. Aucun certificat persistant externe n'est encore démontré. Les 295 déchiffrements confirmés et le catalogue n'ont pas été modifiés.
