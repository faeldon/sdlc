DECISION: ESCALATE

**Why:** The work itself is sound: all three reviewers passed it, the round gate is green, and only the two test files changed. It escalates solely on D1, a scope default that I may not settle or confirm: whether to fix the deploy drawer bug here or carry it forward. I would carry it forward, as the builder did and the code reviewer agreed, since the intent says `scripts/board.html`'s behaviour doesn't change.

**Open items**
- None. No reviewer raised a CHANGE. The code reviewer's pre-existing fault and nit, the docs reviewer's nit and the behaviour reviewer's finding are all recorded.

**Decisions to confirm**
- ESCALATED: D1: it is a scope call. Carrying it forward keeps this change to tests but leaves deploy cards broken on the board. Fixing it here is one word (`d-needs` to `d-yours`) plus removing the `xfail`, but changes product behaviour that the intent says stays as it is.

**What the person should see at the landing**
- SHOWN: until the drawer bug is fixed, no passing test covers opening a deploy card or repainting its drawer on a poll; only the strict `xfail` does — the old source-text test passed over this break.

**For the person at ship**
- Look first at `_run_page()` and `_FAKE_DOM` in `tests/test_board.py`, then at the `xfail` on `test_the_deploy_drawer_is_built_by_h`.
- No published interface is touched, and nothing under `scripts/` or `.github/` changed.
- If you choose to fix the bug in this change, drop both undone items below instead of filing the bug.

- IMPACT: none — only the test suite changed, so nothing anyone receives is different.

**Undone items**
- UNDONE: Clicking a deploy card on the board opens nothing, and the board then misses a change. `paintDeploy()` in `scripts/board.html` writes to `$("d-needs")`, which 457 renamed `d-yours` in the markup, so it throws. `openDeploy()` has set `open` by then, so the next poll whose state changed throws in `render()` after it stored the new key: the status line says the board isn't answering, and the poll after says `live` over columns that never took the change. Fix: `$("d-needs")` → `$("d-yours")`, and take the `xfail` off `test_the_deploy_drawer_is_built_by_h`, which passes with that one edit. This change's constraint keeps the page as it is. → dropped: the same bug as the `pre-existing:` item, which files it once
- UNDONE: pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`. → bug: med: scripts/board.html, tests/test_board.py: Clicking a deploy card on the board opens nothing, and the board then misses a change
