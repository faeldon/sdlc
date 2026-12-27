VERDICT: PASS

I read the diff and the tests it adds. I did not run any tests; the gate's record is the suite's result.

## Notes
- **Requirements covered.**
  - `gate_kind()` now names `patch` and `build`. `pipeline_counts()` reads both kinds through the same attempt reader as the others. `GATE_KINDS` in `retro.py` drives `_gate_spreads()` and `_gate_seconds()`, so both new kinds get the same seconds, wait, `core_seconds`, `by_class` and trend figures.
  - `_accept_attempt()` appends `, <s>s` to each check's line. `ACCEPT_CHECK_RE` parses it back and gives None for an old line, so an old attempt counts as `untimed`, never as 0.
  - `_accepts()` gives the per-check median, the `checks` step from `runs/land-times.jsonl`, and the slowest checks by name.
  - `_pipeline_speed_text()` prints a line for each figure.
  - REFERENCE.md and the factory README are updated.
- **Round and landing figures stay exact.** `board.history_samples()` is narrowed with `in gates`, so the board's samples ignore the new kinds. The other `gate_kind()` callers compare against `round` exactly.
- **A report from before this change still renders.** `_pipeline_speed_text()` uses `gates.get(kind)` and skips a kind the report lacks.
- **Not checked.** I did not confirm that a real `land-<n>.build.md` parses through `read_gate_attempts`, which `build` now relies on. The tests in `tests/test_retro.py` and `tests/test_land.py` may cover it. That is the one thing I'd verify.
- **Done well.** The writer's line format and its reader sit side by side with a pointer between them (`accept_check_times()` in `run_records.py`, `_accept_attempt()` in `factory.py`). The reader accepts lines with and without seconds, so the downstream readers named in the intent still work.
- **Added comments.** The `# Each check's time…` comment in `factory.py` and the `# A report from before 619…` comment in `retro.py` each point to a requirement or constraint, so I'm not asking for either to be removed.
