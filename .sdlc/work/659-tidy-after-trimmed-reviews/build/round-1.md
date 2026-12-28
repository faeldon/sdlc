I've built all three parts of 659, with one finding. The first seed's premise doesn't hold: the closed landing card already keeps the left-out reviewers, so that part adds a test and no code. The full gate passed (it ran on the remote, run 52275077476). Nothing is committed.

- FINDING: Seed 2026-12-28-25's premise doesn't hold. `_record_land()` carries a round's `LEFT-OUT:` lines into every later step of that round, `close` included. The board reads them from that record until close removes the folder, and no card outlives the close. 651's own tests already pin both halves. So part 1 adds an end-to-end test and no code.

## Slices

**1. The closed landing card (2026-12-28-25).** I added `tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out`. It uses the factory's own writers: `landing.record_left_out()`, then `_record_land(..., "close")`. It checks that the card's `review` row reads `review, left out behaviour`, with the reason as its title, and that a landing that left nothing out shows plain `review`. It passed on the code as it stood, which is the finding above.

**2. The build question's wording for one skippable reviewer (2026-12-28-27).**
- `skips_clause()` now says "less the behaviour reviewer, if its builder's first report skips it with a reason" when one reviewer is skippable. The preview in `build_preview()` says "less the behaviour reviewer, if its builder skips it". With several, both read as before.
- The quoted question in `skills/build/SKILL.md` now uses the singular form.
- I didn't add a note there for the several-reviewer case. Since 651 at most one reviewer can be skippable: `light_reviewers()` adds only `behaviour` past the floor, and a host's own list makes none skippable. The note would also have pushed the skill past its byte budget (31,918 against 31,800; it is now 31,774).
- New test: `tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly`. It checks both wordings in the question and the preview, and `skips_clause()` for one, several and none.
- I updated the seven older assertions in `test_factory_depth.py` and the one in `test_skills.py` that quoted the old wording.

**3. Train tests default to the light depth (2026-12-28-26).**
- In `tests/test_train.py`, `_repo()` and `_three()` now default to `light=True`. I removed the 21 calls that passed `light=True` explicitly.
- `_repo()` now writes the light listing before `[commands]`.
- 13 train tests went red on the flip:
  - **Seven** weren't about depth. They append `round_check = "true"` to the config, which landed under `[review]` once that table came last. Moving the listing first fixes them with no change to the tests.
  - **Three** append their own `[review]` table. `_sensitive_bad()` and two tests that call `_of_two(config=...)` now pass `light=False`, so their own list sets the depth. `_of_two` gained a `light` parameter for this.
  - **Three** need every reviewer at full depth, because a resolved conflict's landing round runs the whole panel. `test_a_train_resolution_is_reviewed_before_it_closes`, `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` and `test_train_run_starts_a_rounds_reviewers_together` now say `light=False`. `_conflicting` gained a `light` parameter for this.
- The default itself is pinned by an acceptance check in `checks.md`, not a suite test, because every train test passes at either depth.

## Proving each test can fail
- **Card:** I added `and False` to the keep condition in `_record_land()`. The new board test failed on its label assertion (`('review', None) == ('review, left out behaviour', …)`). I put it back and it passed.
- **Question:** I changed `len(skippable) == 1` to `== 99` in `skips_clause()`. The wording test failed on its question assertion, where the question still said "less any of behaviour". I put it back.
- **Preview:** I made the same change in `build_preview()`. The wording test failed on its preview assertion. I put it back and it passed.
- **Fixture default:** I set `_repo()`'s default back to `light=False`. The `checks.md` block exited 1. I put it back and it exited 0.

## Docs
`git grep -n "less any of\|its builder skips\|first report skips"` across everything outside the tests and change folders finds only `factory.py` and `SKILL.md`, both brought in line. No README, `docs/` or evals file restates the clause.

## Notes
`notes.md` records the three points above and leaves one item open:
- Tests that overwrite `.sdlc/config.toml` whole after `_repo()` drop the light listing and run at full depth, as they did before this change. They could carry the listing too if the whole suite is to read light.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q -n 1 tests/test_train.py tests/test_train_lifecycle.py` right after the flip: 13 failed, 530 passed, 1 skipped (946.67s).
- After moving the listing first: the same 13 by name gave 6 failed, 7 passed.
- After the `light=False` opt-ins: the remaining 6 by name, 6 passed.
- `uv run --group dev pytest -q tests/test_skills.py tests/test_factory_depth.py tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out`: 805 passed.
- `uv run --group dev ruff check .` passed. `uv run --group dev ruff format --check .`: 523 files already formatted.
- The `checks.md` block passed with `sh -e` (exit 0); with `_repo()`'s default reverted it exited 1.
- The first `factory.py check 659` was red on two things: the build skill's byte budget (31918 > 31800) and an E501 in `test_factory_depth.py`. A second attempt didn't run because no gate slot was free within 300s.
- The final `factory.py check 659` exited 0: "Remote gate passed: run 52275077476", static tests "8 passed", and `claude plugin validate` "Validation passed". No code was edited after it.
- That run also warned that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets.
