VERDICT: PASS

## Notes

All five changes kept from round 1 were made:
- **Nit ids in `/sdlc:intent`:** Step 0 now says `next_up.seeds` covers ideas and bugs only, and `test_build_and_intent_write_the_after_wait` asserts the new wording.
- **`taker`:** it now picks the first live change naming the seed. The two-change case (dropped `009`, live `010`) is in `test_an_after_seed_held_only_by_a_dropped_change_still_waits`, and the old rule would have failed it.
- **`hold_only` in build's `SKILL.md`:** both the "show before asking" text and `edit the intent` now handle the case, and the test asserts both.
- **R5's group union:** the overlapping case now asserts `["009", "999", "1000"]`.
- **Factory README:** the spec-writer skip is now limited to a group with no nit.

Both nits handed to the builder were also made. One change now takes two `After:` seeds and its number must appear once. The `edits`-only case now asserts the wait itself before the refusal.

Three of my round 1 nits are still true:
- NIT: tests/test_factory_seed.py:1568: R11's check on the intent skill doesn't assert that a `waiting` or `building` seed stops the run, so that sentence could be dropped and the test would pass. Assert a short token such as `the run stops` {tests S low}
- NIT: tests/test_factory_seed.py:1454: `missing_waits()` says it matches by value (`9` and `009` are one number), and no test writes `depends_on: [9]` {tests S low}
- NIT: tests/test_factory_seed.py:1481: R9 says the hold-only preview carries the draft intent, but the test asserts only its first line and that `## Requirements` is absent. Assert a line from the draft's Problem {tests S low}

**Coverage:** each of R1–R11 has the test the spec names, and each would fail without its code.

**Checks:** the change has no `checks.md`.

**Gate:** `build/round-2.gate.md` records `GATE: PASS` for `./check.sh`, exit 0. The 80 lines of output it keeps hold only plugin validation, so I have no suite-wide test count.

**Tests I ran:** `uv run --group dev pytest -q -p no:cacheprovider` on these five, in the foreground, 5 passed:
- `test_a_seeds_standing_names_each_after_seed_and_its_change`
- `test_an_after_seed_held_only_by_a_dropped_change_still_waits`
- `test_seed_gives_the_after_seeds_changes_as_depends_on`
- `test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec`
- `test_build_and_intent_write_the_after_wait`
