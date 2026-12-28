VERDICT: PASS

The round fixes the red gate. The gate failed on `test_the_factory_build_and_land_skills_stay_under_their_budgets`: `SKILL.md` was 31,716 bytes against a 31,700 ceiling. It is now 31,696 bytes, 4 under, which I checked with `wc -c` against the ceiling at `tests/test_skills.py:1893`.

The edit only rewords the `fix` bullet in `plugins/factory/skills/build/SKILL.md` into one line. It says the same thing and keeps "a red gate or off-list checks", the phrase the patch report says this change's own R11 check looks for. I found no doc that is now false or that needs a pointer.

## Notes
- FINDING: the margin is 4 bytes. Any later change that grows the build skill will trip this budget again, and the same thing already happened once in this stack. This is not a change request here.
- NIT: plugins/factory/skills/build/SKILL.md:365: the new bullet line is 101 characters, but the patch report says other lines in the skill run longer, so nothing enforces a width. {docs S low}
- Done well: the fix is minimal and leaves `checks.md` untouched.
- I read `patch-1.md`, `land-1.gate.md`, the diff against `be421c18`, `tests/test_skills.py` around the budget, and the file size. The gate was not rerun, as instructed. I did not check R11 or the acceptance checks myself and relied on the patch report for them.
