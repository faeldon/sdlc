# Plan

> Tier 1, written because the Approach touches five files.

## Files to change

- `scripts/sdlc.py`: `idle_for(since, now)` beside `_ago()`, the words for an idle span; the
  status printer's Stalled line uses it from the stall's `since` and `a["now"]`, the stamp
  `cli_status()` already made for every reading, kept on `a` so the printer reads the same clock.
- `scripts/board.py`: `yours()` says the stall through `sdlc.idle_for()` from `entry["now"]`, in
  its `words` and its `detail`; it still reads no clock.
- `scripts/board.html`: `paintDeploy()`'s empty sentence loses its cause clause.
- `tests/test_stalled.py`, `tests/test_board.py`: the pins move to the new words; a parametrized
  case covers the formatter's minute, hour, day and singular forms.

## Work order

1. The formatter and the status line, with `test_idle_for_says_how_long_in_words` and
   `test_status_prints_a_stalled_section`.
2. The board's row and detail, with the `ROW_STATES` stalled row,
   `test_yours_carries_the_detail_problems_and_command` and `test_board_state_carries_stalled`.
3. The drawer sentence, with `test_the_deploy_drawer_is_built_by_h`.

## Tests

- Outcome 1 (the card): the `ROW_STATES` stalled row, the stalled `detail`, and
  `test_board_state_carries_stalled` end to end.
- Outcome 2 (status): `test_status_prints_a_stalled_section`.
- Outcome 3 (drawer): `test_the_deploy_drawer_is_built_by_h`.
- The forms: `test_idle_for_says_how_long_in_words`.

## Rollback

Nothing beyond `git revert`: wording only, no data written.
