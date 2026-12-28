VERDICT: PASS

The change fixes the Next up box and the highlighted row. A reader of the drawer gets a seed they can act on, or a plain message that nothing is ready.

## Notes
- **What I read:** both screenshots, `intent.md`, `register()` in `scripts/board.py`, and the drawer code in `scripts/board.html`. I did not read `tests/test_board.py`. I also did not read `build/round-1.gate.md`, so I haven't checked the gate result.
- **Screenshots:** both show the board's default view. The register drawer isn't open in either, so I judged its states from the code.
- **Highlighted row:** `board.html` reads `reg.next`, so the box and the highlighted row stay the same row without an HTML edit. `seedRow` marks a row by comparing its `id` to `next.id`, and it sets `aria-current` and a visible "next: " prefix.
- **Nothing ready:** when every ready row is held, `next` is `None`. The drawer then shows "Nothing ready to start next." instead of a blank region or a command nobody can run.
- **Held rows:** a row held by another seed's draft is still listed in the drawer and keeps its own `held by` text. It is no longer offered as the next step.
- **Smaller finding:** when `next` is `None` because every row is held, the message doesn't say why. A short hint such as "every ready seed is held by a draft" would help. This is minor and doesn't block the change.
- **Done well:** the rule follows the `held by ` command the row already carries, and `next_up()` is left alone. So `status` still lists the held row on purpose, and the board never re-ranks.
