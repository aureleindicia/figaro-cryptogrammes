# Thermal scheduler synthetic validation v4

The test supplies an explicit checkpoint validator, matching the scheduler's terminal-checkpoint contract. The production scheduler performs fresh sensor checks after temporary fsync, before atomic replace, and after directory fsync. The battery fixture exercises PAUSE races and <=20% reserve rejection.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

Fake sensors only; no Android API or hardware claim.
