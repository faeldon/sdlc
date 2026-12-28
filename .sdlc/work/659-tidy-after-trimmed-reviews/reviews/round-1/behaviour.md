VERDICT: PASS

The build question's wording, the closed-landing-card test and the flipped train-fixture defaults all behave as the intent describes. I read `checks.md` and expect it to pass.

## Notes
- **checks.md, "The train fixtures default to the light depth":** I expect it to pass. `_repo` at line 829 has `light: bool = True`, and `grep -c 'light: bool = False) -> Path:'` found no match (it printed 0). The `_three` signature line wasn't checked directly, but `light=True` is its default per the diff and the intent.
- **D1 in `decisions.md`:** the builder found that `_record_land()` already carries `LEFT-OUT:` forward through `close`, so seed 25 needed no code change. The added test, `test_a_closed_landing_card_keeps_the_review_it_left_out`, passes.
- **Several skippable reviewers:** `skills/build/SKILL.md` now quotes only the single-reviewer form, "less the <skippable> reviewer, if…". The script's several-reviewer form, "less any of …", isn't in the quoted text. I'm not raising it as a change, because `<skippable>` there can read as a list.
- **Not run:** the full suite, and `checks.md`'s commands. The gate record at `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round --remote`.

## Evidence
- I ran the board and factory-depth tests filtered to skip, left-out, clause and light. 132 passed.
- I loaded `factory.py` and called `skips_clause` directly:
  - One skippable reviewer printed ", less the behaviour reviewer, if its builder's first report skips it with a reason".
  - Two printed ", less any of behaviour and docs its builder's first report skips with a reason".
  - None printed an empty string.
- The diff of `build_preview` shows the same single-versus-several split. `test_the_build_question_names_one_skippable_reviewer_singly` pins both wordings.
