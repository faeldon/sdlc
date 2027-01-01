# Build round 1

## Slices

1. **2027-01-01-16:** `_factory_beside()`'s docstring in `tests/test_modules.py` now reads "The
   modules bound to `factory.py` but `name`.", with no count, as `_beside()`'s does.
2. **2027-01-01-22:** `tests/test_skills.py::test_survey_s_skill_stays_under_its_budget` added to
   `STATIC` in `tests/static_gate.py`, beside the retro skill's budget.
3. **2027-01-01-25:** the comments above `READING_GIT_BOUND` and `STEP_GIT_BOUND` in
   `tests/test_train_gate.py` now say each figure (254, 170) was measured again at 817, that 817's
   cuts to the landing's reads are not among the calls the bound counts, and which tests do guard
   them: `test_begin_asks_git_for_no_changes_paths` and `TRAIN_GIT_BOUND` (`tests/test_train.py`),
   `test_a_change_below_the_bound_is_never_compared_with_its_base` (`tests/test_land_base.py`) and
   `test_a_change_entry_reads_its_parts_once_but_after_a_probe` (`tests/test_land_question.py`).
   `STEP_GIT_BOUND`'s comment points to that list rather than repeating it. Neither value changed
   (267, 187).

## Proof

Each step is a line added or reworded, which only a revert could break, so each is proved by a
section of `checks.md`, not a suite test: "The factory's beside-list docstring holds no count",
"The static gate runs the survey skill's budget", and "The two git bounds say they don't guard
817's cuts, and name what does" (which also pins both limits' values). All three ran red before
the edits and green after. I confirmed each named test and `TRAIN_GIT_BOUND` exists where the
comment says it does.

## Docs

CONTRIBUTING.md's "the skills' budgets" is now true as written. No doc restates how many tests
`STATIC` holds.

- SKIP REVIEW: behaviour: the diff is one docstring, two comments and one test id added to the static gate's list, with no product code or runtime behaviour touched.

## Evidence

Each `checks.md` block, extracted and run with `sh -e` before the edits: all three exited 1. After
the edits: all three exited 0. `uv run --group dev ruff check` and `ruff format --check` on the
three files: clean, 3 already formatted. `uv run --group dev pytest -q --static`: 10 passed, 785
deselected (`STATIC` listed nine ids before; I didn't run it before the edit). `git grep -n "all eight others\|817's
cuts"`: only the new wording remains. `git grep` over README.md, docs/, AGENTS.md, check.sh and
conftest.py for a count of the static tests: none.
