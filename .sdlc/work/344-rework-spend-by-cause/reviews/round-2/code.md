VERDICT: PASS

## Notes

Both kept code changes are done:
- **Six places:** each cause's `usd` now keeps six places. The `$0.10` three-way case in `_rework_more` checks that the causes add up to the rework part.
- **`rounds`:** only shares with a `sent` round are counted. The same test asserts `rounds` 0 and `runs` 1 for the rework that no round sent back.

The test changes kept last round are in the diff too: the first-round sender with a later-round `build` follower, `rounds` 3 over 2 changes, `other` and `unattributed` printing last, the largest-remainder case, and a change that `waste` leaves out. The new `docs/REFERENCE.md` wording matches the code.

- NIT: scripts/retro.py:2513: the report line reads "1 rounds, 1 runs"; word the singular {style S low}

**Done well:** `spend_rows()` already rounds each row's dollars to six places, so the whole micro-dollar split stays exact against the `rework` part. The new test fixtures tell apart cases the earlier ones couldn't.

**What I ran:** `git status`, `git diff --stat` and the diffs of `scripts/`, `tests/` and `docs/REFERENCE.md`. I read `intent.md`, `spec.md`, `decisions.md`, the round 1 `verified.md` and the round 2 gate record, which is a round-scope pass on `./round-check.sh`. I also ran `uv run --group dev pytest -q tests/test_retro.py -k "rework or cost or waste or answer or leftover or other_and or first_rounds or shares or later_rounds or only_the_rework" tests/test_modules.py`, which gave 43 passed and 420 deselected.
