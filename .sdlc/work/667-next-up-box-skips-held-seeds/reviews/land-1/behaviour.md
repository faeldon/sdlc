VERDICT: PASS

## Notes
- `checks.md`: the change has none, so there is nothing to read or run.
- The spec names no command to run, so I ran the closest path, the tests that exercise `board.state(repo)["register"]`.
- Minor, not a CHANGE: `@pytest.mark.portable` sits on the `_holding_draft` helper in `tests/test_board.py`, which isn't a test. It does nothing there, and it only adds a stray mark.

## Evidence
- I read the diff from `e588b2e...HEAD`. `register()` in `scripts/board.py` now sets `next` to the first row of `found["items"]` whose `command` doesn't start with `held by `, or None. The old code took `items[0]`. This is what the intent's Outcome and Approach ask for.
- `board.html` reads `const next = reg.next` and marks the highlighted row by `r.id === next.id` (`seedRow(r, next)`). The highlighted row therefore follows the box, with no HTML edit.
- `next_up()`, `status` and `groups` are untouched in the diff, so `status` still lists the held row with its `held by` command. One new test asserts this, and also that the held row stays in the drawer's groups.
- I ran `uv run --group dev pytest tests/test_board.py -q -k next_up -p no:xdist`. All 4 selected tests passed. They cover:
  - A held first row is skipped, so `next` is the second row.
  - A register whose only ready row is held gives `next` None.
  - A draft's own lead stays eligible, with the command `/sdlc-factory:build <ids>`.
- I did not rerun the gate. `build/round-1.gate.md` records `GATE: PASS` (scope round, exit 0).
