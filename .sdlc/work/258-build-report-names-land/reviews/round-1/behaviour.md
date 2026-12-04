VERDICT: PASS

The build skill's overview, decisions paragraph, Step 4 report and "what's ready" paragraph now name `/sdlc-factory:land NNN`, run from the main checkout, as the next step. `/sdlc:ship` is named only for what land refuses. I ran the new test and it passes, and the round-1 gate record is green.

## Notes
- `intent.md` has no `## ` end-to-end command, so I checked the edited `SKILL.md` text against the intent's four outcomes and ran the new test.
- The overview, decisions paragraph, Step 4 heading and report line, and the "what's ready" paragraph all match the Approach.
- The other mentions of ship (the `fresh` conflict path, "ship's or land's", the check-under-a-prompt note, Out of scope) are untouched, as the Approach says.
- The test, `test_the_build_report_names_land_before_ship`, passes. It covers the overview, Step 4, and the report portion of Step 4 before "When the person asks what's ready".
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- I did not rerun the gate. Its record is `build/round-1.gate.md`.

## Evidence
$ cat .sdlc/work/258-build-report-names-land/build/round-1.gate.md
$ git diff HEAD -- plugins tests
$ uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q -p no:xdist
