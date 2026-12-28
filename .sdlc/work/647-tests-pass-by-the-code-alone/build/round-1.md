# 647 — Build report, round 1

None of the three named tests is still flaky on the current code. I traced each red to its cause: all three were already fixed, in 622, 607 and 593. So this change edits none of the three tests. Each was looped 200 times on a busy machine and none failed. The `train.py` quoting nit is built and tested. The 619 failure is now named, and it turns out to be a fourth test.

## The three tests: what made each fail

- **`test_every_captured_run_leaves_one_stage_line[bash]`, exit 141.** Every exit-141 red on record (611's build, 615's landing gate, 616's build) has the stage key `792438d9fa810dc2`. That is the key of `set -e; echo a | false`. When `false` exits before `echo` writes, `echo` dies of a broken pipe. 622 changed that call to `set -e; true | false`: `true` writes nothing, so it can't hit a broken pipe. 616's gate ended at 04:06Z on Dec 27, before 622's commit at 12:15 +0800, so it still had the old line. The test's other piped calls can't race: `echo a | cat` and `sh -c … | cat` read all their input, and the `exit 3` call never reaches its pipe.
- **`test_a_staged_command_behaves_as_it_would`, in 607.** The red was the `set -x; echo a | cat` zsh case, not `noclobber` or `set -v`. The two pipe stages printed their trace lines in either order (607's call 94 diff shows `'++ echo a\n++ cat\n'` against `'++ cat\n++ echo a\n'`). 607 fixed this before it landed by comparing stderr's lines sorted. The remaining risk was two stages' traces mixing inside one line, which sorting can't absorb. I ran `set -x; echo a | cat` 3,000 times in each of bash and zsh: no mixed line.
- **`test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk]`, in 593.** This was 593's builder writing the test. Its `disk` cases skip on macOS, so they ran only on the Linux remote gate. The expected `"old\n0.4.3\n"` was wrong: the fixture lands a minor change, so the next version is always 0.5.0. The builder changed it to `out['next']` before calls 45 and 46 passed. The earlier red in call 41 came with three other odd-name tests failing while their code was unfinished.
- **The 619 failure.** Its builder's call 73 discarded the check's output. Its timing matches gate-mirror run 52042763539, dispatched 8 seconds after the slot was taken; calls 72 and 74 match their own runs with the same delay. That run failed `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`: the change ended `held` instead of `landed`, with `runs/session-start.jsonl isn't a record the script wrote`. This is not one of the three tests, and I didn't look for its cause. It's noted in `notes.md`.

## The quoting nit

`train.py`'s `_left_way_on()`, `_rounds_way_on()` and the `undo` recorded in `_bring_up_behind()` now quote the worktree path with `shlex.quote`. Nothing else in the wording changed.

**New test:** `tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space`. With a worktree path holding a space, it checks that each way-on text contains `shlex.join` of the command, and that the recorded undo splits back to `git -C <tree> reset --keep <sha>`. Before the fix it failed because the path split at `my`.

**Proving the test can fail:**
- I reverted the quote in `_left_way_on()`: the test failed on `assert reset in said` with the unquoted `stop` text. Restored, green.
- I reverted the quote in `_rounds_way_on()`: it failed on the same assertion with the `its branch stays at …` text. Restored, green.
- I reverted the quote in `_bring_up_behind()`'s `undo`: it failed on the `shlex.split(undo)` assertion. Restored, green.

## Loops under load

The machine's load average was between 6 and 49 on 18 cores from other builds, recorded by `uptime` before and after each loop. A throwaway pytest plugin outside the repo (`/tmp/sdlc647/repeat647.py`) ran each test 200 times.

| Test | Where | Runs | Result |
|---|---|---|---|
| stage-line test, bash and zsh | here, one worker | 400 | all passed, 332 s |
| staged-alike test, all 21 commands × 2 shells | here, one worker | 8,400 | all passed, 944 s |
| odd-name test, all 4 cases | Linux container, `--cpus 1`, worktree read-only | 800 | all passed, 126 s |

## Notes left

`notes.md` has one unticked line: the 619 autopilot test, for a seed of its own.

- FINDING: The intent assumed all three named tests were still flaky; none is. The 616 red was the pre-622 pipeline, and the 607 and 593 reds were caught and fixed during those changes' own builds. So no test changed for them. What this change adds there is the named causes and the 200-run loops. Bug 2026-12-28-5 can retire through `fixes:`.
- FINDING: 619's unrecorded red was `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` (gate-mirror run 52042763539, held for `runs/session-start.jsonl isn't a record the script wrote`). That is a fourth flaky test, outside 647's scope, and worth a bug seed of its own.

## Evidence

- `uv run --group dev pytest -q tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space`: failed before the fix, failed on each of the three reverts, then 1 passed.
- That test with `tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo`, `tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses` and `tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them`: 4 passed.
- `uv run --group dev ruff check` and `ruff format --check` on `train.py` and `test_train.py`: clean.
- `REPEAT647=200 … pytest -p repeat647 tests/test_machine.py::test_every_captured_run_leaves_one_stage_line`: 400 passed in 332.37 s.
- The same for `test_a_staged_command_behaves_as_it_would`: 8,400 passed in 944.21 s (`/tmp/sdlc647/alike.log`).
- The odd-name test in `ghcr.io/astral-sh/uv:python3.12-bookworm`: 4 passed once, then 800 passed in 126.06 s (`/tmp/sdlc647/odd.log`).
- The `set -x` probe: `bash: 0 odd of 3000`, `zsh: 0 odd of 3000`.
- Records: `git show` of the deleted build evidence for 593, 607, 611, 615, 616 and 619, and a scan of every build record since 607 for the three tests.
- Mirror: `gh run list` and `gh run view --log-failed` on the gate mirror tied 619 to run 52042763539.
- `git grep` for `git -C .*reset --keep` in the docs found only generic `<worktree>` forms in `plugins/factory/README.md` and `skills/land/resume.md`, which need no change.
- `factory.py check 647`: exit 0, remote gate run 52210521836 passed, validation passed.
