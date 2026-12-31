I've built all of 786 and left it uncommitted. The full `check` passed on the finished code, with nothing edited after it.

**What changed**
- **A cancel can no longer go unread.** If `--cancel` finds the run lock taken, it now writes the cancel file first, then tries the lock again for up to 2 seconds (`CANCEL_WAIT`). If it gets the lock, no loop was running, so it ends the run as cancelled itself. If a loop ended the run in that time, it removes its file and answers `state: ended` with that run's reason. It answers `cancelling` only while a loop still holds the run.
- **`--resume` and `--run` read the state again once they hold the lock.** So a run that ended in between shows as `ended` (or `--run` refuses it), never `resumed`. If a cancel file is waiting, both end the run as cancelled before checking whether an old step is still working. `--resume` then gives a `said` line like its other answers.
- **A failed start is now in `loop.log`:** a stamped line with the error, after the resume line, as well as in the refusal.
- **Windows:** the loop now starts with `CREATE_BREAKAWAY_FROM_JOB`. If that start is refused, it tries once more without it, and the `said` line adds that the loop may end with the task that started it. Other systems are unchanged.
- **The skill:** Step 0 now offers both ways on for a stopped run, `--cancel` and `--resume`. After Step 3 it recommends an allow rule naming `resume.command` exactly, over a broad permission mode. The plugin's README and the module docstrings were updated too.

**Tests that prove it** (in `tests/test_autopilot.py`). For each part I broke the code with an edit, ran its test by name and saw it fail on its assertion, then put the code back and saw it pass:
- **Cancel beside a brief holder:** I made it skip every retry. `test_a_cancel_beside_a_momentary_holder_ends_the_run` failed, getting `cancelling` where it expected `ended`.
- **Cancel finding the run already ended:** I removed the line that deletes the file. `test_a_cancel_finding_the_run_ended_meanwhile_says_so` failed because the cancel file was still there.
- **A waiting cancel, in `--resume` and in `--run`:** I disabled each check in turn. `test_resume_and_run_end_a_run_whose_cancel_waits` failed both times, getting `working` from `--resume` and exit 1 from `--run`.
- **Reading again under the lock:** I put back the single early read in both places. `test_resume_and_run_read_the_state_again_under_the_lock[resume]` got `resumed` where it expected `ended`, and the `[run]` case started the loop.
- **The failed-start line:** I made it write nothing. `test_a_start_that_fails_is_said_in_the_loop_log` failed, finding one log line where it expected two. Its first version failed on an `IndexError`, so I tightened it until it failed on its assertion.
- **The Windows fallback:** I flipped its condition. `test_windows_breaks_away_from_the_job_or_says_it_may_not` failed with "Access is denied".
- **The Windows flag:** I dropped it. `test_the_detach_flags_by_platform` (updated) failed with `0x208 != 0x1000208`.
- `test_a_cancel_beside_a_running_loop_is_left_for_it` and the `portable` `test_the_detached_start_runs_a_real_child` cover the rest.
- The two skill sentences are proved by acceptance checks in `checks.md`, not suite tests. Both pass.

The first full `check` was red on two rules in `tests/test_git_reads.py`: a process start and a sleep must each be followed by `_git_forget()`. I added one after each. `_start_detached` also had to be added to `OWN_ENV` in `tests/test_modules.py`.

No `plan.md`, and nothing left in `notes.md`. I raised no decisions.

One thing the tests can't settle: whether the loop actually gets out of the task's job on a real Windows machine. That stays a step for you, as the intent's open question said.

`autopilot.py` is in `[review] sensitive`, so I wrote no SKIP REVIEW line and the full panel reviews it.

- UNTESTABLE: none
- PERSON: run `autopilot --resume` from a Windows scheduled task and confirm the loop outlives the task, or that `said` warns it may end with the task, the maintainer

## Evidence

- `uv run --group dev pytest -q tests/test_autopilot.py -k "cancel or resume or detach or fails_is_said or breaks_away or real_child or still_works or again_under"`: 9 of the new or changed tests failed before the code (one passed), then 32 passed after.
- Each broken run above was a single test run by name, failing on its assertion.
- `uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py`: 931 passed, 1 failed (`test_every_host_command_gets_child_env`). It passed after the `OWN_ENV` addition.
- `uv run --group dev pytest -q tests/test_git_reads.py`: 45 passed after the two `_git_forget()` additions.
- `uv run --group dev ruff check plugins tests` and `ruff format --check`: clean.
- First `factory.py check 786`: 2 failed, 1676 passed, both in `test_git_reads.py`. Second, after the fix: green through `✔ Validation passed`.
- The two `checks.md` greps, run by hand: both `ok`.
- `git grep -n "CANCEL_WAIT|cancel_after_probe|five states"` over `docs`, `plugins` and `README.md`: README's "five states" still holds. `docs/FEATURES.md`'s resume line is still true, so it's unchanged.
- `git diff | grep` for the leftover breaks: none found.
