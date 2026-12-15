DECISION: READY

**Why:** Round 2 passed from all five reviewers, the three changes kept in round 1 are fixed and tested, and the round gate is green. The build follows your D1 answer (bound 588). The intent's under-10 s target for `test_the_step_memos_change_no_step` was not met in the builder's or behaviour reviewer's runs (12.0 s and 12.11 s), so check that at the landing.

**Open items**
- None: no CHANGE is unresolved.

**Decisions to confirm**
- SETTLED: D2: `train_running()` is the only caller of `run_lock(probe=True)` (`landing.py:3722-3725`). It reads nothing while it holds the lock and releases it at once, so R3's aim of a fresh read after a wait is unaffected. The round 1 security review agrees, and `plan.md` explains the departure from R3's wording.
- SETTLED: D3: the train's loop (`_run_steps()`) makes no `write_train` call, so wrapping it as R4 words it would check nothing. `test_the_loops_run_with_no_memo` wraps the loop's own calls, `test_the_autopilot_loop_runs_with_no_memo` wraps `write_state`, and both check that the outer memo comes back emptied.

**For the person at ship**
- **The 10 s target (D4):** your timing on the baseline machine decides it. This change is linked to seed 2026-12-12-3, which asks for exactly that. If the test still takes more than 10 s, keep or re-file the seed rather than let it retire as done.
- **Figures to replace:** the "after" wall time in `notes.md` (664 s) was not measured with `-n auto`, so it can't be compared with 695 s. With the counting shim the same run took 873 s. The suite's git process count fell about 12% (274,170 to 240,755).
- **Your two measurement steps** don't stand in for a test the repo could run. They depend on the machine, and `test_a_driven_train_of_two_starts_few_git_processes` covers the process count unattended.
- **First in the diff:** the memo-emptying calls around each child process, wait and lock in `landing.py` and `autopilot.py` (both sensitive paths), and `git_memo_off()` around the two loops. After them, `main()`'s command-long memo in `factory.py`.
- **Test gap left:** the AST check does not require the forget to come before a child starts. All current call sites do forget first.
- **Gate scope:** the recorded gate is `./round-check.sh`. The builder's full run had two failures, both in the bash-timeouts test, which inherits an agent session's raised timeouts.
- **Published interfaces:** the spec names no host-visible change.

- IMPACT: patch — factory and `sdlc.py` commands start fewer git processes, with the same output, refusals and records.

**Undone items**
- UNDONE: `closing.py`'s `_lock_path()` and `board.py` read `--git-common-dir` themselves rather than through `sdlc.git_common_dir()`; R9 named `sdlc.py` alone. Cheap to route through it. → nit: scripts/closing.py, scripts/board.py: Read the git common dir through sdlc.git_common_dir() in closing.py and board.py {robustness S low}
- UNDONE: `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s first and third cases read `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` from the environment they run in, so they fail inside a factory agent session, which has both raised. They pass with both unset. The test should clear them itself. → dropped: already in the register as nits 2026-12-15-2 and 2026-12-15-4
- UNDONE: `STEP_GIT_BOUND` (175) left as it was: the driver's steps don't reach `main()`, so this change barely moves that figure. → dropped: the spec left lowering it to the builder, so there is no work owed
- UNDONE: pre-existing: tests/test_machine.py:2413: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the surrounding environment, so it fails inside an agent session that has raised them. It should clear both itself. → dropped: already in the register as nits 2026-12-15-2 and 2026-12-15-4
