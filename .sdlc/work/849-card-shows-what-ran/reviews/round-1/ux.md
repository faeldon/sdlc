VERDICT: PASS

No change is required. I found no state that leaves the person stuck or misled, and no control that can't be reached or named. This change draws on the board, so there are no new controls to reach.

## Notes

**What I read**
- `intent.md`.
- Both screenshots: the 1280 and 390 widths of the board's drafts fixture.
- The changed paths in `scripts/board.html`: the step styles and the code from `stepCell` through `roundsTable`.

I didn't read `board.py`, `run_records.py`, the tests or the fixtures beyond their file names. I also didn't read the gate record, so I haven't checked the gate's result or test count.

**What I could see**
- **Card 008 (B1, B2 and `→ now: done`), both widths.** It shows only the steps that ran. The orange cells say `reviews 1 · 1 asked for changes` and `arbiter kept 1`, so orange isn't carrying the meaning alone.
- **`gate –` on build rounds.** It is the grey "no vouched record" cell. The intent asks that a build round with no vouched gate still says so, and this does.
- **Narrow width (390).** The row wraps within the card, and no cell spills past its edge.

**What I couldn't see**
- **States the fixture doesn't show.** `✗ gate`, the patch rows, the landing rows and the drawer's rounds table don't appear in either screenshot. I judged them from the code.
- **`✗ gate`.** It is orange with a ✗ prefix, so it is told apart by a mark and not by colour alone. Its hover says "the gate failed". On a landing row it says the gate ran on the stack, not on this change alone, and it names the patch round that answered it.
- **Patch rows.** A round nobody reviewed shows a muted `no review`, and a set-aside round shows `set aside` with its reason on hover. A stopped round is red only when it is the newest round on a card that needs the person, and orange otherwise.
- **Drawer rounds table.** It has `<th scope>` headers, a `P<k>` row for each patch round, and an `end` column that says why a round stopped. `FAIL` keeps its word and is orange.

**Smaller findings**
- `board.html` around line 967: a stopped patch round's card cell reads only `stopped`, and its reason is in the hover title. The drawer has the reason in full, so this is acceptable. A touch user on the card alone never sees it.
- In `underWay()` the gate cell's hover reads `gate: FAIL` or `gate: PASS`, while `gateCell` says "the gate failed". The wording differs slightly between rows for the same fact.

**What the change does well**
- A tick now appears only on a step the records show ran.
- Every orange state is paired with words or a ✗, and the words hold at phone width.
