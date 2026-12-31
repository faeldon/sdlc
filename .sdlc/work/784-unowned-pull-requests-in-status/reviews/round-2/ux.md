VERDICT: PASS

The kept change is fixed. The `■ Pull requests no change owns` paragraph in `docs/REFERENCE.md` (lines 1868–1889) now matches `_unowned_step()` in `scripts/sdlc.py`:
- A stopped pull request (conflict, changes requested or failing checks) reads `fix or close it on GitHub` for a bot's. A fork's or anyone else's reads `waits on its author`.
- Otherwise a bot's and a fork's are the person's to move: `/sdlc:review-pr N`, then `merge it on GitHub` or `update its branch on GitHub`.
- Anyone else's, the person's own included, is information only: `waits on review`, `waits on its author to merge it` or `waits on its author`.

## Notes
- I read both round-2 screenshots, `docs/REFERENCE.md` (the paragraph and its neighbours), `_unowned_step()` in `scripts/sdlc.py` and the new section in `scripts/board.html`.
- Neither screenshot shows the new section. The fixture board has no pull requests no change owns, and the section is hidden when it has nothing to show. I judged it from the code instead:
  - With nothing listed and nothing counted, the section stays hidden.
  - Each card has a number, title, author with `(bot)` or `(fork)`, what GitHub says, a link only when it starts with `https://`, and a copyable command or the words for the step.
  - The `N more need nobody yet: …` note is drawn when some are counted.
  - The section has an `aria-label` and an `h2`.
  - Every node is built with `h()`, so no raw HTML.
  - Copying works through the shared `copyFrom` handler.
- Not checked: the section's layout at 390px, and the loading and error wording. Both reuse the `On the remote` section's note, which I took on trust from the docs.
- Minor, not required: every card's link reads just "Pull request". A screen-reader user hears a list of identical links. Including the number (`Pull request #12`) would tell them apart. `scripts/board.html:1452`.
- Done well:
  - The board, `status` and `intake` share one listing and one set of step words, so the wording stays the same everywhere.
  - Pull requests that need nobody yet are counted in a single line instead of cluttering the list.
