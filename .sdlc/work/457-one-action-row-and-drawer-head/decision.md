DECISION: READY

**Why**: All six reviewers passed round 1, with no CHANGE, Critical or High finding open. R1–R16 each have a test, and R16 has a `checks.md` section. The gate passed on attempt 2, and `sdlc.py` is untouched. The only open items are two builder defaults, which are copy and wording choices inside the approved spec (R5, R13), and a few nits.

**Open items**
- None. The nits are:
  - the code reviewer's prefix-match nit on `ESCALATION_NEEDS` and `ESCALATION_ONLY` (`scripts/board.py:700`);
  - the docs reviewer's nit on `docs/REFERENCE.md:987`.

**Decisions to confirm**
- CONFIRM: D1: The build worded the six hover sentences the spec left open (R5 fixes only two). It used one fixed sentence per state, as R5 requires. They are copy only, change no behaviour, and the landing's question shows them, so the person's yes is enough.
- SETTLED: D2: R13 lists the number and the title as separate parts, and the head's pills line already carries the number (`drawerHead()`, `test_the_drawer_head_follows_the_card`). Dropping the number from the title therefore follows the spec and matches the card.

**For the person at ship**
- Look first at `scripts/board.py: yours()` and the `// ---- cards` section of `scripts/board.html` (`actionRow`, `yoursSection`, `drawerHead`).
- The browser tests `test_the_row_opens_the_drawer_at_yours` and `test_the_yours_command_copies` were not confirmed run. The behaviour reviewer's filter didn't clearly include them, and the test reviewer couldn't see which tests were skipped. Check that the browser suite shows none skipped.
- No published interface is touched. `status --json` gains no field.

- IMPACT: patch — the board's cards and drawer read better, and nothing anyone holding the previous release must do or can newly do has changed.

- UNDONE: `board.html`'s `.flag` rule now styles one line, the register view's `register: can't read` problem (`seedsView()`); its name says a card's flag line, which 457 removed. Rename it to what it is (`.reg-problem`) in a change of its own. → nit: scripts/board.html: rename the `.flag` rule to `.reg-problem` {board S low}
