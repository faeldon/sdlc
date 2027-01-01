VERDICT: PASS

The change only edits tests and comments. The end-to-end path is `pytest --static`, which now includes the survey skill's budget test, and it passes.

## Notes
- **Check 1, docstring holds no count.** I expect it to pass. The docstring is now exactly `"""The modules bound to \`factory.py\` but \`name\`."""`, and "all eight others" no longer appears in `tests/test_modules.py`.
- **Check 2, static gate runs the survey budget.** I expect it to pass. `tests/static_gate.py` now has the `tests/test_skills.py::test_survey_s_skill_stays_under_its_budget` line.
- **Check 3, git bounds comments.** I expect it to pass, for these reasons:
  - The old "with 817's cuts to the landing's reads" wording is gone.
  - `READING_GIT_BOUND = 267` and `STEP_GIT_BOUND = 187` are unchanged.
  - The comments name all four guarding tests, including `TRAIN_GIT_BOUND`.
- **Gate record.** `build/round-1.gate.md` shows PASS. `build/land-accept.md` shows the three checks passing on both attempts (precheck and train). I did not run the checks myself.
- **Unrun.** Nothing.

## Evidence
I read the diff from `0ac45be...HEAD`. The code changes are one added line in `static_gate.py`, a shortened docstring in `test_modules.py`, and reworded comments in `test_train_gate.py`.

I ran `SDLC_CPUS=2 uv run --group dev pytest --static -q`. It printed `10 passed, 785 deselected in 2.17s`. I also ran the survey budget test and `tests/test_modules.py` together, and both passed.

A grep confirmed the tests the comments name exist in `tests/test_train.py`, `tests/test_land_base.py` and `tests/test_land_question.py`.
