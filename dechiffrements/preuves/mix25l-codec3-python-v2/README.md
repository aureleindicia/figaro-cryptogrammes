# MIX25l codec 3 — Python certification v2

This is an append-only remote test snapshot of the live MIX25l solver and its synthetic independent oracles. It contains no historical plaintext, source scans, credentials, or live sensor adapter.

Run: `python -B run_tests.py`

The suite compares the coefficient search and physical factorization against direct finite-offset oracles, exercises global retained-code coordinate joins, JSON cursor paging, repeated numeric occurrences, per-message distinct-code omission budgets, and adversarial re-sealed terminal checkpoints.

The StrictScope module is a test-only fixture shim; this does not certify the production corpus-provenance gate. Results are limited to the declared synthetic finite boxes.
