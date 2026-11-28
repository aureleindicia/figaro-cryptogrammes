# Thermal scheduler synthetic validation

This snapshot validates the cooperative scheduler and NativeBattery adapter with deterministic fake sensors only. It never calls the Android battery API and never removes PAUSE on a real device.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

The test covers PAUSE races, sensor freshness and renewal, thermal thresholds, reserve battery <=20%, failed/malformed/slow telemetry, manifest mismatch, checkpoint preservation and atomic-commit gating. It does not certify Android shared-storage locking or actual hardware telemetry.
