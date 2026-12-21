VERDICT: PASS

I found nothing that needs rework. I read the diff and the build report, and I took the gate result from its record (`build/round-1.gate.md`, PASS, scope round). I did not run the gate or any `checks.md` section.

**Requirement by requirement**
- **R1 and R2:** The factory paragraph is now two blocks, 28 and 18 lines. `test_agents_md_architecture_stays_a_map` caps blocks at 30 lines and the section at 400, and its failure message names the longest block's lead and line count. `AGENTS.md` names all nine factory modules, including `run_state.py`.
- **R4:** The README has `### What sdlc reads and writes of the factory's` under `## Mechanism`. The moved list is complete, and each name the spec lists is in it, down to `.sdlc/reports/shots/` and `_take_hold()`.
- **R5 and R6:** I saw no deleted pin and no weakened one. The invariants section was not touched.
- **R7 to R9:** The new tests read the constants off the loaded modules and check the doc's list against them in order. The R9 test expands the tree's `<…>` placeholders into patterns and fails on any record path the tree leaves out. The README tree gained a line for each.
- **R10:** The one exception, `READS_CONFIG`, is a constant that lives in `tests/test_skills.py`. The test also fails if a script later spells an excepted name, so the exception can't outlive its reason.
- **R11:** The stale "copy" wording was reworded and `run_records.py` is named in `tests/test_board.py`'s docstring.
- **R12:** The diff touches no executable code. It changes only docs and tests, and the build report says no script docstring needed editing.

**Notes**
- NIT: plugins/factory/README.md:1675: The new README text keeps the old paragraph's bare line numbers (`309, 374`, `359, 366`, `425`, `435`, `463`, `434`, `254`, `308`). These are change numbers, but they read as line numbers, and they are now part of a section that people will read as a host would. Spell them as `(change 309)` or drop them. {docs S low}
- Done well:
  - The moved list went into the README as one bulleted section, and a test now pins it.
  - The new tests fail on the old state, and the report shows each was broken to prove it.
  - The `CONTRIBUTING.md` Layout table now names the six factory modules it had been missing.
- The prose moved from `AGENTS.md` to the README is the docs reviewer's to compare against the base. R3's name check only sets a floor.
- I ran no tests myself and relied on the gate record.
