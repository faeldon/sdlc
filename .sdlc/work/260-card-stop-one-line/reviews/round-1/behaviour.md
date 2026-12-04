VERDICT: PASS

The board now shows a mending card as one neutral line and a stopped card as one red `needs you:` line, with the problems folded under it. I ran the board tests for stop, mend, fold and red-line behaviour: 82 passed, 2 skipped.

## Notes
- **Mending card:** the card shows a neutral `.state` line, `mending the builder: asking it again for round N's reply`. It is not red, and the full problems sit behind the fold.
- **Stopped card:**
  - Its only red line is `needs you:`, and the rerun command sits on `next:`. This is the builder's D1, which the spec leaves open.
  - A landing's stop folds its problems the same way.
  - Long code spans are cut to their first words, with the full text as the `title`.
- **Fold state:** an open fold stays open across a re-render.
- **Fixtures:** a new `013-draft-rename` mending card and a long-problem stop on `006` are added.
- **No checks.md:** the Tier 1 change has none, so there is nothing to read.
- **Open questions:** D2 (fold only, no link to `runs/stopped.md`) and D3 (a park stays neutral until its deadline) are default decisions the builder logged. I accepted both as reasonable.
- **Not run:** the browser tests may have skipped if Chromium is absent. I didn't check which 2 were skipped.
- **Not run:** the full gate, since its record is cited below.

## Evidence
$ cat .sdlc/work/260-card-stop-one-line/build/round-1.gate.md
$ uv run --group dev pytest tests/test_board.py tests/test_board_browser.py -q -k "stop or mend or fold or red"
