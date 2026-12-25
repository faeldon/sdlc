VERDICT: PASS

- PREEXISTING: AGENTS.md:325: `tests/test_feature_map.py::test_agents_md_architecture_stays_a_map` and `test_agents_md_fits_100_columns` fail. Architecture is 402 lines against a limit of 400, and lines 325 and 327 are over 100 columns. This change's diff doesn't touch AGENTS.md, so the failures come from main. They appear in `build/land-1.gate.md` as the bisect attempt.

## Notes
- This change has no `checks.md`, so there was nothing to read or predict.
- The intent is Tier 1. Its Approach asks for four things, and the diff does all four:
  - `stepCell()` takes a tone, and `saidChanges()` is the helper.
  - The `changes` tone is applied in `pastRow()` (reviews, plus arbitrate when `kept > 0`), `patchRow()`, and the done reviews cell in `roundRows()`.
  - `.step.done.changes` and `.rounds-table td.changes` are the new CSS rules.
  - `roundsTable()` gives `class: "changes"` to a CHANGES cell and to an arbiter cell that kept anything.
- The step words are unchanged, so `✓` still shows. The tone is a class beside `done`, and a clean round keeps the plain `step done` class.
- The diff also adds a note to `docs/REFERENCE.md` and the two tests the intent asks for.

## Evidence
I read the whole diff from `f53783c`. I ran the two tests this change adds: `tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone` and `tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber`. Both passed (2 passed in 85s).

- **Node test:** it checks the class of each cell in the track and the drawer's table. A round that sent work back gets `step done changes` on its reviews and arbitrate cells. A clean round gets `step done`. The same holds for a landing round, a patch round, and the done reviews cell of the round under way.
- **Browser test:** it checks the computed background colours. The reviews and arbitrate cells of a round that sent work back match `--changes-bg`. The clean round matches `--pass-bg`. In the drawer, the `CHANGES 1` cell takes the changes background and `PASS` does not.

I did not re-run the gate or the whole suite. The gate record `build/round-1.gate.md` covers the round, and `land-1.gate.md` shows only the two AGENTS.md failures above.
