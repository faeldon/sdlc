Both KEPT changes from round 1 are done. Each is a new test in `tests/test_autopilot.py`, and no product code changed this round. The four affected test files now pass (770 tests), and ruff's lint and format checks are clean.

To check that each new test catches what it guards, I ran them against a temporary copy of `autopilot.py` with the train-cancel step and both five-item limits removed. All three failed, and the real file is back in place.

- **KEPT C1 (train in flight):** added `test_a_train_in_flight_is_cancelled_once_when_the_code_changes`.
  - The test edits the running `factory.py` while `train --run` is in progress, and holds that step open until the loop cancels the train.
  - It asserts the loop sent exactly one `train --cancel`, and that every step logged after it is the train finishing up (`train --stop`), never a new start.
  - It also asserts nothing landed and the run's end reason is that the code changed.
  - With no other step running, the loop only wakes when a step finishes. So the test makes the loop wake often, as it would if another change's step ended beside the train; that is a test stand-in only.
- **KEPT C2 (five-item limits):** added two tests, each with six files.
  - `test_the_running_code_cause_names_five_paths_at_most`: a change touches six running-code files, and the hold reason names only the first five.
  - `test_the_code_changed_reason_names_five_files_at_most`: six files are added after the fingerprints are taken. All six are detected as changed, and the run's end reason names five.
  - To share setup, the helper `_a_change_editing` now accepts several paths at once.

`plan.md` needed no change, and `notes.md` is still empty. The decision from round 1 (leaving `__pycache__/` and `*.pyc` out of the fingerprints) still stands; I raised nothing new.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_autopilot.py -k "five_paths_at_most or five_files_at_most or cancelled_once_when_the_code_changes"
$ uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
$ uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
