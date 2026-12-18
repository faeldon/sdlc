DECISION: READY

**Why:** Both Outcome items are built and tested. `test_a_close_value_escapes_hidden_characters` fails on the old code. The Copy tests are now two forced cases, and each accepts only its own text. Every round-1 reviewer returned PASS, and the round gate is green. The only open point is the security reviewer's nit (F2): the escape leaves out category Cc, so DEL and the C1 controls, NEL included, still render raw. It has no `notes.md` line, and the `commands` risk signal still stops a close-key change from approving itself.

**Open items:**
- code reviewer, NIT: `tests/test_board_browser.py:539` — the drawer test now asserts only `Copy` before any click. It was weighed low value and filed minor.
- security reviewer, NIT (F2): `landing.py:957` — `CLOSE_HIDDEN` omits `Cc`, so DEL and the C1 controls (U+0085, U+009B) still reach the question raw. It is recorded in `findings.md`. It isn't in `notes.md`, and nothing later would stop on it.

**Decisions to confirm:** None. There is no `decisions.md` and no open default.

**For the person at ship:**
- Look first at `_close_value()` and `CLOSE_HIDDEN` in `plugins/factory/scripts/landing.py`, then at the two new Copy tests in `tests/test_board_browser.py`.
- The change touches no published interface. The landing's WAIT wording is unchanged: only a hidden character becomes visible.
- `board.html` is unchanged, as the constraints require.

- IMPACT: patch — a landing question now shows hidden Unicode format and separator characters in close values as visible escapes, and nothing else anyone receives changed.

**Undone items:** `notes.md` doesn't exist, so there are none.
