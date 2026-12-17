I'm submitting the build for review. The previous builder session timed out (it hit its 3-hour limit) before it could report, but the work was already in the worktree. This session I reviewed it against the intent and reran the 17 touched tests by name, which collect as 22 cases: all 22 passed in 106 s. Only `tests/test_train.py` changes, and nothing is committed.

**Slices built** (the plan's six groups, all done):
1. **Green train of three, driven once.** `test_a_green_train_of_three_gates_once` now also holds R17 and both git-call limits (310 R2 and 326 R6). It does one strict drive, and one list of git calls serves both limits.
2. **Three changes to the first close.** `test_a_train_stacks_each_change_on_the_one_before` also holds 310 R1, then stops the train and checks R11 and the stop rows (180 R4, 174 R4).
3. **Red tip.** `test_a_red_tip_ejects_the_change_at_fault` also holds the ejection-row checks (174 R4). `test_an_ejection_that_cant_be_recorded_still_ejects` now builds two changes instead of three.
4. **`resolve --continue` refusals.** The four staged-path cases and the two sed backup suffixes now each run in turn in one repo instead of being parametrized. Each case adds one check: once undone, the worktree's status (outside the change's own folder) is back to what it was. The one final `--continue` then finishes the rebase.
5. **Shrinks.** The two land-it-again tests and the unreadable-reply test now build two changes. `test_no_build_runs_unless_a_change_calls_for_it` builds one change per case.
6. **Folds.**
   - R9 moved into the rerun test, which is still a train of three that lands to `done` on a base with no `[commands] check`.
   - The gate-needs test (154) moved into the stored-fix test. Its check is red until the fix is made.
   - The gate half of the resolution test moved into the replay test. The review half is renamed `test_a_review_ejection_drops_its_resolution`.
   - The 385 R11 git-process count now runs on the step-memo test's memo-on run.
   - The staged modify/delete cases now all assert a clean status, and one of them is driven to `done`.

**Tests:** none were added. Every assertion moved into the test that now holds it, and every requirement id stays in that test's docstring. Two merges changed what a test can show:
- In the unreadable-reply test, "1 and 3 land" became "1 lands", because it now has two changes. The case it no longer shows, a later change re-stacking and landing after the ejected one, is covered by `test_a_kept_landing_change_ejects_only_its_change`, and the docstring now points there.
- In each `--continue` case, the old last check (undone, the resolution goes through) can now run only once, at the end. In its place each case gets the status check from slice 4.

Both are recorded in `notes.md`.

**Renamed or removed tests:** none is named elsewhere. A `git grep` outside the register (whose seed text is history) found no mention in `tests/in_process.py`, `tests/test_records_ledger.py` or the docs.

**`plan.md`:** unchanged. The build matches it.

**`notes.md`:** records where each test went, and the timings from the earlier session's runs on a shared machine:
- **`tests/test_train.py`, one worker:** 567.0 s before, 471.5 s after (−95.5 s). The intent's ~289 s target was read before change 396 made the file about 2.3 times faster; these merges still save about half the time of the tests they touch, which is the share the read expected.
- **Whole gate:** no measurable change in wall time (CPU down 38 s, wall up 13 s, one run each on a loaded machine). Settling it would take several alternated runs on a quiet machine.

I didn't run the full suite this session; the gate runs it next.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "test_a_green_train_of_three_gates_once or test_a_train_stacks_each_change_on_the_one_before or test_a_red_tip_ejects_the_change_at_fault or test_an_ejection_that_cant_be_recorded_still_ejects or test_a_rerun_resumes_the_train_and_a_second_refuses or test_a_sed_backup_is_named or test_a_staged_path_the_replayed_commit_doesnt_own_is_refused or test_a_staged_modify_delete_resolution_lands or test_a_modify_delete_conflict_reaches_the_resolver_and_lands or test_a_change_landed_again_by_hand or test_a_kept_change_lands_through_a_fix or test_a_reply_still_unreadable_after_its_mend or test_no_build_runs_unless_a_change_calls_for_it or test_train_run_makes_the_stored_fix_once or test_a_review_ejection_drops_its_resolution or test_a_gate_ejected_resolution_is_replayed or test_the_step_memos_change_no_step"
```

The red gate looks like a one-off failure under load, not something this change caused, so I changed no code. Rerun with nothing changed, the full gate passed: 6,367 tests passed and 76 were skipped, and lint, format and plugin validation passed too.

**What failed:** the only failure in round 1 was `tests/test_surface.py::test_growth_reads_each_release_tag`. That file isn't one this change touches. The failing step was a `git add -A` in the test's own scratch repo, which exited 128. The gate's output doesn't include git's error message, so the exact cause is unknown. That run had 6,366 passes against the one failure.

**What I checked:**
- Run on its own, the test passes (1 passed in 3 s).
- The full gate, rerun through the factory's `check` with the tree unchanged, passed.

**Follow-up:** I didn't edit `test_surface.py`, which is outside this change's scope. I added an unticked line to `notes.md` so the failure gets a look if it happens again.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 0 tests/test_surface.py::test_growth_reads_each_release_tag
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 416
```
