# 541 — Plan

## Files to change

- `scripts/sdlc.py`: `analyze()` returns `holding` beside `open`: every change whose stage isn't
  `dropped`. `cli_status()` (text and `--json`) passes it to `next_up()`, whose docstring says a
  shipped change holds its seeds until close. `next_up()`'s own logic doesn't change.
- `scripts/board.py`: `register()` passes the same list.
- `docs/REFERENCE.md`, `guide/process.md`: a shipped change holds its seed until close.
- `.sdlc/setup.json`, by `sdlc.py record`, since `guide/` changes.
- `tests/test_sdlc.py`, `tests/test_board.py`, `tests/test_next_up.py` (its `status --json` test
  compares with the list `status` passes).

Reused: `_open_claims()` and `_nit_claims()` already count a shipped change and leave a dropped one
out, so `inbox-commit` and `nits` agree with this and don't change.

## Work order

1. `holding`, its three callers and their tests.
2. The docs.

## Tests

- `test_a_shipped_change_holds_its_seeds_until_close`: `building`, in no group, not `startable`,
  a nit held too, and `status`, `status --all` and `--json` agree; a seed after it reads as it
  does behind an open change; `open` still leaves the change out.
- `test_a_dropped_change_frees_its_seed`: ready again through the same list.
- `test_the_register_leaves_out_a_shipped_changes_seed`: the board's count and groups.

## Rollback

`git revert` undoes all of it: nothing is written or published.
