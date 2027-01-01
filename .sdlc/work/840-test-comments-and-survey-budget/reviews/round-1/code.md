VERDICT: PASS

The change matches all three items in the intent, and I found nothing that needs rework.

- **Docstring:** `_factory_beside()` no longer states a count, so adding a module can't make it wrong.
- **Survey budget:** `test_survey_s_skill_stays_under_its_budget` is now in `STATIC`. The test exists at `tests/test_skills.py:1639`.
- **Limit comments:** The two comments now say the figures were measured again at 817 and that 817's cuts aren't among the calls counted. Both name the tests that guard the cuts, and I confirmed each named test exists. Neither limit's value changed (267 and 187).
- **Gate:** `build/round-1.gate.md` records a PASS with exit 0 under `Scope: round`.

## Notes
- Done well: the comments say what each figure is and point to the guarding tests by name, so a reader isn't led to think the limits catch the cut reads coming back.
- The intent says CONTRIBUTING.md says `STATIC` runs "the skills' budgets". The diff doesn't touch that doc, and it stays true with the survey budget added.
- I read the diff and the gate record. I ran no tests, and only checked that the named tests exist.
