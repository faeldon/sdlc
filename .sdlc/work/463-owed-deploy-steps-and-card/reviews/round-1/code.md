VERDICT: PASS

All 15 requirements have code, and each has a test or a `checks.md` check that would fail without it. The round gate record (`build/round-1.gate.md`) is green, so I ran no tests myself. I read the diff, and the change's `checks.md` for R14 and R15 without running it.

## Notes
- NIT: scripts/board.html:~1075: `OWED_HINT` is a plain string shared by the card and the drawer, so the two can't drift. It is fine as it stands. {style S low}
- NIT: scripts/closing.py:~1685: the refused-push outcome is built under `# fmt: skip`, which hides the shape from the formatter. A small helper would read better. {refactor S low}

**Done well:**
- `deploy_outcome()` stays pure and keeps the streams apart, so a stderr line after the markers can't hide them.
- The timeout path decodes bytes explicitly as UTF-8 with `errors="replace"`.
- `train_order()` mirrors `read_train()`'s check and never opens a file, and a test pins that.
- A one-marker deploy and a record from before this change both read as they did.
- The board builds every node with `h()` and `textContent`, so a raw tail line can't inject HTML.
- `deployed` clearing an open drawer's entry is handled on the next poll.
- `_deploy_stop()`, autopilot and `deploy_line()` name the same steps in the same order.

**Ran:** `git status`, `git diff` of the source, docs and skills, the gate record, and `checks.md`. I did not run the gate, the suite or any `checks.md` section.
