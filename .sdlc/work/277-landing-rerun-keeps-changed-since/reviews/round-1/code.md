VERDICT: PASS

The fix is a one-condition change in `_unreviewed_at_test()`, and it covers the intent's outcome. A `land` rerun after a failed commit now reads the changed-since-review paths at `stage: shipped`. Its commit then carries "Changed since its last review: …" and `unreviewed=<n>`, as the first attempt would have. I did not run the new test; I read it and the code. The gate record, `build/round-1.gate.md`, ends in "Validation passed".

## Notes
- Correctness: the guard `stage == "shipped" and _commit_failed(root, folder)` is the right one. `_commit_failed` is true only when `HEAD` has no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. A change already landed, or one a person shipped and committed by hand, still reads nothing. With no commit made, no landing rebase has moved a file, so the rerun reads the same snapshot as the first attempt.
- Both callers, `cmd_land_check` and `cmd_land`, go through this one function, so the batch signals and the landing commit stay consistent after a failed commit.
- The test reproduces a failing commit hook and checks that `land-check` shows the signal at `shipped`. It then checks the rerun's commit body and `unreviewed=1` on `Sdlc-Landed`, and that a landed change reads nothing. It would fail without the change.
- Tests run: none myself. I read the gate record.
- NIT: plugins/factory/scripts/landing.py:1253: the docstring's "(277)" ticket reference is the only one of its kind in the file, so it may not match local style {style S low}
