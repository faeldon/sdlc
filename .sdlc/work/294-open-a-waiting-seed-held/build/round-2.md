I've addressed all five kept changes and both nits from round 1. Only one was a code bug: the `taker` rule in `next_up()`. The rest were wording in the skills and README, or tests that could have passed without the code they cover. The named tests, ruff and the format check all pass; I didn't run the whole suite, so the gate will.

This reply replaces my last one, whose evidence the script couldn't accept. My first run of the R11, skills and suite-shape tests was chained after a Python edit, so the script didn't see it on its own. I've now run it alone: 516 passed.

**Kept changes**
- **code, `skills/intent/SKILL.md` (nit ids):** Step 0 now says `next_up.seeds` covers ideas and bugs only, and that a `[nit]` id has no standing there and is taken as before. It stops with "no entry has that id" only when the register has no entry for that id at all. `test_build_and_intent_write_the_after_wait` now checks those key words.
- **code, `scripts/sdlc.py` (`taker`):** `taker` now picks, for each seed, the first open change naming it that isn't dropped. A dropped change awaiting close no longer hides a later live change on the same seed. I added that two-change case to `test_an_after_seed_held_only_by_a_dropped_change_still_waits`. It failed before the fix (the seed stayed `waiting` with no `depends_on`) and passes after.
- **code, build `SKILL.md` (`hold_only`):**
  - `edit the intent` sends the spec-writer a revision only for a Tier 2 that has a spec draft. With `hold_only`, it rewrites the intent and runs S4 again, and no spec-writer runs.
  - The "show before asking" text shows the spec draft only when there is one. With `hold_only`, it says there has been no spend so far.

  `test_build_and_intent_write_the_after_wait` checks both phrases.
- **test, R5 group union:** `test_seed_gives_the_after_seeds_changes_as_depends_on` now asserts that `group_depends()` on two members whose `depends_on` overlap and differ gives `["009", "999", "1000"]`. It passed straight away, because the code already removed duplicates and sorted by value.
- **docs, `plugins/factory/README.md`:** it now says "a Tier 2 whose group holds no nit skips the spec-writer. Its question then offers the hold alone…".

**Nits**
- **R1 unique `depends_on`:** the R1 test has a new case where one change takes two `After:` seeds, and its number must appear once. It passed straight away, since `_standings()` already collects the numbers in a set.
- **The `edits`-only R9 case:** that case now asserts that `factory.waits_on()` reports `{"change": "009-keep-drafts", "why": "edits src/drafts.py"}` before checking the refusal. It can no longer pass when there is no wait at all.

**Tests run**
- `test_next_up.py`: 41 passed.
- The R11 test with `test_skills.py` and `test_suite_shape.py`: 516 passed.
- `test_factory_seed.py` and `test_next_up.py` together: 103 passed.

`plan.md` is unchanged and nothing new is in `notes.md`. I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_next_up.py
$ uv run --group dev pytest -q tests/test_factory_seed.py::test_build_and_intent_write_the_after_wait tests/test_skills.py tests/test_suite_shape.py -n auto
$ uv run --group dev pytest -q -n auto tests/test_factory_seed.py tests/test_next_up.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
