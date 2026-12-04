VERDICT: PASS

Every requirement from R1 to R8 maps to a test that fails without the change. I found no CHANGE items.

## Notes

- **R1:** `test_a_register_only_move_is_told_from_any_other` covers all six cases, and the unstacked-change case as well. The git-failure case works by monkeypatching `_z_listing`, which is a real boundary.
- **R2 and R3:** `test_a_register_only_move_lands_with_no_new_gate` asserts one gate at the tip and a single stack and review for B. It also asserts no `land-2/` folder, a single gate attempt, the first-parent subjects, and that the register keeps both ideas. Under `[land] moves = 1` it asserts `moves == 0` and `register_moves == 2`, in both the reading and the `_run_end` JSON.
- **R4:** the rewritten mid-train test adds a code commit beside the `File` commit and keeps every old assert. It would fail if the code path were treated as register-only.
- **R5:** `test_a_register_only_move_racing_close_closes_next` forces a real `inbox-commit` inside a faked refused close. It then asserts the exact `moved` output, that the next reading is `close`, and that the following close merges.
- **R6:** `test_a_change_carrying_the_register_re_stacks_on_a_register_move` asserts `stack` is named again for B and that `register_moves` stays 0.
- **R7:** the four question pins are updated, and `test_the_land_question_names_register_moves` checks both the gated and ungated wording. The `rg` check for the skill's text gives one hit in `SKILL.md` and one in `landing.py`.
- **R8:** `test_a_register_only_move_outside_a_train_still_stops` pins the stop, including the "moved since" and "was gated" wording.
- **Gate record:** `build/round-1.gate.md` shows attempt 1 PASS (`./check.sh`, exit 0). The record doesn't give a test count.
- **`checks.md`:** the single check (the skill's quoted clause, via `rg -q -F`) is sound and read-only. It fails if the clause is removed from the skill, and it should pass now. I did not run it.
- **Tests I ran:** `pytest -q -n 4 tests/test_train.py tests/test_land.py -k "register or names_register or mid_train"` gave 9 passed.
- NIT: tests/test_land.py:700: the question pin is split mid-phrase across string literals, and one of the wrapped lines is awkwardly short {style S low}
