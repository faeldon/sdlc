# Notes

> What the build found on the way and left out of this change.

## Left for later

- [x] `tests/test_patch_round.py`: a patch round's gate on `round_check` now has scope `round`, and `_gate_step` tries `round_remote` first (`REMOTE_PAIRS["round"]`, added after the file was last touched). `test_a_patch_gate_never_runs_land_remote` checks only `land_remote`; no test says whether a patch gate may run `round_remote`. → nit: 2026-12-26-33
- [x] `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command` says a `PowerShell` edit is known by its cmdlets, but calls `_shell()` only as `Bash`; the code applies `PS_WRITES` to any tool, so a PowerShell call is never exercised. → nit: 2026-12-26-34
- [x] `tests/in_process.py`: `EXEMPT["_GIT_MEMO"]` explains `factory.py`'s memo, and covers `sdlc.py`'s own `_GIT_MEMO` only because the names match. → nit: 2026-12-26-35
- [x] No test asserts the deploy record's why "its lock couldn't be taken" (`closing.py`'s `_note_deploying` path); the lifecycle test reaches it only as a state. → nit: 2026-12-26-36
