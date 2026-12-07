I've addressed all eleven kept changes and both nits. Every test I added in this round fails without the code or text it covers, and the named test files and lint all pass. I didn't run the full gate this time; the script runs it next.

**Kept changes:**
- **code, accept stops counted `precheck`'s attempts:** every attempt `precheck` writes, run or held, now carries a `By: precheck` line (`PRECHECK_BY`, the same name in `factory.py` and `factory_records.py`, pinned).
  - `pipeline_counts()`'s `accepts` now comes from a new `landing_accepts()`, which skips those attempts.
  - `test_a_precheck_attempt_is_no_accept_stop` runs a real `precheck`, then a real landing `accept`, and expects 0 stops, then 1. It covers a held precheck and a run one, and fails when every attempt is counted.
- **behaviour, the same accept-stops issue:** fixed by the change above. Only the landing's attempts are counted, never a held or run `precheck`.
- **code, `wait_*` minutes could overrun `ready_wait`:** `lead_trailer()` now rounds cumulatively, and `wait_rest` is `ready_wait` minus the running total, never negative. The reviewer's case (40 seconds three times in a 2-minute wait) is now in `test_lead_trailer_writes_the_split_after_ready_wait`. It expects 1, 0 and 1 minutes, summing to 2, and failed before the fix.
- **test, only the first check judged:** added `test_precheck_holds_every_check_not_just_the_first`. Its `checks.md` has a read-only check first and `touch <marker>` second. It expects a held attempt naming the second check, no marker and no wait row. It fails when only the first check is judged.
- **test, unreadable checks:** added `test_precheck_holds_checks_it_cant_read`. Its `checks.md` has a section with no command block, which preflight reports as a problem. It expects a held attempt carrying that problem, exit 0 and no wait row. It fails when `held = unread` is dropped.
- **test, "writes nothing" unproved:** `test_precheck_refuses_outside_stage_build` now asserts the record is absent after each of the first three refusals. After the fourth, it asserts the unvouched record's text is unchanged.
- **test, land skill Step 3 untested:** added `test_the_land_skill_runs_accept_only_for_checks_not_passed`. It squeezes Step 3's text and looks for ``for a change with `checks` not `passed` ``. Committed `HEAD`'s copy of the skill lacks that token, so a revert fails it.
- **docs, factory README line 142:** reworded as asked: after the yes, the skill runs only the acceptance checks not already passed (the build's `precheck`), and any cases still unnoted.
- **docs, factory README line 172:** reworded as asked: each check not already passed (shown as passed otherwise) is run then through `factory.py accept`.
- **docs, REFERENCE.md line 783:** the card now shows the last run once the factory has run the checks, in its build's `precheck` or its landing. A held `precheck` shows the count alone.
- **docs, REFERENCE.md line 1578:** `accept_stops` is now the landing's attempts only; a `By: precheck` attempt asked no one and isn't counted. The sentence is true again.

**Nits:**
- `train_spans()` now ends a train whose end row was lost at the next train's start, since only one train is ever under way. The train-log test has this case and failed before the fix.
- REFERENCE.md's ship paragraph now says a factory build's `precheck` runs the checks under the build's yes, only when every command is on the read-only list. Its first wording used a phrase the docs test retires ("a change's checks"), so it now says "acceptance checks".

`plan.md` now names `PRECHECK_BY` and `landing_accepts()`. Nothing went into `notes.md`, and I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_skills.py tests/test_registry.py
$ uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_train.py::test_train_begin_and_end_are_logged
