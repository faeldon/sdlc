VERDICT: PASS

The change does what the intent's Outcome says. Build's overview, decisions paragraph, Step 4 heading and report, and the "what's ready" paragraph now name `/sdlc-factory:land NNN` from the main checkout first. They name `/sdlc:ship` only for what land refuses, which is an irreversible path with no `- RECOVER:` line. The README's two matching lines were also updated. The new test passes, and the gate record for round 2 is green.

## Notes
- The spec names no end-to-end command. The closest path is the new test, `test_the_build_report_names_land_before_ship`. It reads Step 4, the report part of Step 4 and the overview, and asserts `/sdlc:ship` never comes before the first `/sdlc-factory:land`. It passes.
- The change folder has no `checks.md` and no `spec.md`. It is Tier 1, so I read the intent's Approach instead.
- The other ship mentions the Approach said to leave alone are unchanged: the conflict path for a refused `fresh`, "ship's or land's", the note about running a check under a prompt, and the Out of scope list.

## Evidence
$ cat .sdlc/work/258-build-report-names-land/build/round-2.gate.md
$ git diff --stat 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD
$ git diff 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD -- plugins tests
$ uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q
