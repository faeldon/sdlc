I fixed `test_a_full_run_s_shards_hold_the_whole_suite` so it holds on the runner, where the scratch commit carries the times file.

**What I changed:** one assertion in `tests/test_remote_gate.py`, at line 1130. It now reads `remote_gate.read_times(ROOT / remote_gate.TIMES_PATH)` and passes the result to `split()`. That is the same times `shard_command()` reads. When the file is missing, `read_times()` returns `{}` and the split is by size, so the test holds with or without the file. Nothing else changed: no code in `tests/remote_gate.py`, no spec, no decision.

**How I checked it:**
1. **Reproduced the runner's failure.** I wrote a temporary `tests/remote_gate_times.json` whose times change the split of the 109 test files. With it in place, the old assertion went red at line 1130, as on the runner.
2. **The fix passes with the file.** The same test went green with the file still present.
3. **The fixed test can still fail.** I made `shard_command()` pass `None` instead of its times. The test went red on its assertion, now line 1133. I put the code back with Edit and deleted the temporary file.

**Runs:**
- `tests/test_remote_gate.py`: 66 passed, without the times file.
- `ruff check` and `ruff format --check` on both files: clean.
- No times file is left in the tree.

- BUILT: R1: test_a_full_run_s_shards_hold_the_whole_suite compares shard_command() against split() given read_times(ROOT / TIMES_PATH), so it holds with or without the times file

## Evidence

```
$ uv run --group dev pytest -q tests/test_remote_gate.py
$ uv run --group dev ruff check tests/test_remote_gate.py tests/remote_gate.py
$ uv run --group dev ruff format --check tests/test_remote_gate.py tests/remote_gate.py
$ test ! -e <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests/remote_gate_times.json
```

I fixed the gate's one failure. It wasn't in this change's code: 2,140 tests passed, and the one red was a timing failure in `tests/test_host_cases.py`.

**What failed:** `test_a_scope_that_fails_is_unread_never_empty[a case with no name]`. The test set a 0.5 s scope timeout for every one of its 13 cases. That limit only covers the fake scope, a Python subprocess that starts, prints and exits. On the busy runner, start-up alone took longer than half a second, so a case meant to fail on its output read "timed out after 0.5s" instead. Only the `timeout` case needs the short limit.

**Fix:** the 0.5 s limit is now set only when `name == "timeout"`. Every other case keeps the default 60 s. The test just above it, `test_the_base_tree_is_removed_after`, already limited it that way. The edit is to `tests/test_host_cases.py` only; no product code changed.

**Can it still fail:** with the short limit removed from the `timeout` case too, `[timeout]` went red, because its 5 s sleep no longer times out. I put the line back with Edit and it went green.

**Runs:**
- All 13 cases of the fixed test passed.
- Patch round 2's own test, `test_a_full_run_s_shards_hold_the_whole_suite`, still passes.
- `ruff check` and `ruff format --check` are clean on the edited file.
- I didn't run the full check; the gate runs again on this report.

- FINDING: `test_a_scope_that_fails_is_unread_never_empty` was flaky on any loaded machine, not just the runner. Its 0.5 s timeout covered cases that should never time out. 576's time-based split can put heavier files beside it on a shard, which may be why it showed now. The fix touches a test outside 576's own files, and is one line.

## Evidence

```
$ uv run --group dev pytest -q tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty
$ uv run --group dev pytest -q tests/test_remote_gate.py::test_a_full_run_s_shards_hold_the_whole_suite
$ uv run --group dev ruff check tests/test_host_cases.py
$ uv run --group dev ruff format --check tests/test_host_cases.py
```

I fixed the gate's second failure, and the full check now passes: remote gate run 51867555522 and both validates. No edits came after it.

**What failed:** attempt 2 failed on a different test from attempt 1, `test_machine.py::test_each_heavy_step_records_its_wait[precheck]`; attempt 1's test passed this time. The test holds every slot, and a fixed 0.8 s timer, started before the step runs, lets them go. A wait row is written only if the step starts waiting more than 0.25 s (the grace) before that timer ends. So the step has to reach its slot request within 0.55 s of starting. On the loaded runner `precheck` took longer to get there, never waited, and wrote no row.

**Fix:** the test now starts the 0.6 s release timer when the step first asks for its slots, through a wrapper on `machine_pool.machine_slots`. However long the step's set-up takes, it always waits past the grace. The edit is to `tests/test_machine.py` only; no product code changed.

**Checks, by temporary edits:**
- With a 1 s delay added before the step asks for its slots, all 5 cases still passed. The old fixed timer would have failed that way.
- With the pool let go at once (timer 0.0, inside the grace), all 5 cases failed.
- I restored it to 0.6 s with Edit.

**Runs:**
- `tests/test_machine.py`: 550 passed.
- The two earlier fixes in this round still pass: all 13 cases of the `test_host_cases` scope test and `test_a_full_run_s_shards_hold_the_whole_suite` (14 tests in all).
- `ruff check` and `ruff format --check` are clean on both edited tests.

- FINDING: two different timing-dependent tests failed on the runner in a row. Both had a tight wall-clock margin: a 0.5 s scope limit, and a 0.55 s window before a slot wait. Both are now tied to the event instead of the clock. 576's time-based split keeps every shard busy until near its end, so more of each run happens under full load. That may make other tight timing tests fail too, so they're worth checking for.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 576
$ uv run --group dev pytest -q tests/test_machine.py
$ uv run --group dev pytest -q tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty tests/test_remote_gate.py::test_a_full_run_s_shards_hold_the_whole_suite
$ uv run --group dev ruff check tests/test_machine.py tests/test_host_cases.py
$ uv run --group dev ruff format --check tests/test_machine.py tests/test_host_cases.py
```
