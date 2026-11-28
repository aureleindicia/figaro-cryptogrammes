# MIX25l codec 3 — Python certification v3

Append-only snapshot of the live MIX25l solver with anchor-free terminal oracles.

Run with Python 3.12: `python -B run_tests.py`

The suite covers signed finite coefficient boxes, local physical fibers, shared-coordinate global joins, JSON paging and resume, repeated occurrences with distinct-code omission budgets, the miss+1 anchor condition, and re-sealed false terminal checkpoints. Synthetic data only; no Figaro corpus or historical plaintext is included.

The StrictScope module is a test-only fixture shim, so this run does not certify the production provenance gate, Android sensor, shared-storage locking, or historical-key claims.
