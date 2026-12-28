VERDICT: PASS

The change meets the Outcome's first, second and fourth points. The third point (`status` unchanged) holds because the diff touches neither `next_up()` nor `status`.

- **Rule:** `register()` now sets `next` to the first row of `items` whose command doesn't start with `held by `. The change is in `scripts/board.py`.
- **Prefix:** `seed_command()` (`scripts/sdlc.py:12831`) is the only code that writes a command starting `held by `, so no other row is dropped by mistake. Its wording is `held by seed <lead>'s draft`.
- **Highlighted row:** `scripts/board.html:1334` reads `const next = reg.next`, so the drawer's highlight follows with no edit.
- **Tests:** three new tests in `tests/test_board.py` cover the cases the intent names.
  - The first ready row is held, so `next` is the second row. `status` still lists the held row first, and the drawer's groups are unchanged. It runs with the factory on and off.
  - The only ready row is held, so `next` is None.
  - A draft's own lead stays eligible, with its `/sdlc-factory:build` command.
- **Gate:** `build/round-1.gate.md` says PASS. I ran no tests myself.

## Notes
- NIT: tests/test_board.py:5531: `@pytest.mark.portable` sits on the helper `_holding_draft`, which isn't a test. The marker does nothing there, so remove it. {style S low}
- Done well: the rule reads the command the row already carries instead of re-ranking, and the docstring says why.
