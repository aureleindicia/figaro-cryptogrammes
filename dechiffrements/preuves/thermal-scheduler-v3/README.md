# Thermal scheduler synthetic validation v3

The scheduler now obtains a fresh telemetry sample after temporary-file fsync, immediately before atomic replacement, and after replacement plus directory fsync. The fixture models stale cached telemetry explicitly; the NativeBattery fake covers PAUSE races and reserve battery <=20%.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

Fake sensors only. No Android battery API, hardware measurement or shared-storage guarantee is claimed.
