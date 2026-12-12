I built 343 to the spec, R1–R11, and left it uncommitted. The tests for the four touched files pass, plus 14 lead/split tests in `test_archive.py`, and ruff is clean. I didn't run the full gate (`./check.sh`): the script's gate runs it on this round.

**plan.md** is written, and updated where the build departed from it. Three small helpers in `metrics.py` are shared by both splits. Close starts the idle split at `max(first, opened)`, because `lead_time()` starts the clock at `opened` and the parts must add up to that `idle`. The rollback notes that `Close` commits made while this is in keep their new fields.

**Slices built, test first:**
1. **Ready's `gate` (R7).** `READY_CAUSES` gains `gate` before `slot`. `ready_split(..., gate=0.0)` caps `gate` and then `slot` at what's left. Close's `_ready_split()` passes the hand gate's `Seconds:` sum, and the trailer writes `wait_gate` between `wait_train` and `wait_slot`. I updated three 308 tests to six causes, and the `HAND_GATE` fixture gained `Seconds: 60` (so `wait_gate=1`, `wait_rest=5`).
2. **Retro reads old and new ready splits (R8, R9).** A line counts as split when it has 308's five fields. `gate`'s share is taken only over lines that carry `wait_gate`, with its own count. `lead_view()` gains `idle_causes`. One addition the spec doesn't spell out: both report sentences start with the count most causes share and add `(of <n>)` to any cause counted over fewer. Only `gate` can differ today, and with only older lines the ready sentence is the same text as before.
3. **`metrics.idle_split()` and the trailer's `idle=` (R1, R2).**
4. **`factory_records.idle_waits()` and `ANSWER_TASKS` (R3).** It reads only through `show`/`listing`. I added both names to `RECORD_NAMES` in `tests/test_modules.py`.
5. **Close writes the idle split (R4–R6).** `_idle_split()` runs inside `_lead_line()` in a `try` of its own, only for a factory change with events and `source=runs`. `_ready_split()` and the idle split both get the answer-event spans from a new `_asked()` helper. The 308 test `test_close_splits_a_factory_changes_ready_wait` now also expects the idle fields (all of its 15 minutes of idle are `idle_rest`).
6. **Docs (R11).** `metrics.py`'s docstring and REFERENCE.md *Metrics* name every field, `wait_gate` and `idle_split=failed`.

**Tests added and what they prove:**
- **`test_metrics.py`:**
  - `test_idle_split_parts_sum_to_idle`: overlapping spans count once, untimed seconds are capped, and the parts equal `lead_time()`'s `idle`.
  - `test_lead_trailer_writes_the_idle_split_after_idle`: field order, rounding that adds up to `idle`, and today's text when there's no idle split.
  - `test_every_lead_cause_field_is_documented`.
- **`test_modules.py`:**
  - `test_decide_waits_are_the_gaps_before_an_answered_run`
  - `test_round_gates_count_only_rounds_up_to_ready`
  - `test_answer_tasks_are_the_factorys`
- **`test_archive.py`:**
  - `test_close_splits_a_factory_changes_idle`: exact values 5/3/2/1/4 against `idle=15`, and the other fields unchanged.
  - `test_no_idle_split_without_run_times_events_or_by_hand`
  - `test_a_failed_idle_split_keeps_the_lead_line`
- **`test_retro.py`:**
  - `test_ready_causes_read_an_older_split_as_it_was`
  - `test_lead_shares_ignore_the_cause_fields`
  - `test_idle_causes_share_only_changes_with_the_split`
  - `test_the_report_shows_idle_by_cause`
- **Updated:** the 308 tests above, and `test_without_a_lead_line_every_other_figure_is_as_it_was`, which now expects `idle_causes: {}`.

**Seen red:**
- Each new test failed before its code, for the expected reason, except the retro idle tests: I had already written retro's idle half in slice 2. I ran them once against the base `retro.py` (copied in, then restored), and three of the four failed there.
- `test_lead_shares_ignore_the_cause_fields` passes on the old code too. That's by design: it only fails if a cause field ever enters `LEAD_PARTS`.
- R5's test passed before the split existed. I removed the `source == "runs"` condition for one run, saw it fail, and restored it.
- My own expected numbers in the R1 test were wrong twice, and I fixed the test, not the code.

**Named runs:** the three test files together, 676 passed. In `test_archive.py`, 14 lead/split/idle tests passed. `test_feature_map.py` and `test_nothing_local.py` together, 18 passed. `ruff format --check` and `ruff check` are clean.

**notes.md:** nothing left.

## Evidence

$ uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py tests/test_retro.py -n 4
$ uv run --group dev pytest -q tests/test_archive.py -k "idle or lead or split or timing or opened" -n 4
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py -n 4
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .

The gate's one failure doesn't come from this change's code, so there was no code to fix. The failing test passes now, and I've left the test-isolation fix as a note.

**What failed:** `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`. The other 5,004 tests passed and 61 were skipped. Close's commit was refused with `cannot run gpg: No such file or directory`. This test runs with a PATH that holds only `git`, `uv` and `python3`, so if commit signing is on, git can't find `gpg`.

**Why it isn't this change:**
- My `closing.py` diff touches no git step. It adds only `_asked()`, `_idle_split()` and the idle split inside `_lead_line()`.
- `commit.gpgsign` is `false` in `~/.gitconfig` now, but that file was changed today at 14:17. That most likely means signing was on while the gate ran.
- I reran the test on its own, unchanged, and it passed.

**Notes:** I added an unticked line to `notes.md`. The test reads your global git config, so it breaks whenever signing is on. It should be isolated from that config (for example, `GIT_CONFIG_GLOBAL` pointed at an empty file), but that's a separate change.

I didn't re-run the full suite, since the next gate will. If `commit.gpgsign` gets turned back on before then, the gate will fail on this test again.

## Evidence

$ uv run --group dev pytest -q tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
