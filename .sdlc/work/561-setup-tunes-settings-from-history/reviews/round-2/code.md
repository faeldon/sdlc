VERDICT: PASS

Both changes kept last round are fixed. In `skills/setup/tune.md` the seed template now puts `Theme:` and `Raised <today's date>.` each on its own line, as `/sdlc:idea`'s entry shape does. A seed drafted from it matches the register's format.

## Notes
- NIT: scripts/retro.py:7248: `_tune_figures` is long and builds several closures, so it will be hard to extend. Splitting out the per-key tables would help. {refactor M low}
- Done well: the tune skill's side file puts the seed-drafting and post-yes ordering rules in one place. It also has the `inbox-commit` refusal path say what happened and carry on with the config edits.
- Ran `tests/test_tune.py` (13 passed). I did not run the gate or a `checks.md` section.
