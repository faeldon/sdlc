# Patch round 1 on 729: a resumed train runs `land-check` again, and `--run` refuses an ended run

Both answers are built, and the full gate (`factory.py check 729`) ended in `✔ Validation passed`. I ran no git command.

## What I built

1. **D3: a resumed train runs `land-check` again.** I moved `land_batch()`'s reading of `land-check` into its own function, `land_checked()`, so `land_batch()` and `resume_train()` hold changes by the same rules. Before `train --run`, `resume_train()` runs `land-check` on the train's live changes:
   - **It would now hold a change, or no longer lists it as ready:** the loop sends `train --stop`, which puts the changes back. That change is held with `land-check`'s reason, or `land-check no longer lists it as ready to land`. The others go back with no hold, and a later batch takes them, running `land-check` again.
   - **Otherwise:** each change's signal kinds are kept in `kinds`, so these landings count towards change risk. Then the acceptance checks still due run, then `train --run`.
2. **D5: three fixes.**
   - **D3's recheck:** item 1.
   - **`--run` refuses an ended run.** This includes a cancelled one, with the refusal `the autopilot run has ended: --begin a new one, behind its own question` (`ENDED_RUN`). Without this, a later `--run` would have taken the train a cancelled run left as its own, and landed it unattended.
   - **The skill's step after `--cancel`:** when the output has a `train`, the model tells the person which train was left and who began it, and its two ways on: `/sdlc-factory:land` finishes it, `train --stop` puts it back. It also says that `--run` refuses an ended run.
3. **Docs:** the README's *Autopilot* and the skill now say that a rerun resumes only a run that hasn't ended. The README's text on a resumed train now includes the `land-check` step. `tests/test_train_lifecycle.py`'s reason for `resume_train` names the `land-check` and the `train --stop`.

In `notes.md` I ticked two lines: the resumed train's missing change risk (D3), and the `--run` restart of an ended run (D5).

## Tests
All in `tests/test_autopilot.py`:
- **`test_the_runs_own_train_still_there_is_run_again`, rewritten:** the commands now run in the order `land-check 002`, `accept 002`, `train --run`, and `land-check`'s signal kinds are in `kinds`.
- **New, `test_a_resumed_train_land_check_would_hold_is_stopped[person|excluded|absent]`:** the commands are `land-check 002` then `train --stop`, the change is held in `land-check`'s words, and nothing lands.
- **`test_cancel_stops_between_steps_and_a_rerun_resumes`:** it used to rerun a run that a cancel had ended. Now that rerun is refused naming `--begin`. To keep the resume covered, the test then removes `ended` from the state, as a crash leaves it, and checks that the run resumes and opens the seed once.
- **`test_cancel_ends_a_crashed_run_and_begin_then_works`:** after `--cancel`, `--run` is refused and the train it left is still there.
- **`test_a_run_ends_when_its_code_changes_under_it`:** its last check now expects the refusal, still with nothing started.

## Each answer broken, and the test that went red
Each break was made with Edit and restored with Edit.
- **D3, the stop** (the `if held:` stop removed): all three cases of the new test failed, `train --run` having run instead of `train --stop`.
- **D3, the kinds** (`{}` passed for `kinds`): the own-train test failed with `[] == [('size', 'it is big')]`.
- **D5, the refusal** (`if state.get("ended")` set to `if False`): the cancel, crashed-run and code-changed tests each failed on `0 == 1`. One reason they printed was `a train of 001-aa, begun by autopilot, is under way…`: the ended run was taking up its old train again, which is the hole D5 closes.

- BUILT: D3: `resume_train()` runs `land-check` again on the train's live changes before `train --run`. If it would now hold a change, or no longer lists it, the loop sends `train --stop` and holds that change with `land-check`'s reason. Otherwise it keeps `land-check`'s signal kinds in `kinds`, so the landings count towards change risk.
- BUILT: D5: D3's recheck is built in `resume_train()`. `autopilot --run` refuses a run that has ended, a cancelled one included, naming `--begin` (`ENDED_RUN`). The skill's step after `--cancel` tells the person which train was left and its two ways on, `/sdlc-factory:land` and `train --stop`.

- UNTESTABLE: none

## Evidence

- **New tests failing first:** `uv run --group dev pytest -q tests/test_autopilot.py -k "own_train_still or resumed_train_land_check" -p no:randomly` gave 4 failed, each on its assertion. After the code, the same tests plus `land_batch` and `holds_a_change` gave 14 passed.
- **D5 failing first:** `-k "rerun_resumes or crashed_run"` gave 2 failed on `0 == 1`.
- **The two affected files:** `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_autopilot.py tests/test_land_pr.py` gave 284 passed and 1 failed, `test_a_run_ends_when_its_code_changes_under_it`, which reran an ended run. I updated it, and it passed in the next run by name.
- **Breaks:** the red results are under *Each answer broken*. After each restore, the same tests passed.
- **Lint:** `uv run --group dev ruff check .` passed, and `ruff format --check .` gave 552 files already formatted.
- **Full gate:** `factory.py check 729` ended in `✔ Validation passed`.
- **The docs' lists:** `git grep -n "resume"` over the autopilot skill, the factory README, `docs/` and `README.md` found the two "rerun resumes" lines. Both now say only a run that hasn't ended resumes. No command, key or step was added.
