DECISION: READY

**Why:** `register()` now sets `next` to the first row of `items` whose command doesn't start with `held by `, and it leaves `next_up()` and `status` alone. The tests cover the held-first, all-held and draft-lead cases. The builder's evidence shows they failed before the fix and passed after it. The code, UI, UX and docs reviews are all `VERDICT: PASS`, and the gate passed.

**Open items**
- None. The two nits, F1 and F2, are already marked `minor` in `findings.md`. The UX reviewer's remark that the empty-state message doesn't say why nothing is ready is non-blocking.

**Decisions to confirm**
- There is no `decisions.md` and no open decision or default.

**What the person should see at the landing**
- SHOWN: `tests/test_board.py:5531` has a no-op `@pytest.mark.portable` on the helper `_holding_draft`. It's a minor nit and is already recorded in `findings.md`.
- SHOWN: `docs/REFERENCE.md:1912` could say that the box skips a seed another draft holds. This is a minor nit and is already recorded in `findings.md`.
- SHOWN: The UI reviewer's screenshots don't show the Next up box, because the drawer was closed in both. That review rests on the code. The UX reviewer judged the drawer's states from the code and found them sound.

**For the person at ship**
- Read `register()` in `scripts/board.py`, which holds the one filter and its docstring, then the three new tests in `tests/test_board.py`.
- `board.html` is untouched. It highlights the row by comparing its id to `reg.next.id`, so the highlight follows the box.
- No published interface, secret or destructive operation is touched.

- IMPACT: patch — the board's Next up box no longer names a seed whose command is `held by …`; nothing else anyone receives changes.

**Undone items**
- There is no `notes.md`, so nothing carries forward.
