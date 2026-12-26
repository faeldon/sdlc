VERDICT: PASS

I found no UX change to require. Nothing in this change leaves the person stuck, misled or unable to reach a control.

The only UI this change touches is the board's round track in `scripts/board.html`. Its skip display is minor: when the builder skips a reviewer, the skip appears only in a hover tooltip. The rest of the change (builder prompts, `factory.py`, the landing rules) has no screen.

- **Security change kept last round:** the rework changed `factory.py` and `tests/test_factory_depth.py`, so I treated it as made. The `panel_reading()` / `_apply_panel()` fix is not a UX matter, and I didn't re-verify it.
- **Gate:** I did not open `build/round-2.gate.md`.

## Notes

- **Read:** `index-1280x800.png` and `index-390x844.png`, `scripts/board.html` lines 848–946 (`stepCell`, `reviewsSaid`, `pastRow`, `roundRows`) and the grep for skip text.
- **Screenshots:** both show the board's index with the seeded fixture. The fixture has no run with a builder skip, so the new skip text is not visible in either shot. I judged it from the code.
- **Task and states:** the live round's review cell now begins its title with `builder skipped <reviewers>`, then the usual verdicts from `reviewsSaid`. It is a hover tooltip (`title`), like every other per-step detail on the board, so it is consistent. It is not reachable by keyboard or touch. A phone user can't see which reviewers the builder skipped. That is a minor gap, and it already holds for the gate and review tooltips.
- **Past rounds:** a past round with the reviewer skipped shows `reviews N` or `no review`. It doesn't say the builder chose that, so the skip disappears from the board once the round ends. This is a minor gap. If the board is meant to show skips, put a visible `skipped` marker on the cell's label for past rounds too.
- **Mobile layout:** at 390px the header pills, stats and cards stack and wrap cleanly, so the task can still be done.
- **What the change does well:** the skip is shown at the review step, where the person is looking. It uses the board's existing words and cell shape, and the board still builds each node with `textContent`, so a builder-written reason can't inject markup.
