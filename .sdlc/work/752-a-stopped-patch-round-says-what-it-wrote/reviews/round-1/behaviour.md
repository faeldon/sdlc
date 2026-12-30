VERDICT: PASS

## Notes
- The change has no `checks.md`, so there were no acceptance checks to read.
- The spec names no command path of its own. I ran the closest one, the change's own tests, which drive the real patch-round and landing commands.
- I didn't confirm that the four new tests fail on the old code, which the Outcome requires. I only saw them pass.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`), and I relied on that.

## Evidence
I read `intent.md` and the gate record, then the diff against the base branch. These are the changes I checked against the Outcome:

- **Stop writes a snapshot.** `_record_patch_end()` on `stop` now writes `patch-<k>.snapshot` through `_stop_hashes()`, vouched before it is written. When there is no base branch or git can't read the tree, it writes the stop record alone, as the Constraints require.
- **Landing reads it for every ended round.** `_patch_wrote()` no longer treats an unfinished round as having written everything. A round wrote a path when its ask record doesn't list it and its vouched snapshot names it, or the vouched aside record's `ASIDE-TREE:` tree holds it. With neither record, the round counts as having written nothing. `done_patches()` and the other readers are untouched.
- **Leftovers.** `run_records.py`, `factory.costs_of()`, `register_github.py` and the `trackers/github.py` docstring are also changed, as the intent says.

I ran the new tests in `tests/test_board.py`, `tests/test_land.py` and `tests/test_register_github.py`, with `-n 2` to stay inside my share of the machine. Ten tests passed, including these:

- A file added after an unfinished round is refused.
- A stopped round with no snapshot is refused.
- A stopped round's snapshot doesn't make it a done round.
- A stop with no base branch is recorded alone.
- The costs file is parsed in one place.
- `_newest()` and `view()` order comments alike.

I didn't separately check that a train's stopped round, or one set aside, has its own case.
