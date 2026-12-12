VERDICT: PASS

The end-to-end path the intent describes still works on the rebased build (`e2be4b81`). In the train test, a fix removes one section from the change's `checks.md`. `land-fix --commit` amends it into the change's commit, which says `Fixed while landing (land-1)`. The loop then runs the gate, sends the changed `checks.md` to the approver and runs the landing review. Both changes land, with none ejected or stopped.

In the second test, an edit to `intent.md` or a new `plan.md` counts as a fix. Changing only `runs/`, `build/` and `decisions.md` is still refused and amends nothing.

## Notes

- **`checks.md`:** this change has none, so there is no acceptance check to read or predict. It is Tier 1 and has no `spec.md`, so I worked from the intent's Outcome and Approach.
- **`spec.md` fixes:** the intent lists `spec.md` among the documents a landing fix may edit, but a builder session that edits it still stops at `runs/edited.md`. This is settled as D2 in `decisions.md`, so I haven't raised it again. I didn't run that case.
- **No live landing:** I didn't run a real `/sdlc-factory:land`, which would make paid model calls. The train test stands in for it, with a fake `claude` as the builder and approver.
- **Suite:** the gate record `build/land-1.gate.md` shows `GATE: PASS` for `./check.sh` on this build. I ran only the two new tests.

## Evidence

$ uv run --group dev pytest -q tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix
