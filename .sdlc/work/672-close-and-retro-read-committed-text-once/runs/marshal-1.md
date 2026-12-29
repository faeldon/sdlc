I've put 673 first and 672 last.

- **They share one file.** Both edit `scripts/sdlc.py`, and neither depends on the other: 672's `depends_on:` is empty, and no dependency is listed for 673.
- **673 is the small, safe one.** It's +86 −19 and touches no sensitive path. Mostly it's test follow-up, plus its edit to `scripts/sdlc.py`.
- **672 is the large, risky one.** It's +1038 −159 and edits `scripts/closing.py`, which is on the sensitive list.

Stacking 672 on top of 673 means it absorbs any conflict in `scripts/sdlc.py`. If 672 fails the gate or needs patching, 673 is already in place below it and isn't held up.

Nothing became ready since the train began, so there's nothing to add.

RULING: ORDER 673-tidy-after-in-process-tests, 672-close-and-retro-read-committed-text-once
WHY: the two share scripts/sdlc.py and neither depends on the other, so the small, non-sensitive 673 goes first and the large 672, which edits the sensitive scripts/closing.py, goes last
