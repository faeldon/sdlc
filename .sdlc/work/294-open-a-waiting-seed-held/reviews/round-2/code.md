VERDICT: PASS

## Notes

All five changes kept from round 1 were made:

- **Nit ids in intent:** Step 0 in `skills/intent/SKILL.md` now says `next_up.seeds` covers ideas and bugs only, and a nit is taken as before. It stops with "no entry" only when the register has no such id, and the R11 test checks those words.
- **`taker` in `next_up()`:** it now picks the first change naming the seed that isn't dropped. The case with one dropped and one live change is tested.
- **`hold_only` in build's skill:** both the "show before asking" text and `edit the intent` now handle having no spec draft.
- **R5 union:** the test now gives `group_depends()` overlapping and differing lists, so duplicates or a wrong order would fail it.
- **Factory README:** the spec-writer skip is now limited to a group with no nit.

The round 1 nit is still true:

- NIT: plugins/factory/scripts/factory.py:8581: `if spec else None` records `spec: null` for an empty spec draft file while `hold_only` is false, so `open-seed` then says the draft changed. Use `if spec is not None` {robustness S low}

**Done well:** the new `taker` map sits apart from `holder`, so what counts as being built is unchanged and only the `After:` wait ignores dropped changes.

**What I ran:** `build/round-2.gate.md` records the gate as PASS (`./check.sh`, exit 0). I ran three named tests, and all passed:

- `test_an_after_seed_held_only_by_a_dropped_change_still_waits`
- `test_build_and_intent_write_the_after_wait`
- `test_seed_gives_the_after_seeds_changes_as_depends_on`
