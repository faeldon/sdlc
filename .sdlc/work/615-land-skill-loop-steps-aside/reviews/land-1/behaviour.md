VERDICT: PASS

No CHANGE or DECISION items. Nothing failed.

## Notes
This change moves text and runs no command, so the closest path is the land skill's own tests. The spec names no other end-to-end path.

Expectations for `checks.md`. I read these and did not run them.
- **"What the loop does lives in steps.md, not SKILL.md":** I expect a pass.
  - `steps.md` holds `**What the loop does.**` and all twelve `- **\`<step>\`**` bullets.
  - `SKILL.md` holds neither the heading nor any of the bullets. Its replacement sentence uses a bold name without the `- ` list marker.
- **"SKILL.md names steps.md with the condition that reads it":** I expect a pass. `SKILL.md` says "`steps.md` says what each does: read it" and then "when the loop's exit JSON…". After whitespace is squeezed, the grep phrase matches.
- **"The land skill dropped by at least 7,000 bytes":** I expect a pass. `SKILL.md` was 32,999 bytes and is now 25,654, a drop of 7,345.
- **"The land skill's budget is unchanged":** I expect a pass. The diff of `tests/test_skills.py` does not touch the `"sdlc-factory:land": 33_000` figure.

I could not run any of these, as the rules require. I did not run the whole suite either, since the gate record holds it.

## Evidence
- **Gate record:** `build/land-1.gate.md` begins `GATE: PASS`. Its attempt 1 was a remote run that failed on an unrelated stage-line test in the command-run tests, a file this change does not touch. I did not reread the later attempts.
- **Diff:** it touches `land/SKILL.md`, the new `land/steps.md`, and two tests, plus the change folder. `test_skills.py` now splices `steps.md` back into the land skill for the as-run view. `test_retro.py` adds `steps.md` to the land skill's expected side files. The nit-marker test points at `steps.md`.
- **Moved text:** I diffed the "What the loop does" section from the base commit's `SKILL.md` against `steps.md`, ignoring blank lines. They were identical, so nothing was lost or reworded.
- **Side-file rules:**
  - `steps.md` has no frontmatter and no WAIT.
  - Its note says it is a reference and that no command in it is the session's to run.
  - `SKILL.md` names it.
  - The land skill's single WAIT stays in `SKILL.md`.
- **Tests I ran:** `pytest -n 2 tests/test_skills.py tests/test_retro.py -k "land or side or factory_skills or nit or budget"` gave 90 passed.
