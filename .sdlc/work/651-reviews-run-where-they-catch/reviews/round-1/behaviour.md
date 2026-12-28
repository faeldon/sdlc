VERDICT: PASS

## Notes

The spec names no single command a person would run. It checks each trim through tests, so I ran the closest paths its own tests exercise.

The one section of `checks.md` is *The docs name the trimmed panels* (R17). I read it and did not run it.
- **Four "gone" greps.** I expect each to find no match, so its `&& false` never runs and the section doesn't fail. They look for these phrases in `plugins/factory/README.md` and `plugins/factory/scripts/tuning.py`:
  - "a Tier 2's add the test reviewer too"
  - 'and "test" for a Tier 2'
  - "the run's full-depth reviewers read its diff"
  - "the test reviewer at Tier 2"
- **Final grep.** It needs "screenshots match the base's" in the README. I expect it to match, since the README holds that phrase.
- **Result.** I expect the section to pass.

Nothing was left unrun.

## Evidence

- **Gate record.** `build/round-1.gate.md` reads `GATE: PASS`. Its Attempt 1 ran `./check.sh` and exited 0 with the tree unchanged. I did not rerun the gate.
- **Named tests.** I ran these with `uv run --group dev pytest -q -n 1`. All 133 passed:
  - `test_a_clean_full_depth_landing_runs_no_behaviour_review`
  - `test_the_landing_behaviour_review_still_runs_when`
  - `test_a_patch_round_is_reviewed_by_the_roles_it_answers`
  - `test_a_train_round_is_reviewed_by_its_kept_roles`
  - `test_an_empty_or_gate_fault_patch_round_is_not_reviewed`
  - all of `tests/test_factory_depth.py`
  - all of `tests/test_factory_ui.py`
- **R17 phrases.** A read-only `grep -Ezc` of the four removed phrases against `plugins/factory/README.md` and `plugins/factory/scripts/tuning.py` gave 0 matches in each file. The same grep for "screenshots match the base's" in the README gave 1.
- **Untouched tests.** I did not run the board, preflight or other landing tests separately. The gate's full-suite pass covers them.
