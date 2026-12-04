VERDICT: PASS

The change does what the intent says. `_record_land()` now passes each problem through `_placeholders(p, root)` before `land_step_text()` formats it. `landing.py` is untouched. The new test `test_a_stop_record_holds_no_path_of_this_machine` passes. It checks that the checkout path and the home path become `<path-to-clone>` and `<home>`, that `forbidden()` finds nothing, and that `read_land_step` reads the problem lines back as before. The committed `runs/land-step.md` holds no problems and no paths.

## Notes
- The intent has no `checks.md` and it is Tier 1, so there are no acceptance checks to read.
- The gate record for this round, `build/land-2.gate.md`, is `GATE: PASS` (exit 0, tree unchanged). I did not rerun the gate.
- I ran no other end-to-end path. The intent names only the test, and `landing.py` is unchanged.

## Evidence
$ cat .sdlc/work/256-land-step-placeholders/build/land-2.gate.md
$ cat .sdlc/work/256-land-step-placeholders/intent.md
$ ls .sdlc/work/256-land-step-placeholders .sdlc/work/256-land-step-placeholders/build
$ git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD --stat
$ git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD -- plugins/factory/scripts/factory.py tests/test_land.py
$ cat .sdlc/work/256-land-step-placeholders/runs/land-step.md
$ uv run --group dev pytest tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine -q -p no:xdist
