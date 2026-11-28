# MIX25l codec 3 — integrated v6 candidate

This append-only validation branch is based on `main` commit `50e6031f8c5935318bd7789dc990825e0465ea1a`. The v5 snapshot remains unchanged.

The v6 candidate carries the current MIX25l solver and tests plus the finite-domain support modules required to run them under Python 3.12. Shared-association cumulative radices are now stored as bounded content-addressed persistent vectors: checkpoints retain one root reference per message instead of the full prefix lists. Random access is logarithmic; legacy inline-prefix cursors are checked exactly and migrated on resume.

Run: `python -B run_tests.py`.

**Not yet established:** independent external certification across separate cold processes; pagination of every remaining descriptor/index/accepted-witness list and cumulative global budgets; full gateway c/d/e/f/i and Compiler/Fusion/PagedFusion validation; integration of candidate_scales → StrictScope → ResumablePhysical → Scheduler.run_one; Android shared-storage or battery-sensor guarantees; historical-key claims. Tests use synthetic toy fixtures and a test-only `StrictScope` shim. No catalogue or confirmed-decryption count is changed.

Validation workflow is defined in `.github/workflows/mix25l-codec3-python-v6.yml`.

The first remote attempt (`46115393329`) failed before MIX25k began because the v6 candidate omitted two identity-bound scope shim files. Those dependencies are now included; the failed run is retained unchanged.
