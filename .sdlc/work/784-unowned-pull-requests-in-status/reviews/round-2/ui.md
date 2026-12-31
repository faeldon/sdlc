VERDICT: PASS

Neither screenshot shows the new section, so I judged it from the code. The fixture board has no unowned pull requests, so `#unowned` stays hidden at 1280x800 and at 390x844.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png` (round 2). Nothing in them has changed or broken: the header chips wrap cleanly at 390px, and the cards and the Waiting on others strip don't overflow or clip.
- **`scripts/board.html`, section markup:** `unownedSection()` builds each card with `h()`, so no string of HTML is involved. It reuses the existing `.remote`, `.cards`, `.remote-card`, `.remote-note`, `.meta`, `.next`, `.num` and `.who` classes and the `copyable()` helper. It adds no one-off colour or size.
- **`scripts/board.html`, layout and links:** The grid is `repeat(auto-fill, minmax(250px, 1fr))`, so it won't overflow at 390px or stretch into long lines at 1280px. A link renders only when it starts with `https://`, and it carries `rel="noopener noreferrer"`.
- **Kept change from last round, now met:** `_unowned_step()` in `scripts/sdlc.py` does what the `docs/REFERENCE.md` paragraph says. A bot's pull request that is stopped reads `fix or close it on GitHub`. A fork's or a member's that is stopped reads `waits on its author`. An unapproved bot or fork pull request gets `/sdlc:review-pr N`. A member's reads `waits on review`. I could not check the "listed first" ordering from the diff I read.
- **Smaller finding (docs, not UI):** `docs/REFERENCE.md:1872` reads "of a teammate's change On the remote lists, `sdlc-release` or a record's branch". A word or a stop looks lost there ("a teammate's change *that* On the remote lists…" or a full stop). It is worth a tidy-up.
- **Not shown by any screenshot:** a card in the dark theme, and the section at 390px with real data. The classes it reuses are the theme-aware ones On the remote already uses, so I expect both to be fine.
- **Done well:** the section is hidden when empty and drawn only when its data changes (the `lastUnowned` key). The "N more need nobody yet" note reuses `QUIET_WORDS`, the same words `status` prints, so the board and the CLI say the same thing.
