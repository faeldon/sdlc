I'm done checking: the build from the earlier session is complete and matches `plan.md`. I changed nothing except a temporary edit to see R5's test fail, which I put back.

## Report — round 1 (build)

**What this change does.** R2, R3, R7 and R9 are done in full and pinned by their tests. R11 is the one requirement not met: the train's git count drops only about 10%, not by half (blocking decision below).
- `factory.main()` keeps git's read-only answers for the whole command (R1).
- The memo is emptied before every child process, and again after a `Popen` child ends: in `factory.py`, `landing.py` and `autopilot.py`. `autopilot.pushed()` now reads through `factory._git_call()` instead of its own `subprocess.run` (R2).
- The memo is emptied on each lock `_try_lock()` takes, and after every sleep: in `factory.py`, `landing.py` and the `_pause()` in `autopilot.py`, `holding.py` and `parking.py` (R3).
- New `git_memo_off()`: `landing._run_loop()` and `autopilot.run_loop()` now run with no memo open (R4).
- `tests/in_process.py`: a step now starts with no memo of its own and leaves the parent's memo emptied, instead of being refused (R6).
- The factory reads a checkout's common dir once a process (`_COMMON_DIRS`) and its main checkout once (`_MAIN_CHECKOUTS`), never keeping a failed read. Both are in `RESET`, and `_bound()` now resolves `factory` (R7).
- `sdlc.py`'s `_change_trees()` reads `worktree list` once and probes for a rebase only where no branch is out, through a new helper `_checkouts()` (R8).
- `sdlc.py` has a new `git_common_dir()`. `main_root()` and the four direct readers go through it, and it replaces `_MAIN_ROOTS` (R9).

**Tests added, and what each proves.** All are in `tests/test_git_reads.py` unless named otherwise:
- R1: `test_a_factory_command_asks_each_read_once`
- R2: `test_every_child_process_empties_the_memo`, an AST walk with `NO_REF_MOVES` giving a reason for each exemption
- R3: `test_a_lock_or_a_wait_empties_the_memo`, checking behaviour plus an AST walk over every `time.sleep`
- R4: `test_train.py::test_the_loops_run_with_no_memo` and `test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo`
- R5: `test_train.py::test_a_read_after_a_child_is_gits`, with real processes. With `_run_one()`'s `_git_forget()` taken out it failed (an `AssertionError`); with the line back it passes.
- R6: `test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents`
- R7: `test_the_factory_keeps_a_checkouts_constants`, plus `test_land.py::test_every_module_cache_is_reset_or_named` now seeding the new caches
- R8: `test_change_dirs_lists_worktrees_once`
- R9: `test_the_common_dir_is_read_in_one_place`
- R10: `test_each_landing_step_opens_one_memo_for_its_call` now checks that no memo outlives `main()`
- R11: `test_train.py::test_a_driven_train_of_two_starts_few_git_processes`, with `TRAIN_GIT_BOUND = 588`
- R12: `checks.md`'s `## The measurements are recorded`, which passes

`PROSE_CAP` goes from 28 to 29, because `test_git_reads.py` reads the scripts' source.

**Named tests run:** 17 passed, covering every test above plus `test_the_step_memos_change_no_step`, `test_the_memo_changes_no_reading` and `test_a_docstring_edit_on_this_repo_is_bounded`.

**Full suite** (`factory.py check 385`): ruff and the format check were clean. Pytest gave 6,298 passed, 62 skipped and 2 failed, in 680 s. Both failures are cases of `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`. The test reads the `BASH_*_TIMEOUT_MS` variables from whatever environment runs it, and this agent session has both raised; this change doesn't cause it. With both unset, all 3 cases pass. This is already listed in `notes.md` for later. `claude plugin validate` didn't run because pytest failed first, so that command exited 1 and isn't cited below.

**`plan.md`:** no change; it matches what was built. The R4 tests and the run-lock probe it describes are the two defaults below.

**`notes.md` left unticked:**
- `closing.py` and `board.py` still read `--git-common-dir` themselves instead of through `git_common_dir()`.
- The environment-sensitive `test_machine.py` test above.
- `STEP_GIT_BOUND` left at 175.

**Measurements** (in `notes.md`):

| | before | after |
|---|---|---|
| git processes, whole suite | 274,170 | 240,755 |
| wall time | 695 s | 664 s, at a gate's share of a shared machine, not `-n auto` |
| `test_the_step_memos_change_no_step` alone | 16.8 s | 12.0 s |

The 12.0 s misses the intent's 10 s target on this machine.

- DECISION: [blocking] R11 asks for `TRAIN_GIT_BOUND` to be at most half the base branch's count. That isn't reachable: 593 before, 535 after, and the bound is set to 588 (535 + 10%). Recommend accepting the measured bound and the 10% reduction.
  - OPTION: accept 588 as built — it guards against things getting worse. The driver calls each step's `cmd_*` without `main()`, and each `train --run` step is a process of its own. Even a memo that was never emptied would save only 91 more reads (569 → 478).
  - OPTION: keep R11's half — needs the fixture-template work the spec rejected, plus sharing answers across processes, which `factory.py` never importing `sdlc.py` and the per-process memo design rule out.
  - OPTION: drop R11 — no bound at all, so a regression in the train's git count goes unnoticed.
  - WHY: no memo inside one process can reach half: most of the count comes from separate step processes and test setup.
- DECISION: [default] `train_running()` takes the run lock as a probe, through `_try_lock(fd, forget=False)`, and doesn't empty the memo. Going ahead with this unless told otherwise.
  - OPTION: probe doesn't empty — it lets the lock go at once and reads nothing under it. Without this, a train reading asks `worktree list` twice and fails 310's `test_a_reading_asks_git_each_question_once`.
  - OPTION: empty on every lock, as R3 literally says — breaks 310's test, and costs a read for nothing.
  - WHY: R3's point is a read made after a wait. A probe makes no wait and no read.
- DECISION: [default] R4 is two tests, not one: `test_the_loops_run_with_no_memo` for the train and `test_the_autopilot_loop_runs_with_no_memo` for autopilot. The train test wraps `_run_one`, `_run_retried` and `_run_end` instead of `write_train`. Going ahead with this unless told otherwise.
  - OPTION: two tests, train wrapping the loop's own calls — the train loop never calls `write_train` itself (every write is a step's), so wrapping it would check nothing.
  - OPTION: one test wrapping `write_train`/`write_state`, as the spec says — empty for the train.
  - WHY: autopilot's test needs `test_autopilot.py`'s `Steps` harness.
- FINDING: `test_the_step_memos_change_no_step` alone went from 16.8 s to 12.0 s on this machine, short of the intent's under-10 s. The rest of its time is spent in per-step processes and fixture git, which this change doesn't touch.
- PERSON: count the suite's git processes and time it on the base branch and on this change, on the baseline's 10-core machine with the counting shim (the spec's Verification), and replace `notes.md`'s figures. The maintainer.
- PERSON: time `test_the_step_memos_change_no_step` alone on the baseline machine (Verification). The maintainer.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_git_reads.py tests/test_train.py::test_the_loops_run_with_no_memo tests/test_train.py::test_a_read_after_a_child_is_gits tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_the_memo_changes_no_reading tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
$ uv run --group dev pytest -q tests/test_train.py::test_a_read_after_a_child_is_gits
$ m=$(sed -n '/^## Measurements/,/^## [^M]/p' .sdlc/work/385-git-reads-memo/notes.md) && printf '%s\n' "$m" | grep -Eq '^- git processes: before [0-9][0-9,]*, after [0-9][0-9,]*' && printf '%s\n' "$m" | grep -Eq '^- wall: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s' && printf '%s\n' "$m" | grep -Eq '^- test_the_step_memos_change_no_step: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s'
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait

## Report — round 1, resumed on D1

You accepted 588 as built (D1), so the code didn't change: `TRAIN_GIT_BOUND` stays 588 (535 measured, plus 10%), and R11 is closed as built.

**What changed this time:** one comment edit in `tests/test_train.py`. The comment above `TRAIN_GIT_BOUND` used to say "the decision this build raised". It now says the bound was accepted as built, decisions.md D1.

**Tests run:**
- `test_train.py::test_a_driven_train_of_two_starts_few_git_processes`: 1 passed.
- `ruff check` and `ruff format --check` on `tests/test_train.py`: both clean.

I didn't rerun the full suite: nothing else changed since round 1's run. That run had one known failure, `test_a_sessions_bash_timeouts_make_room_for_the_wait`, which only fails inside an agent session because it reads the session's raised `BASH_*_TIMEOUT_MS` values. With both unset it passes.

**Still open, and not raised again:** D2, the run-lock probe that doesn't empty the memo, and D3, R4 as two tests. Both are being built as stated.

**`plan.md`:** no change. **`notes.md`:** no change; the three items left for later are still there.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes
$ uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
