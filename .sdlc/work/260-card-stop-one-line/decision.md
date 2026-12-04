DECISION: READY

**Why:** All five round-1 reviews (code, docs, ui, ux, behaviour) are `VERDICT: PASS`, and the gate is green (`./check.sh`, exit 0). I read only the verdict lines of the reviews, not their findings, and did not read `plan.md`. Nothing in `decisions.md` is blocking. The three open defaults are display-wording calls that the person can weigh at the landing. The two notes are follow-ups outside this intent's scope.

**Open items:** none. No reviewer raised a CHANGE.

**Decisions to confirm:**
- CONFIRM: D1: the build kept `needs_of()`'s `needs you: stopped: <way>` as the card's one red line, with the rerun command on the `next:` line. The intent's wording suggested the way-on sentence itself as the red line, so the person's yes at the landing is enough to confirm the build's reading.
- CONFIRM: D2: the build adds no link to `runs/stopped.md`, because the fold already shows every problem word for word and the drawer lists the file. This was the intent's open question 1, and the person's yes at the landing is enough.
- CONFIRM: D3: a park stays neutral until its deadline, and after it `needs_of()` already makes it red. This was the intent's open question 2, and the person's yes at the landing is enough.

**For the person at ship:**
- Look first at the change to `scripts/board.html`: the state line, the `<details>` fold, the shortened code spans with `title`, and which lines are red.
- Next look at the additions to `tests/fixtures/board/changes` (a mending card and a stopped card).
- No published interface is touched.

- IMPACT: patch — the board's cards read better (one line per state, problems folded); nothing anyone receives is removed or newly possible.

**Undone items:**
- UNDONE: `progressRow()`'s `stopped early: …` lines are still red `flag`s, though a run stopped early goes to the approver, not yet to the person: by 260's rule (red only for Needs you) they would be a neutral state line, or fold like a stop's problems. → seed: Make the board's "stopped early" progress lines neutral or folded
- UNDONE: A card's `c.problems` (a file that won't read) are still one red `flag` each, in full; a long one could fold the same way. → seed: Fold a long card problem (unreadable file) on the board
