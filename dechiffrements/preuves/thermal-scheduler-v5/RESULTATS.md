# Scheduler thermique — résultats Python distants

- Workflow : https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46112905143
- Run : `46112905143`
- Commit du snapshot testé : `90343274c4cebd4ca2d50e99660c9f127502b0cb`
- Job : `140880188627`
- Environnement : GitHub Actions, Ubuntu, Python 3.12
- Conclusion observée : `success`

Sorties du runner :
- `Scheduler: synthetic lock, pause, sensor failure, stale sample, hysteresis, cooldown, checkpoint, manifest, crash and renewal checks OK`
- `NativeBattery: cache, forced renewal, failure, freshness, PAUSE race and thresholds OK`

Le test vérifie les contrôles de mesure fraîche après fsync du temporaire, avant remplacement atomique et après fsync du répertoire, avec capteurs simulés. Le test de batterie couvre la réserve ≤20 % et les interruptions PAUSE avec adaptateur simulé.

Limites : aucune API batterie Android, aucun capteur matériel, aucun accès au marqueur PAUSE réel, aucune garantie de verrouillage/atomicité du stockage Android n'a été testée. Ces résultats ne justifient pas de lancer un calcul sur le téléphone.
