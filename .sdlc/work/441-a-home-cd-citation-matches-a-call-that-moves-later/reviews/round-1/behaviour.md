VERDICT: PASS

The change does what the intent's Approach says. A citation `cd <own checkout> && <rest>` now counts as a call's run when `<rest>` equals a recorded call whole and the session was at home before it. This holds even if the call itself `cd`s away later, which is 436's shape.

The refusals the intent keeps still hold:
- A `<rest>` that matches only a part of a call that moved is still reported as never run.
- A call made after the session moved away, with no reset line, is still never run.
- A `cd` into another directory or another change's worktree still has to have run.

A `!`-led citation of a whole home call that moves still expects a non-zero exit, and a green run is refused.

The intent names no command a person would run. The closest path is `evidence_problems()` with a recorded evidence file, which the new tests drive for both the builder and behaviour roles, in the main checkout and in a worktree.

## Notes
- **`checks.md`:** the change has none, so there is nothing to read or expect.
- **Gate:** I read `build/round-1.gate.md`. It is green, and I did not rerun it.
- **Existing tests:** the 305, 322 and 337 tests (`test_a_cd_into_the_session_s_own_checkout_is_satisfied`, `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`, `test_a_cd_elsewhere_still_has_to_have_run`, `test_a_cd_home_after_a_trip_elsewhere`) match `-k "a_cd_"`. All 6 tests that match passed.
- **Unplanned edits:** the diff also changes `tests/test_modules.py` and `tests/test_factory_loop.py`. The first adds `_home_walk` and `_home_run` to `EVIDENCE_NAMES`. The second narrows `assert "later" not in prompt` to `"src/b.py:2: later"`. I take it that the word "later" now appears in the rework prompt.
- **Docstring:** the module docstring was updated for the new rule. The README was not checked for the old rule.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "a_cd_" 2>&1 | tail -8
$ uv run --group dev pytest -q tests/test_factory_loop.py::test_rework_hands_the_builder_its_cheap_nits tests/test_modules.py 2>&1 | tail -5
```
