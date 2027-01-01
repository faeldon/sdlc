VERDICT: PASS

The diff touches only three test files, and no doc it names now says something false.

- `docs/CONTRIBUTING.md:215` says `pytest --static` runs "the skills' budgets". That is now true of the survey skill's budget too, because the change adds `test_survey_s_skill_stays_under_its_budget` to `STATIC`.
- The diff adds nothing a reader needs that another doc lacks.

## Notes
- The new comments in `tests/test_train_gate.py` name five tests as the guards for 817's cuts. I grepped for each and all five exist: `test_begin_asks_git_for_no_changes_paths`, `TRAIN_GIT_BOUND`, `test_a_change_below_the_bound_is_never_compared_with_its_base`, `test_a_change_entry_reads_its_parts_once_but_after_a_probe` and the survey budget test. I did not check that they do guard 817's cuts.
- What is done well: dropping the "eight" count from `_factory_beside()`'s docstring, so it can't go stale when a module is added.
- I read `intent.md`, the full diff, and `docs/CONTRIBUTING.md`'s references to the static set. I did not open README.md, REFERENCE.md or AGENTS.md beyond the prompt's context, because the diff touches nothing they describe.
