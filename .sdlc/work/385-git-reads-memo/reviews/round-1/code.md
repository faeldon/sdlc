VERDICT: CHANGES

- CHANGE: [correctness] tests/test_git_reads.py:215: R2's second rule, that a `Popen` child empties the memo again once it has ended, has code but no test or check that would fail without it. The AST walk only asks that each function call `_git_forget()` somewhere. From reading it, deleting the after-end calls (`run_probe`'s `finally` at `landing.py:1049`, `_run_group`'s last call at `landing.py:3799`, and the calls after `_stop(proc)` in `_serve` and `shots`) would leave it green. R5 covers only `_run_one`, which uses `subprocess.run`. Extend the walk so every function that calls `subprocess.Popen` has a `_git_forget` call after the `Popen`, not just before it. Also require one after `_stop(proc)` in `shots`, which ends the server but never calls `Popen` itself. Check that the test fails with each of those calls removed.

- NIT: tests/test_git_reads.py:234: the sleep check only asks for one `_git_forget()` anywhere in the function. `machine_slots()` sleeps four times, so three of its calls could be dropped unnoticed. Require the call as the statement right after each `time.sleep` {tests S med}

- PREEXISTING: tests/test_machine.py:2413: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the surrounding environment, so it fails inside an agent session that has raised them. It should clear both itself.

## Notes

**Done well**
- The boundaries are few and in predictable places, and the AST walk makes a new child process or sleep that skips the memo fail the gate.
- `git_common_dir()` replaces five separate reads and the old `_MAIN_ROOTS` cache with one.
- The in-process harness now treats the memo as a real process boundary would.

**Requirements**
- R1 and R3–R10 each have code and a test or harness change matching the spec, subject to the two builder defaults already in `decisions.md` (D2, the lock probe; D3, R4 as two tests).
- R11 is settled by D1.
- R12's figures are in `notes.md` with a check in `checks.md`. I read the check and did not run it.

**What I ran**
- `uv run --group dev pytest -q -p no:cacheprovider` on `tests/test_git_reads.py`, `tests/test_train.py::test_a_read_after_a_child_is_gits`, `::test_the_loops_run_with_no_memo`, `::test_a_driven_train_of_two_starts_few_git_processes` and `tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo`: 11 passed.
- I did not run the gate or the whole suite. The round's record (`build/round-1.gate.md`, `./round-check.sh`, `Scope: round`) is PASS. The tail it keeps shows no pytest count.
- I did not delete any call to confirm the CHANGE above, because this review is read-only. It rests on reading the test.
