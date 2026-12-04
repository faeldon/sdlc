VERDICT: PASS

## Notes
- I read the diff and the gate record (`build/round-1.gate.md`, `GATE: PASS`). I did not run the gate or any test myself. I had no spec to check requirements against: `.sdlc/work/260-card-stop-one-line/` holds `intent.md` and `plan.md` but no `spec.md`, which Tier 1 doesn't need. I reviewed against the intent's Outcome list.
- A card being mended now shows one grey `.state` line, `mending the <role>: asking it again for round <n>'s reply`, and no red. `c.mending` already carries `role` and `round`, so `board.py` needed no change.
- A stopped card's only red line is its existing `needs you:` line. Its problems, and a stopped landing's, fold under the card as `n problems`. A long code span in a problem is cut to its first words, with the whole text as its `title`.
- Everything is built with `h()` and text nodes, so the board still builds no HTML from a string. A fold the person opened stays open across a poll, with its focus kept.
- The new fixture `013-draft-rename` gives a mending card and `006-draft-purge` a stopped one, both with long problems. `build.sh` stamps the mend's `SINCE:` at build time so the mend reads as running.
- The tests pin the one-line state, which lines are red (`RED_LINES`, computed colour), the fold's text and cut, that opening a fold opens no drawer, and that an open fold survives a poll. `test_the_page_labels_a_landing_track_and_says_why_it_stopped` is updated to match.
- `docs/REFERENCE.md` is updated alongside the code.
- Not run by me: the two new browser tests, which I took on the gate's green record.
- NIT: scripts/board.html:~558: the `.card-wrap` markup is built only when a card has problems, so cards with and without a fold sit in different wrappers, which could shift spacing slightly. Fixing it means wrapping every card, which is more than it's worth. {style M low}
