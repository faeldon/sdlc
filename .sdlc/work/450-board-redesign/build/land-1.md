All five conflicted files are resolved and no conflict markers remain. `tests/test_board.py` and `tests/test_modules.py` pass: 633 passed, 68 skipped.

**What the base side added (HEAD):** the 448 open-deploy cards, the 449 CPU reading in the machine strip, and a `NARROW` width switch. The board redesign (450) rebuilds the header, machine strip, attention band and cards.

**`scripts/board.html`** (four conflicts)
- **`machineLine`:** I kept 450's version (the slot meter, the `Machine` heading and the `m-part` wrapper). Its CPU rule matches 449's: `cpu` shows only when the reading has both `load` and `cores`. HEAD's separate `const cpu` line would have been a duplicate declaration, so I removed it. I kept 450's `Number.isFinite` check.
- **Render key:** it is now `[st.changes, drafts, reg, deploys]`. 450 dropped `NARROW` (no width decides the order), and I kept 448's `deploys`.
- **Column builder:** I kept 450's `id="col-…"` and its `.cards` wrapper. I added the 448 deploy cards, `owed.map(deployCard)`, to Needs you, and counted them in the column's count.
- **State links in the header:** `inColumn` now includes the deploys for Needs you. That is my addition, so the header counts match the column. I left the "Workflow · N in flow" count alone.

**`tests/test_board.py`**
- The render-key assertion is now `[st.changes, drafts, reg, deploys], shownAs`.
- I kept both new tests: 448's deploy-card test and 450's redesign tests. 449's CPU strip test (`test_the_strip_says_the_cpu_reading_beside_memory`) now expects the `Machine` heading text at the start of the line, because `machineLine` now returns the whole part.

**`docs/REFERENCE.md`, `plugins/factory/MACHINE.md`, `plugins/factory/README.md`**
- I took 450's strip description (Machine meter, Gate queue, Waiting on others).
- I added back 449's facts that 450 lacked: a step admitted by fixed weight, on Windows, or with `SDLC_NO_CPU_READING=1` takes no CPU reading, and `status`'s `Machine` line ends the same way. The README also keeps the `load`, `cores` and `stalled` fields of the reading.

Nothing from either spec is left out.

**Noticed and left alone:** `status`'s `Machine` line in `REFERENCE.md` is above the conflict and still reads as before. I didn't run the full suite or `check`.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_modules.py
```
