# MIX25l / MIX25k Python certification v5

Append-only snapshot of the live MIX25l codec-3 solver, numeric solver and independent finite-offset terminal oracles.

Run with Python 3.12: `python -B run_tests.py`.

Coverage: MIX25j 1,260 signed/index cases; MIX25k 140 congruence and signed/resume cases plus a re-sealed false terminal radix checkpoint; MIX25l coefficient, physical fiber, global join, persistent paging, repeated-code omission, miss+1, cursor corruption and false-terminal checks. The suite also checks that a terminal checkpoint already mathematically validated in the same process does not replay the full prefix again.

The terminal-validation memo is process-local, not a persistent external certificate store. Reopening a checkpoint in a fresh process repeats the independent finite-domain validation. StrictScope is a test-only fixture shim; this does not certify the production corpus-provenance gate, Android sensor/storage, or historical-key claims.
