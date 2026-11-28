# Thermal scheduler synthetic validation v5

This snapshot validates the post-fsync, pre-replace and post-directory-fsync telemetry guards. The fake scheduler test now respects the cooldown between completed batches and supplies an explicit terminal checkpoint validator. NativeBattery tests cover forced refresh, malformed/slow/failing telemetry, PAUSE race and <=20% reserve rejection.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

No real Android sensor, battery API or shared-storage guarantee is exercised.
