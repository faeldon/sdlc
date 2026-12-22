Spec 519 is built, uncommitted: a running patch round now blocks the landing, and its states are declared once, with tests holding every reader to them. I haven't run the full gate (R14); that's the script's to run.

## Slices
1. **Landing guard (R1–R3, R6).**
   - `PATCH_LIFECYCLE` is in `run_records.py`, and `unbuilt_signals()` reads its guard from it.
   - A running round gives the wait signal first. A state with no words of its own is still named.
   - Kept lines stay a signal until a done round names them.
2. **Kept lines offered again (R4).** `patch_kept()` now counts only done rounds. If several stopped rounds had review changes, the next round is offered all of them, not just the newest round's.
3. **Unreviewed patch on a put-back change (R5).** The new `patch_unreviewed()` uses the same reading as the amend.
4. **`status` and the board (R7, R8).** Both take their words from the new `patching_step()`.
5. **Tests holding the readers (R9–R13).** These are in the new `tests/test_patch_lifecycle.py`.
6. **Docs (R15).** The factory README, the land skill's Step 1, `REFERENCE.md`, `CONTRIBUTING.md` and `checks.md`. The land skill has a 33,000-byte limit, so I tightened its wording rather than raise the limit; it is now 32,998.

## Broken runs
Each break was put back, and the tests pass again.
- **R1, R2:** I dropped the running signal. `test_a_running_patch_round_is_a_wait_at_the_landing` and `test_auto_never_lands_a_change_being_patched` went red; in the second, `auto` really committed the change.
- **R3:** I let any round clear the kept lines. `test_land_check_signals_or_excludes_a_kept_change` went red at `running`.
- **R4:** I counted every round's ask record, not only done ones. `test_a_kept_line_is_offered_until_a_done_round_names_it` and `test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them` went red.
- **R5:** I dropped the reviewed-round rule, then separately the filter for paths that can't land. `test_a_put_back_changes_unreviewed_patch_is_a_signal` went red each time.
- **R6:** This adds no behaviour, so I made no break for it. The existing signal tests pass unedited, apart from the step R3 replaces.
- **R7:** I hid the change's stage from `patching_step()`. `test_a_put_back_changes_landing_line_follows_its_patch_round` went red.
- **R8:** I gave the board its own words. The same test went red.
- **R9:** I made a stopped round read as running. `test_both_readers_give_each_declared_state[stopped]` went red.
- **R10:** I stopped `patch-verdicts --record` recording a stop. `test_each_command_makes_its_declared_transitions_and_no_other` went red.
- **R11:** I made `needs_of()` ignore `running`, and `test_every_reader_says_what_its_cell_does[running]` went red. I also declared a `paused` state, and the missing-cell test named all nine readers.
- **R12:** The board break for R8 also added a reader missing from the table. `test_no_reader_of_the_state_is_left_out_of_the_table` named it.
- **R13:** I restored the old check for `stopped` only. `test_the_landing_takes_only_the_states_the_declaration_lets_land` went red.
- **R15:** The `checks.md` section proves this one, and it passes.

## Tests run
The three runs cited below gave 341 passed; 1,634 passed with 87 skipped; and 702 passed with 1 skipped.

`plan.md` was written before the code, and the build didn't depart from it.

## Left in `notes.md`
`skills/status/SKILL.md` still says a put-back change's line always names the landing. I left it because the spec covers only the land skill's prose, and editing it could bring that skill's paid cases into scope.

- PERSON: while a real patch round runs, run `factory.py land-check NNN` and `sdlc.py status` and check that both say to wait, the maintainer
- PERSON: run or skip the land skill's paid cases if ship finds them in scope, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py tests/test_land.py -n 4
$ uv run --group dev pytest -q tests/test_board.py tests/test_status.py tests/test_modules.py tests/test_skills.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_comment_health.py tests/test_suite_shape.py tests/test_git_reads.py -n 4
$ uv run --group dev pytest -q tests/test_train.py tests/test_prompts.py tests/test_short_questions.py tests/test_factory_agent.py -n 4
$ uv run --quiet --script scripts/sdlc.py accept 519
$ ! git grep -nE "until a patch round opened since|no patch round has named since|, a stopped patch round\)|carried fix or stopped patch round|while no patch round opened" -- docs README.md plugins scripts
$ uv run ruff check . && uv run ruff format --check .
```
