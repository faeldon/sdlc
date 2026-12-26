VERDICT: PASS

## Notes

- **Gate.** `build/round-1.gate.md` records PASS on attempt 2 (`./check.sh --round --remote`, `Scope: round`). I did not run the gate or any test myself.
- **Coverage.** I checked that each test the spec names exists in the diff, in the file the spec gives:
  - `tests/test_train.py` holds the tests for R1, R2, R3, R4, R6, R9, R10, R11, R12, R14, R15 and R17.
  - `tests/test_patch_round.py` holds the tests for R5, R7, R8, R12's `FIXED:` shapes and R13.
  - R16's assertions are in `tests/test_land.py` and `tests/test_short_questions.py`.
  - The lifecycle tables for R17 are covered in `tests/test_patch_lifecycle.py` and `tests/test_train_lifecycle.py`. The retro ejection count for R5 is in `tests/test_retro.py`.
- **A test that can fail.** I read `test_a_train_round_gates_and_reviews_in_one_group`. It asserts one group in `_run_plan()` holding the gate and each reviewer's argv, and the reviewers-only case when the gate is already green. A split into two groups would fail it.
- **No reader of agent-written text is added.** The `- FIXED:` reader has a shape test, and `test_fixed_lines_read_in_several_shapes` covers backticks, indentation and `;`. The spec asks for no replies copied from past runs, so I raised nothing there.
- **`checks.md`, section "The landing's docs say the train patches" (R18).** I did not run it; I read it, and checked the doc text with `git` only.
  - **What it greps.** It looks in 7 doc files for `in place`, `fourth` and `terms`, and fails if "landing never edits code" is still there.
  - **Each file's `fourth` line.** The diff adds a `fourth` line to every one of them. `docs/REFERENCE.md` already had `fourth` at HEAD.
  - **Reverts it catches.** A revert still fails it in `SKILL.md`, `patch-round.md`, `README.md` and `REFERENCE.md`, because their HEAD text still said "landing never edits code". In `resume.md`, `PROCESS.md` and `AGENTS.md` the `fourth` grep is what fails a revert.
  - **What I expect.** It should pass. The section is weak on `in place` and `terms`, which are common words, but `fourth` and the negative grep carry it.
- NIT: .sdlc/work/581-landing-yes-covers-patch-rounds/checks.md:1: the `in place` and `terms` greps match text that existed before the change, so they prove little; a narrower token would be stronger {tests S low}
