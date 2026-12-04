DECISION: READY

**Why:** The intent's four outcomes are built and tested, and all five reviewers (code, docs, ui, ux, behaviour) return PASS. `column()` and `needs_of()` are unchanged. The ui and ux reviewers could not see the new cards in a screenshot and judged them from the code. That is a minor gap, not a blocker. The behaviour reviewer is unsure the fixture changed, but the code reviewer confirms cards 014 and 011 are in it.

**Open items:**
- NIT (code reviewer): `tests/test_board.py:1973` pins `card()` with source-regex assertions that a harmless rewrite would break. Low severity.
- NIT (docs reviewer): the `docs/REFERENCE.md:797` sentence is long and nested but readable.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome folds only "when more than one" stopped-early reason. The code draws one neutral `state` line for a single reason and folds several, and the ux and behaviour reviewers both judge that sensible.
- SETTLED: D2: The intent's Constraints keep `needs_of()` unchanged but not how the page draws it, and its Outcome asks for "one line naming how many". The page counts `fix: <problem>` needs as `fix its N problems`, with `needs_of()` and `status` untouched, and the code and behaviour reviewers confirmed it.

**For the person at ship:**
- Look first at `progressRow()`, `earlyReasons`, `problemLine`, `fold()` and `card()` in `scripts/board.html`.
- Check the `fix its N problems` rewording on the needs line.
- Check that a fold is red only under a Needs-you card.
- No published interface is touched. The `docs/REFERENCE.md` board paragraph was updated to match the code.

- IMPACT: patch — the board page draws stopped-early reasons and unreadable-file problems more quietly. Nothing a user must do changed, and no new capability was added.

**Undone items:** `notes.md` does not exist, so there are no unticked items.
