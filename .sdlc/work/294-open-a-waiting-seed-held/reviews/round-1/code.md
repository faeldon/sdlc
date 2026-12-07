VERDICT: CHANGES

- CHANGE: [correctness] skills/intent/SKILL.md:61: the new Step 0 stops on any id that `next_up.seeds` doesn't hold and calls it "no entry has that id". `seeds` holds only ideas and bugs, so a nit's id, alone or in a group with ideas, now stops the run with a false reason. The factory also sends such groups here (`SEED_INTENT` passes every id). Say that `seeds` covers ideas and bugs only. An id the register holds as a `[nit]` has no standing and is taken as before. Stop with "no entry" only when the register has no such id. Add those key words to `test_build_and_intent_write_the_after_wait`.
- CHANGE: [correctness] scripts/sdlc.py:8071: `taker` picks the first change naming the seed (`holder`), then discards it if that one is dropped. With a dropped change awaiting close and a later live change naming the same seed, `taker` is None. Dependents then stay `waiting` and are told "no change has taken it", with no `depends_on`, which breaks R2. Pick the first live match instead, for example `next((c for ref, c in named if c in live and ref_matches(ref, e)), None)` per idea, as the spec's design says. Add that two-change case to `test_an_after_seed_held_only_by_a_dropped_change_still_waits`.
- CHANGE: [correctness] plugins/factory/skills/build/SKILL.md:344: a `hold_only` question offers `edit the intent`, but the instruction still says that for a Tier 2 it must "also send the spec-writer the change, as a revision". There is no spec draft to revise. Following it spends a spec-writer run that R9/R11 skip, and turns the hold-only ask into the ordinary one. Limit that clause to a Tier 2 with a spec draft; with `hold_only`, rewrite the intent and run S4 again. Line 341 also needs the `hold_only` case: it says to show the spec draft and that "the only spend so far is the spec-writer's run", and neither is true there.

## Notes

- NIT: plugins/factory/scripts/factory.py:8581: `if spec else None` records `spec: null` for an empty spec draft file while `hold_only` is false, so `open-seed` then says the draft changed. Use `if spec is not None` {robustness S low}

**Done well:**
- A seed's standing is computed in one place, `next_up()`, and `factory.py` reads it through the `status --json` call it already made, with no new copy of the parsing.
- `not_open()` gives `seed` and `open-seed` the same refusal wording.
- The tests cover each case where a Tier 2 with no spec draft is still refused.

**Not raised:** D1, the builder's open default (a seed held only by a dropped change still reads `building`), matches the spec's design.

**Checks run:**
- The gate record shows PASS on attempt 2. Attempt 1 failed on one unused fixture, with 4857 passed and 30 skipped. The tail kept for attempt 2 shows no test count.
- I ran `uv run --group dev pytest -q -n 4 tests/test_factory_seed.py -k "after or held_seed or hold_alone or say or why" tests/test_next_up.py`: 19 passed. The `-k` filter applied to both files.
- The three findings come from reading the code and skill text; I did not reproduce them with a test.
