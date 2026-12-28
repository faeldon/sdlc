I fixed the one failure the landing gate found. The build skill (`plugins/factory/skills/build/SKILL.md`) has a 31,700-byte budget. In the stack it came to 31,716, because a change below this one grew the file and my `fix` bullet had used up the room that was left.

- FIXED: tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets

I shortened the `fix` bullet to one line: "a red gate or off-list checks; the builder is sent its record or the off-list checks." It says the same thing, and it keeps the phrase this change's own R11 check looks for, so `checks.md` is untouched. The file is now 31,696 bytes. The new line is 101 characters, but other lines in the skill already run longer, so nothing enforces a width there. Nothing else changed, and I ran no git command.

I didn't re-run the full suite for a one-line prose edit; the skills tests and this change's acceptance checks cover it.

## Evidence

- `wc -c plugins/factory/skills/build/SKILL.md`: 31,716 bytes before the edit, 31,696 after.
- `uv run --group dev pytest -q tests/test_skills.py`: 709 passed, the budget test included.
- `uv run --quiet --script scripts/sdlc.py accept 652`: both acceptance checks passed, including *The docs name the off-list tell and no tr shape*, which reads this bullet.
