# 605-tests-moved-past-and-phrase-greps — entries

Retire 2026-12-26-22: taken in by 605-tests-moved-past-and-phrase-greps

## [2026-12-26-33] [nit] add a test saying whether a patch gate may run `round_remote`

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/test_patch_round.py`: a patch round's gate on `round_check` now has scope `round`, and `_gate_step` tries `round_remote` first (`REMOTE_PAIRS["round"]`, added after the file was last touched). `test_a_patch_gate_never_runs_land_remote` checks only `land_remote`; no test says whether a patch gate may run `round_remote`.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_patch_round.py
Cost: S
Value: med
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-34] [nit] exercise `_shell()` as `PowerShell` in the shell-edit test

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command` says a `PowerShell` edit is known by its cmdlets, but calls `_shell()` only as `Bash`; the code applies `PS_WRITES` to any tool, so a PowerShell call is never exercised.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_metrics.py
Cost: S
Value: low
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-35] [nit] explain `sdlc.py`'s `_GIT_MEMO` in its own `EXEMPT` entry

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/in_process.py`: `EXEMPT["_GIT_MEMO"]` explains `factory.py`'s memo, and covers `sdlc.py`'s own `_GIT_MEMO` only because the names match.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/in_process.py
Cost: S
Value: low
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-36] [nit] assert the deploy record's why when its lock can't be taken

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: No test asserts the deploy record's why "its lock couldn't be taken" (`closing.py`'s `_note_deploying` path); the lifecycle test reaches it only as a state.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_deploy.py, scripts/closing.py
Cost: S
Value: med
Raised by: 605-tests-moved-past-and-phrase-greps
