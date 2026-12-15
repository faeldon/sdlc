# Decisions

- [x] D1 (builder round 1, blocking): R11 asks for `TRAIN_GIT_BOUND` to be at most half the base branch's count. That isn't reachable: 593 before, 535 after, and the bound is set to 588 (535 + 10%). Recommend accepting the measured bound and the 10% reduction. → decided: accept 588 as built
  - OPTION: accept 588 as built — it guards against things getting worse. The driver calls each step's `cmd_*` without `main()`, and each `train --run` step is a process of its own. Even a memo that was never emptied would save only 91 more reads (569 → 478).
  - OPTION: keep R11's half — needs the fixture-template work the spec rejected, plus sharing answers across processes, which `factory.py` never importing `sdlc.py` and the per-process memo design rule out.
  - OPTION: drop R11 — no bound at all, so a regression in the train's git count goes unnoticed.
  - WHY: no memo inside one process can reach half: most of the count comes from separate step processes and test setup.
- [x] D2 (builder round 1, default): `train_running()` takes the run lock as a probe, through `_try_lock(fd, forget=False)`, and doesn't empty the memo. Going ahead with this unless told otherwise. → settled by the approver: `train_running()` is the only caller of `run_lock(probe=True)` (`landing.py:3722-3725`). It reads nothing while it holds the lock and releases it at once, so R3's aim of a fresh read after a wait is unaffected. The round 1 security review agrees, and `plan.md` explains the departure from R3's wording.
  - OPTION: probe doesn't empty — it lets the lock go at once and reads nothing under it. Without this, a train reading asks `worktree list` twice and fails 310's `test_a_reading_asks_git_each_question_once`.
  - OPTION: empty on every lock, as R3 literally says — breaks 310's test, and costs a read for nothing.
  - WHY: R3's point is a read made after a wait. A probe makes no wait and no read.
- [x] D3 (builder round 1, default): R4 is two tests, not one: `test_the_loops_run_with_no_memo` for the train and `test_the_autopilot_loop_runs_with_no_memo` for autopilot. The train test wraps `_run_one`, `_run_retried` and `_run_end` instead of `write_train`. Going ahead with this unless told otherwise. → settled by the approver: the train's loop (`_run_steps()`) makes no `write_train` call, so wrapping it as R4 words it would check nothing. `test_the_loops_run_with_no_memo` wraps the loop's own calls, `test_the_autopilot_loop_runs_with_no_memo` wraps `write_state`, and both check that the outer memo comes back emptied.
  - OPTION: two tests, train wrapping the loop's own calls — the train loop never calls `write_train` itself (every write is a step's), so wrapping it would check nothing.
  - OPTION: one test wrapping `write_train`/`write_state`, as the spec says — empty for the train.
  - WHY: autopilot's test needs `test_autopilot.py`'s `Steps` harness.
- [ ] D4 (builder round 1, finding): `test_the_step_memos_change_no_step` alone went from 16.8 s to 12.0 s on this machine, short of the intent's under-10 s. The rest of its time is spent in per-step processes and fixture git, which this change doesn't touch.
