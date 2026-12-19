# 454-factory-effort-by-rule-and-fable-on-the-persons-word — entries

## [2026-12-19-4] [nit] `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`.

Raised by the code review of 454-factory-effort-by-rule-and-fable-on-the-persons-word, round 1: plugins/factory/scripts/factory.py:2540: `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`. They differ when a build's next run has rounds and no restart. `FABLE: 3` is then written while the reader looks for `FABLE: 1`, and the builder stays off Fable after a question that said Fable. This looks unreachable today, because reask, upgrade and `stage: build` are all refused. Derive the record's round from `next_first()` when there is no restart, so the two can't diverge.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 454-factory-effort-by-rule-and-fable-on-the-persons-word (correctness)
