# Synthetic scheduler integration — codec 3

Base e4c7ff11df9340ad73d1078ca0d4dd6953045f67. Failure 46149333059, job 140992262927: terminal_certificate rejects non-terminal checkpoints; scheduler expects a boolean terminality validator for all checkpoints. Fixed by e3c3e981bdbc6ab740a34a207f3ccde72ed4aef5, dedicated scheduler_checkpoint adapter validates structural and terminal states using validate; strict terminal_certificate unchanged. Workflow trigger corrected at f192dbbb7690ac6dbb172b9611e4321fba2f4841.

Run 46149427831, job 140992596031, success. Actual EnumeratedUV scheduled_batch + Scheduler, persistent Blocks, cold solver each batch, mocked sensor and clock. PAUSE, cooldown, thermal interruption, unchanged durable checkpoint, forged outer terminal flag, exact global oracle, terminal replay without increment all checked. Four cases, 48 committed batches, 13 solutions; exhaustive_in_box, impossible_in_box and truncated distinguished. No live Android validation. No new claims for remaining unbounded descriptor lists or physical safety.

Runner evidence:

```
2026-11-28T13:24:11.2715700Z fb380430506ef67d7ab57121cf1bbb8f5256df951b6b44145b4b08aa44594133  chatgpt_mix25l_uv.py
2026-11-28T13:24:11.2720049Z d9503aa3f94cf2aede168e448df3850175941abf68ba23db63c16f8544aa26c2  test_scheduler_codec3.py
2026-11-28T13:24:11.2720920Z e125eaade9661e9ce58adcb9e9b582ef5429516b46b3a7a3a1effd0393f85e17  ../thermal-scheduler-v5/scheduler.py
2026-11-28T13:24:11.2766916Z 76658 chatgpt_mix25l_uv.py
2026-11-28T13:24:11.2770483Z 89850 total
2026-11-28T13:24:11.5792193Z case 0 100 exhaustive_in_box batches 8 solutions 2
2026-11-28T13:24:11.7638108Z case 0 100 impossible_in_box batches 8 solutions 0
2026-11-28T13:24:12.5998115Z case 1 100 exhaustive_in_box batches 29 solutions 11
2026-11-28T13:24:12.6889634Z case 0 3 truncated batches 3 solutions 0
2026-11-28T13:24:12.6933255Z SCHEDULER_CODEC3_OK 48 13
2026-11-28T13:24:12.7021289Z 	User time (seconds): 0.76
2026-11-28T13:24:12.7029681Z 	System time (seconds): 0.19
2026-11-28T13:24:12.7034211Z 	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.42
2026-11-28T13:24:12.7035576Z 	Maximum resident set size (kbytes): 25640
```

No local engine replacement, no global merge, no historical plaintext promoted.
