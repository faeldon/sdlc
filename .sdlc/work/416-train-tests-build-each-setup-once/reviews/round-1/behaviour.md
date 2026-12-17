VERDICT: PASS

The spec names no end-to-end command. Tier 1 has only the intent, whose outcome is that the merged train tests still pass and keep every assertion. So I ran the closest path, the merged and shrunk tests by name. All 22 passed, and no leftover name of a removed test appears outside `.sdlc/work`.

I didn't check the intent's other outcomes: that every assertion survives, that each docstring still cites its requirement ids, and that a multi-change train still lands to done on a base with no check command. I only read the builder's notes on them. Nothing I ran contradicts those notes.

## Notes
- **No `checks.md`:** the change has none, so there are no acceptance checks to read.
- **Gate record:** `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS. The attempt-1 failure was `tests/test_surface.py::test_growth_reads_each_release_tag`, a file this change doesn't touch. The builder logged it in `notes.md` as a flake under load. Attempt 2 passed with nothing changed.
- **Timings:** the file's summed duration with one worker fell from 567.0 s to 471.5 s. The whole-suite wall time didn't measurably change (440 s before, 453 s after, within the noise on a loaded machine). `notes.md` says so, and the intent calls the saving a target, not a pass mark.

## Evidence
```
$ SDLC_CPUS=${SDLC_CPUS:-2}; git grep -n -E "test_a_reading_asks_git_each_question_once|test_a_train_of_three_lands_as_three_closes|test_a_stopped_trains_rows_name_it|test_an_ejection_is_recorded_and_amended_in|test_a_fix_the_gate_needs_is_made_before_the_gate" -- . ':!.sdlc/work' | head; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_train.py -k "green_train_of_three or stacks_each_change or red_tip_ejects or rerun_resumes or stored_fix_once or gate_ejected_resolution or review_ejection_drops or step_memos or staged_path_the_replayed or sed_backup or staged_modify_delete or landed_again_by_hand or kept_change_lands_through or still_unreadable_after_its_mend or no_build_runs_unless or cant_be_recorded" 2>&1 | tail -8
```
