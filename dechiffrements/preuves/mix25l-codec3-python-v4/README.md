# MIX25l codec 3 — Python certification v4

Append-only snapshot of the live solver. The terminal oracles enumerate every possible offset from merged, sorted code/projection streams (not the production first-miss+1 anchor path), avoiding unbounded integer-interval scans. Pending factor cursors now receive identity and structural validation before resume.

Run with Python 3.12: `python -B run_tests.py`

Tests cover signed finite coefficient boxes, exact fibers and translations, global retained-code joins, JSON paging and resume, repeated occurrences with distinct-code omission budgets, the miss+1 theorem, re-sealed false terminal checkpoints, malformed factor-prefix cursors, and parameter-bound checkpoint rejection.

StrictScope is a test-only fixture shim. The run is synthetic only; it does not certify the production corpus-provenance gate, Android sensor/storage, or any historical key.
