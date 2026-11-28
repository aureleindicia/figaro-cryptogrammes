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


## Explicit per-job scheduler states — 2026-11-28

- Isolated branch: mix25l-v6-scheduler-state-20261128, based on the shared-radix branch commit 0e5c27d298a41c07917a0d2761f2408c95ec0ed5. Final scheduler/test commit: d5fb0c981cecd19d165228acfd4c1e17af113bbd.
- Workflow https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46147085746 succeeded on Python 3.12.16.
- Scheduler-state.json now records job and job_state in {pending, finished, error}. run_one returns an additional state field while retaining the existing status values checkpointed/finished, batch count, manifest checks and checkpoint format.
- Guarded worker/sensor/commit failures and interrupted in-flight recovery record error; a subsequent successful batch restores pending or finished. Preflight PAUSE and missing-sensor refusals are not recorded as worker errors. Existing checkpoint and scheduler phase/cooldown semantics remain intact.
- test_scheduler.py and test_native_battery.py both pass. Synthetic lock, pause, sensor failure, stale sample, hysteresis, cooldown, checkpoint, manifest, crash and renewal checks pass. No live battery adapter, Android filesystem or thermal guarantee is established.
- No merge to main; previous branches and snapshots preserved.
