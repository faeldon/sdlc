Land's `SKILL.md` is now 32,985 bytes, under the 33,000 budget. It was 33,962. I got there by tightening Step 2's prose only and moved nothing to a side file. Before the edit, `test_the_factory_build_and_land_skills_stay_under_their_budgets` failed at 33,962 bytes; it passes now. All 576 skills tests pass, and the 287 metrics and feature-map tests that also read this skill pass too.

The margin is only 15 bytes. The next addition anywhere in this skill will likely push it over again, and then something will have to move to a side file.

What I cut, in Step 2:
- **The `--asking` run:** one sentence instead of three lines.
- **The short form:** the `⚠` line's list now points to Step 1's signals instead of restating them.
- **`details` and `show the details`:** each said once, in fewer words.
- **The preview clause:** shorter, and its trailing "so what the yes approves is in the dialog itself" is gone.
- **The closing paragraph:** `leave one out`, the disposition rule, where code changes go, and how to read a typed impact are each one clause now.

Everything tests check word for word is unchanged: the quoted questions, the fullest form of `details`, the 40-line sentence, `land-check --asking`'s `preview`, the `yes, with a change` wording and "it never asks for code". The rules themselves are unchanged too. No line I touched runs past 100 columns.

I ran no git command, and the decision, `spec.md` and `decisions.md` are untouched. This round answered no ledger decision, so there are no `- BUILT:` lines. `- UNTESTABLE: none`

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_skills.py
$ uv run --group dev pytest -q -n 1 tests/test_metrics.py tests/test_feature_map.py
```
