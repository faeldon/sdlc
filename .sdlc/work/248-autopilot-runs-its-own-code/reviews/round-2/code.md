VERDICT: PASS

Both changes kept last round were made, and the three tests that cover them pass when run by name.

- **`train --cancel` once.** `test_a_train_in_flight_is_cancelled_once_when_the_code_changes` edits `factory.py` while a `train --run` step is in flight. It asserts exactly one `train --cancel`, and that nothing but `train` steps follow it, with no `--begin`. It would fail if the `"train" in running` branch (autopilot.py:1495) were removed.
- **Five-path caps.** `test_the_running_code_cause_names_five_paths_at_most` covers `runs[:5]` in R2's cause. `test_the_code_changed_reason_names_five_files_at_most` covers `moved[:5]` in R5's reason. Each uses six files.

## Notes
- NIT: plugins/factory/scripts/autopilot.py:1491: `code_changed()` rehashes every file of both plugins' own directories on every loop iteration. That includes the large `factory.py`, and it happens at each step completion and each park slice. It could compare file mtimes and sizes first, or only hash when a step ends. {robustness S low}
- NIT: plugins/factory/scripts/autopilot.py:`code_digests`: any stray file under an own directory (a `.DS_Store`, an editor swap file) counts as a change to the code and ends the run. Skipping dotfiles that aren't tracked would avoid a false stop. {robustness S low}
- Done well: the in-flight train test slows `wait` with a short timeout so the loop wakes often, and it blocks the train on an event until the cancel arrives, so it is deterministic.
- Ran: `pytest tests/test_autopilot.py -k "five_paths or five_files or train_in_flight"`, 3 passed. I did not run the gate.
