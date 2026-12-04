All four files are resolved. The question-wording tests in `test_land.py` and `test_train.py` pass, and no conflict markers are left.

Every conflict was the same one: 270 changed the "up to N times" clause and 275 changed the answer list. The two edits touch different parts of the sentence, so I kept both. The question now reads "…up to N times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order, pushed as git.push says? (yes / yes, with a change / leave one out / no)".

- **From 270:** the parenthetical clause about register-only moves, in `land_question()`, its docstring, and the `SKILL.md` question text.
- **From 275:** `yes, with a change` in place of `yes, with a fix`. I also kept its docstring note "(a fix, another impact, or both, 275 R2)" and its "as shown, or the one you give" wording, which had merged cleanly.

The tests (`tests/test_land.py` ×3, `tests/test_train.py` ×1) expect the same merged text.

281, 282 and 283 had no part in these conflicts.

I did not run the full suite; the cited run covers only the tests whose names contain "question".

## Evidence

$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/landing.py plugins/factory/skills/land/SKILL.md tests/test_land.py tests/test_train.py && uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question" -p no:cacheprovider
