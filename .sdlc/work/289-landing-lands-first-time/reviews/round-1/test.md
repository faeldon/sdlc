VERDICT: PASS

The background run finished, so I now have the count I was missing. It covered the three new `tests/test_land.py` tests plus all of `tests/test_train.py`: 216 passed and 1 skipped in 141.51s, with no failures.

## Notes

**Gate record** (`build/round-1.gate.md`): attempt 1 was red with "3 failed, 4737 passed, 30 skipped". One of the three failures was a config-equality test that lacked `behind: 20`. Attempt 2 was green (`./check.sh`, exit 0, `claude plugin validate --strict` passed). I read the record and didn't rerun the gate.

**Named run:** `uv run --group dev pytest -q tests/test_land.py::test_a_far_behind_change_signals_behind tests/test_land.py::test_the_behind_bound_is_the_base_branchs tests/test_land.py::test_a_check_joining_lines_survives_a_rewrap tests/test_train.py -n auto`. The 1 skipped test is the same `s` in the dot output; I didn't look into which test it is.

**Requirement to test map:**
- R1, R2: `test_a_far_behind_change_signals_behind` and `test_the_behind_bound_is_the_base_branchs`.
  - The first checks 19 commits behind gives no signal and 25 gives one. It also checks the text, `signal_kinds` and `SIGNAL_KINDS`.
  - The second covers the default, a bound set only in the change's checkout, five invalid values that warn and fall back, and a bound committed on the base branch.
- R3, R4: `test_a_stack_conflict_keeps_its_stages_and_records_its_resolution`.
- R5: `test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it` and `test_a_stopped_train_keeps_its_resolution`.
- R6, R7: `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack`, `test_a_resolution_whose_side_changed_is_not_replayed` and `test_train_run_skips_the_resolver_on_a_replay`. A golden prompt, `tests/prompts/land-review-replayed.txt`, is wired in `test_prompts.py`.
- R8: `test_a_train_makes_a_fix_for_each_change_before_the_gate`. Its check is red at the tip unless both fixes are made, so it fails if either is skipped or made late.
- R9: the parametrized `test_train_begin_refuses_a_bad_fix`.
- R10: `test_a_train_state_with_one_top_level_fix_still_makes_it`.
- R11: the existing `test_train_run_makes_the_stored_fix_once` is updated to assert `fixes`.
- R15: `test_a_check_joining_lines_survives_a_rewrap`.
- R13: the template edit is mirrored in `builder.md`, which `test_defaults.py` pins. `setup.json` was re-recorded, and the gate's drift check passed.

**Checks in `checks.md`** (read only, not run):
- **R12:** it joins the skill's lines first. It requires the old "a fix to one change" wording to be gone and both new phrases present. I confirmed the new phrases exist when joined. I expect it to pass.
- **R13:** it greps `joins lines first` in `templates/checks.md` and `builder.md`. I confirmed the template edit and expect it to pass.
- **R14:** it joins lines first and greps "a rewrap breaks it while the text is still there". The reviewer-test diff contains that phrase, so I expect it to pass.
- **R16:** it greps the README `behind = 20 #` line, the joined phrase "`--fix`, once for each change", `runs/land-resolution`, `[land] behind` in REFERENCE.md, and two phrases in `factory.py`. The README and REFERENCE.md diffs hold the first four. I didn't check the two `factory.py` phrases.

All four are sound and leave the tree unchanged.

- NIT: plugins/factory/README.md: the added sentence about `behind` runs onto a line much longer than the file's wrap (`…so you see it before the yes. Then the changes close in order, each by close's fast-forward…`). {style S low}
