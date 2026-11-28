# MIX25k numeric / ResumablePhysical certification

Append-only Python snapshot of the active numeric preflight and its independent finite-offset terminal oracle.

Run with Python 3.12: `python -B run_tests.py`.

Tests include exact congruence divisor enumeration, signed coordinate coefficients, finite radix bounds, resume, guard interruption, false terminal checkpoint with a recomputed SHA-256, token/payload integrity, and VTA/Valentin exclusion fixtures. StrictScope is a test-only shim; this does not certify the full production provenance scope or hardware.
