VERDICT: PASS

I found no failing requirement. I ran the 45 tests that cover R1–R18, and they passed. I did not run an end-to-end landing, so the question wording in R16 is covered only by the tests.

## Notes
- **`checks.md`, "The landing's docs say the train patches":** I expect it to pass. I read it without running it. Each of the seven files it names (`land/SKILL.md`, `land/resume.md`, `build/patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md`, `AGENTS.md`) now holds "in place", "fourth" and "terms". None still says "landing never edits code".
- **The spec's R16 about the land skill's `details` text:** `SKILL.md` has no literal copy of the new short line. It shows the dialog and has the script print `details`. The wording lives in `landing.py` as `PATCHED_SAID` and `PATCHED_SHORT`, which `land_question()` and `land_short()` use. The tests cover the question wording, so I don't count this as a failure.
- **Not run:** I didn't run the paid skills' cases, the remote gates, or a real landing where a tip goes red or a landing review keeps a change. The spec lists those as the person's checks.

## Evidence
- **Gate:** I read `build/round-1.gate.md` and did not rerun the gate. It records `GATE: PASS`, from `./check.sh --round --remote`, exit 0.
- **Tests:** I ran `pytest -n $SDLC_CPUS` with `-k` on the test names the spec gives for R1–R18. They cover:
  - the in-place patch for a red, and for kept lines;
  - autopilot never opening a round;
  - the ask lines, `patch_opener`, and the reviewers by kind;
  - gate and review in one group, and a fix triggering a fresh review;
  - the arbiter, the amend before the stack moves, and the empty gate round;
  - the fourth-round cap, the three loop halts, and `FIXED:` line shapes;
  - the terms change, the killed round resuming, and the put-back.
  
  45 passed in 121s.
- **Docs and question text:** I grepped each doc named in `checks.md` for its required words and for the old sentence. `landing.py` holds the new gate clause and the `PATCHED_SHORT` line, "A red or a kept change is patched in place, up to 3 rounds a change."
- **Working tree:** I checked it only. It has the expected modified files and the new files `tests/prompts/patch-*.txt`.
