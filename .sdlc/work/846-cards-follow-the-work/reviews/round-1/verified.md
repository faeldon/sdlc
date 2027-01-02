I've confirmed C1 by reading the code. The fault is there, and it breaks one of the spec's "Always" rules. Writing the ruling now.

- KEPT: code: C1: important: scripts/sdlc.py:13708: if the register can't be read, `next_up()` still builds `standing` as `{}`, and `run_records.seed_drafts()` then hides every draft's card. `inbox_entries()` and `nit_entries()` both return `[]` on `OSError`/`UnicodeDecodeError`, so `standing == {}`. `seed_drafts()` then marks every id as gone (`i not in standing`) and drops each card. The board's `register()` passes that same `{}` through `found["standing"]`, so the board, `status --json`'s `drafts` and the factory's `_other_folders()` all lose every live draft. This breaks spec R12 ("When that reading fails, it builds them with no standing, so a failed read hides no card") and the Boundaries' "Always: When the register can't be read, every draft card is kept". `test_a_seed_card_follows_the_registers_standing` only covers `next_up` itself raising, not the register read failing inside it, so it can't catch this. The fix is to set `standing` to None when the register read fails, and have the board pass that None through.

## Notes

I ran nothing that writes, and no tests. I read the diffs of `scripts/run_records.py` and `scripts/board.py`, plus `next_up()`, `seed_context()`, `inbox_entries()` and `nit_entries()` in `scripts/sdlc.py`. I also read spec R12 and its Boundaries, and the new board test at `tests/test_board.py:9262`.

The fault follows from reading the code alone. `seed_drafts(home, now, {})` counts every id as gone, so it keeps no card. The only failure case the test covers is a `next_up` that raises, which `board.register()` catches, so `standing` ends up None. A register read that fails inside `next_up()` is swallowed by both readers, and that path has no test.

A test would settle it: make `sdlc.register_of(...).read` raise `OSError`, then check that `board.state()`'s `seed_drafts` and `next_up()["drafts"]` still list every draft.
