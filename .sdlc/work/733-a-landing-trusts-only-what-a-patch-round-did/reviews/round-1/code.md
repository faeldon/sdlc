VERDICT: PASS

The change meets all four outcomes in `intent.md`, and each has a test that fails without it. I found nothing to rework.

## Notes
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` for attempt 1. I didn't run the gate or any tests myself. The builder's evidence record shows the named runs.
- **Amend** (`patch_round.py`, `patch_unamended()` and `_amended_in_head()`): `HEAD` now decides whether a patch is in the commit, as the Approach says. `patch_amended()` is unchanged and still reads the record alone. The `_git_call` text read returns raw stdout, so the byte-for-byte comparison with the record's text is sound.
- **Stray files** (`landing.py`, `_patch_strays()` and `_patch_wrote()`): the rules match the Approach. A stray from before round 1 or from between two rounds is refused. A file an earlier done round or a stopped round wrote is still accepted. Both `done` and `stop` cases are tested.
- **Reviews** (`patch_round.py`, `review_build()` and `patch_verdicts()`): `review_build()` now gives a person's round its build, so `cmd_agent` writes the `.build` mark beside each reply. `patch_verdicts()` then reads a reply as missing unless `_reply_current()` holds. `test_a_persons_round_reviews_again_only_after_an_edit` covers both the edit and the no-edit case.
- **Beyond the Approach:** the builder reads `REBASE_HEAD` while a rebase is stopped on a conflict. It reported this, and `test_a_restack_conflict_after_a_pair_resolves_as_serial` exercises it. It is a reasonable fix for a real failure, and the docstring says why.
- **Docs and tests:** the README and docstrings were updated to match. The updated fixtures record replies the way `agent` does, so they follow the new rule and don't hide it.
- **Cosmetic:** the `_ship_args` docstring has an awkward line wrap. It isn't worth a round.
