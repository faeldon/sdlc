VERDICT: PASS

The build question and its preview now name a single skippable reviewer singly. The closed landing card's `review` row keeps the left-out reviewer. The one acceptance check should pass.

## Notes
- `checks.md` has one check, "The train fixtures default to the light depth". I read it and did not run it. It greps `tests/test_train.py` for `light: bool = True` in the signatures of `_repo` and `_three`. It also requires zero lines ending `light: bool = False) -> Path:`. I ran the same three greps by hand: the first two match at lines 829 and 1037, and the third counts 0. I expect it to pass.
- The change makes no `board.py` edit. The closed-card test passes on the existing reading, because `land-verdicts --record` writes the left-out names into a record that `land --close` doesn't overwrite. That matches the intent's open question, and the new test pins it.
- I didn't run the full suite. `build/round-1.gate.md` records the gate as PASS (`check.sh --round --remote`, exit 0).

## Evidence
The spec's path is the build question and preview wording, plus the closed landing card. I ran three named tests with `uv run --group dev pytest -q`, and all passed.
- `test_a_closed_landing_card_keeps_the_review_it_left_out` records a left-out behaviour review and then runs `_record_land(..., "close")`. The card's `review` row is still "review, left out behaviour", with the reason as its title. A landing that left nothing out shows plain `review`.
- `test_the_build_question_names_one_skippable_reviewer_singly` shows one skippable reviewer reading "less the behaviour reviewer, if its builder's first report skips it with a reason". With several, it reads "less any of … " as before. It also covers the preview wording and the empty case.
- `test_the_build_verifies_before_rework_and_states_its_depths` shows the quoted question in `skills/build/SKILL.md` matches the script's wording.

I read the diff of `factory.py`, `SKILL.md` and the tests. The code matches the intent's three outcomes.
