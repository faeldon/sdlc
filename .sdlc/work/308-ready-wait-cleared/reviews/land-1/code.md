VERDICT: PASS

## Notes

**Landing resolution.** Both conflicts are merged correctly:
- `HELP_ORDER` in `factory.py` holds main's `urgent` and this change's `precheck`.
- `RECORD_NAMES` and `RECORD_FILES` in `tests/test_modules.py` hold both sides' entries.

In the code, skill and doc diff from `c4dd1542`, I found no line of main's dropped and no conflict markers left in the docs or skills.

**Whole change.** I found nothing Critical or Required. The land-1 gate record shows `./check.sh` passing (exit 0, tree unchanged). The part of its output I read has no test count.

- NIT: scripts/board.py:85: `verdicts --record` now writes `STEP: precheck` to `runs/step.md`, but `precheck` is neither in `AT` nor treated like `handback`, so the factory card loses its step track while this step is current. Handle `precheck` with `handback` and `done` (the decision is in), and add a case beside `test_a_handback_step_fills_the_track`. I found this by reading the code and did not run it. {robustness S med}

**Done well:** `precheck` and `accept` share one function that runs and records an attempt, and only `accept` records a landing step. This keeps the build's early run from moving the landing mark that `ready_wait` is measured to.

**What I ran:** `uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_modules.py tests/test_metrics.py tests/test_land.py -k "precheck or ready or pinned or shared or record or refused_commit or land_question_says or failed_held_or_stale"`, with 77 passed.
