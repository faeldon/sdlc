VERDICT: PASS

The rework made the kept change, and the new test would fail without it.

- NIT: tests/test_groom.py:477: `test_groom_due_rule` runs its seven cases and the groom-reset sequence in one function, so the first failing case hides the rest. `pytest.mark.parametrize` would report each case on its own {tests S low}

## Notes
- **Kept change, done.** `_cites_path()` now refuses a path under `work_rel()` unless the cited path starts with that prefix (`scripts/sdlc.py:12754`). I put the fix there instead of in `_landed_commits()`, which is fine. `_seed_moves()` is the only caller of `_cites_path()`, so the by-name reading is unaffected.
- **New test.** `test_a_change_folder_or_the_register_never_moves_a_seed` (`tests/test_groom.py:662`) lands a change whose only touch is `.sdlc/work/001-planned/plan.md`.
  - A seed citing a bare `plan.md` and one citing a bare `inbox.md` both get `changes == []`.
  - A seed citing the full register path `.sdlc/work/inbox.md` is still moved, and it is the only id in `groom_due()`'s `moved`.
  - It would fail against the old code, because a path ending in `/plan.md` matched the bare cite.
  - The fixture at line 586 also has a change touching its own `plan.md`.
- **How I checked.** I tried to revert the guard to confirm the test fails, but my `sed` errored on macOS and changed nothing. `scripts/sdlc.py` is intact. The reasoning above rests on reading the code, not on a run with the guard removed.
- **Gate.** `build/round-2.gate.md` is `GATE: PASS`, `./check.sh --round --remote`, Scope: round.
- **Test run.** I ran `tests/test_groom.py` alone with `-n 2`: 15 passed.
- **`checks.md`.** I read none this round and ran none.
