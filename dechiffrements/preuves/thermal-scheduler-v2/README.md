# Thermal scheduler synthetic validation v2

Append-only update: the sensor fixture now supplies the full scheduler contract, including percentage. The scheduler requires a fresh measurement after temporary-file fsync, immediately before atomic replacement, and again after replacement plus directory fsync.

Run with Python 3.12: `python -B test_scheduler.py && python -B test_native_battery.py`.

All sensors are deterministic fakes. This does not call Android APIs or certify shared Android storage or physical telemetry.
