VERDICT: PASS

## Notes

I read each check in `checks.md` and expect all four to exit 0. I ran none of them.
- **"What the loop does lives in steps.md, not SKILL.md":** I expect it to pass. `steps.md` holds `**What the loop does.**`, and `SKILL.md` has no copy. Each of the 12 step bullets (`commit` through `close`, `patch` and `marshal` included) is in `steps.md` once and in `SKILL.md` zero times.
- **"SKILL.md names steps.md with the condition that reads it":** I expect it to pass. After whitespace is squeezed, `SKILL.md` contains the phrase `` `steps.md` says what each does: read it when the loop``.
- **"The land skill dropped by at least 7,000 bytes":** I expect it to pass. `SKILL.md` went from 32,977 to 25,654 bytes, a drop of 7,323.
- **"The land skill's budget is unchanged":** I expect it to pass. `tests/test_skills.py` line 1884 still has `"sdlc-factory:land": 33_000`.

I found no nonconformance with the intent's constraints.
- **Side-file contract:** `steps.md` has no frontmatter and no WAIT. `SKILL.md` names it.
- **Reference, not steps:** its note says no command in it is the session's to run.
- **Commands stay in `SKILL.md`:** `train --run` and the rest are still there.
- **Other skill changes:** the diff touches only `SKILL.md`, `steps.md` and tests.

`steps.md` line 25 mentions `sdlc.py ship` in prose, inside the moved `commit` bullet. The gate passed, so the side-file test accepts it. It is text the intent moved as written, not a command to run.

## Evidence

- **Gate record:** `build/round-1.gate.md` shows PASS for attempts 1 and 2 (`./check.sh --round --remote`, scope round, exit 0). I did not run the gate or the suite.
- **Sizes and base:** `git merge-base` gave `9de967e1`. `wc -c` gave `SKILL.md` 25,654 bytes, `steps.md` 7,910 bytes, and 32,977 bytes for the base `SKILL.md`.
- **Bullets and heading:** a loop over the 12 step names, using `grep -cF` on `- **\`$b\`**`, counted each once in `steps.md` and never in `SKILL.md`. `What the loop does` appears 0 times in `SKILL.md`.
- **Pointer:** the `SKILL.md` lines ~262–265 show the "loop takes each step itself" sentence naming `steps.md`.
- **Tests:**
  - `_land_as_run` now splices `steps.md` back in, so tests that read the skill as a run reads it still see the text.
  - The `filed_nits` assertion and the nit-marker file list now read `steps.md`.
  - The `test_retro` expected set of land branch files now includes `steps.md`.
