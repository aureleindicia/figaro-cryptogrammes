# Thermal scheduler synthetic validation v5

This snapshot validates the post-fsync, pre-replace and post-directory-fsync telemetry guards. The fake scheduler test now respects the cooldown between completed batches and supplies an explicit terminal checkpoint validator. NativeBattery tests cover forced refresh, malformed/slow/failing telemetry, PAUSE race and <=20% reserve rejection.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

No real Android sensor, battery API or shared-storage guarantee is exercised.


The scheduler now records an explicit per-job state (`pending`, `finished`, or `error`) in scheduler-state.json and returns it as an additional `state` field while preserving the existing `status` and checkpoint schema. A preflight administrative PAUSE/no-sensor refusal is not mislabeled as a worker error; failures after entering the guarded batch and interrupted in-flight recovery are recorded as error. Synthetic tests only; this does not validate live Android sensors or shared storage.
