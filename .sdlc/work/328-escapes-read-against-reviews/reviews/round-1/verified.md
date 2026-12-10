- KEPT: code: C1: .sdlc/work/328-escapes-read-against-reviews/notes.md:108: answer 3's 15-day column doesn't set age aside, so show the equal-exposure comparison beside it with each n, say what the data can't settle, and correct the conclusion and "the cause" to match
- KEPT: code: C2: .sdlc/REVIEW.md:69: the bullet names only `factory.py`, but agent replies are also read in `evidence.py` and `landing.py`; name all three
- KEPT: docs: C3: .sdlc/REVIEW.md:69: the same fault as C2, fixed by the same single edit naming `factory.py`, `evidence.py` and `landing.py`
- KEPT: docs: C4: .sdlc/REVIEW.md:90: the board reloads `sdlc.py` and `board.py` from disk, so remove it from the examples of processes that keep one version in memory

## Notes

- **C1 and `untouched`:** the script lists C1 as untouched, but `notes.md` is this change's own new, uncommitted file. The fault isn't pre-existing code.
- **C1, what I checked:** I counted `Close` commits by their `Sdlc-Runtime:` plugin version, with ages as of 2026-12-07.
  - None of the 51 changes on 1.12.0 had 15 days of exposure. Their ages ran from 0 to 14 days, and 48 had 3 days or fewer.
  - The 1.10.0 and 1.11.0 changes were all 15 to 18 days old.
  - 36 of the 1.12.0 changes were at least 3 days old, which matches the reviewer's denominator.
- **C1, not checked:** I didn't recompute the reviewer's 3-day escape counts (2, 1, 8 and 7). The builder should recompute them before writing them in.
- **C1, related text:** the build report (`build/round-1.md`) repeats the old claim, both in its opening finding and in its answer to question 3. The landing's summary shouldn't carry it over.
- **C2 and C3:** `cited_commands()` and `evidence_problems()` are in `evidence.py`, and the `- RECOVER:` readers are in `landing.py`. `split_draft()` is in `factory.py`.
- **C4:** I checked this against the `scripts/board.py` docstring and `_Live.current()`. The board keeps the old code only when the new code won't load.
- **What I ran:** `git status`, `git diff`, `git log`, `grep`, reads of the files above and one inline read-only Python count. I ran no tests and no `checks.md` commands.
