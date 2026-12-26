VERDICT: PASS

Every requirement from R1 to R22 has a test or a `checks.md` section that would fail without it. The merge's two conflict resolutions, both in `status`, left the groom tests passing.

## Notes
- **Gate record.** There is no `build/land-1.gate.md` yet. The latest gate record is `build/round-2.gate.md`: `./check.sh --round --remote`, Scope: round, PASS. The landing's own full `check` runs after this review. I did not run the gate.
- **Merge resolution.** `build/land-1.md` says the builder ran only a compile check after the merge. Nothing else in the record shows `status` run after it. The status tests do the checking: `test_status_says_groom_due` and `test_status_moved_is_within_groom_moved`. They pass and cover the `Groom due:` line.
- **Test run.** I ran `tests/test_groom.py`, `tests/test_skills.py` and `tests/test_retro.py` with `-k "groom or retag or wait"`, `-n 2`, in the foreground. 103 passed.
- **Requirement to test map.**
  - R1–R16 map to the named tests in `tests/test_groom.py`, plus `test_a_groom_commit_is_the_plugins` in `tests/test_retro.py` (R15). `groom` is in the readers list in `tests/test_readiness.py` (R6).
  - R17 and R18 map to `test_idea_takes_groom` and `test_idea_groom_asks_one_question` in `tests/test_skills.py`.
  - R22 maps to `idea-groom` in the `STOP_CASES` table of `tests/test_evals.py`.
  - R9 counts `sdlc._git` calls at two register sizes, so it can fail.
  - The 591 fix that stops a change's own `plan.md` or the register moving a seed has its own test (`tests/test_groom.py:662`).
- **`checks.md`.** All three sections test fixed phrases in prose files, so they can fail. Each joins the lines and squeezes the spaces before grepping, and each greps short fixed strings. I ran none of them. They are the landing's to run through `accept`.
  - *The groom pass says its steps* (R19): I expect it to pass, since `groom.md` holds each listed phrase.
  - *Status picks Groom due after Retro due* (R20): I expect it to pass.
  - *The docs name the groom* (R21): I expect it to pass.
- NIT: tests/test_groom.py:477: `test_groom_due_rule` runs seven cases and the groom-reset sequence in one function, so the first failure hides the rest. `pytest.mark.parametrize` would report each on its own {tests S low}
