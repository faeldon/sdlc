DECISION: READY

**Why:** All 14 requirements are built. The round-1 gate passed, and all five reviewers (code, docs, ui, ux, behaviour) returned `VERDICT: PASS`. The only findings are three low nits, F1 to F3, already recorded as minor. The person's look, at a real landing card at the narrowest column and on a phone, stands in for no test the repo could run. R13's browser test covers geometry. The two `checks.md` sections cover the removed `train --run` line and the docs. The look only judges whether the hover and label wording reads well, which the spec left out of any test on purpose.

**Open items:** none. The three nits (F1 to F3) are minor and carry no open CHANGE.

**Decisions to confirm:**
- D1 (the only `[default: scope]`) is CONFIRM, not SETTLED, because the spec's Boundaries ask first before any change to the track `_progress()` gives.
- D5 is a `finding` line from the code round: it asks nothing of the build, and its yes only records it as seen.
- SETTLED: D2: R1 of the spec keeps the track's reviews cell on the round under way, and R9 asks every orange cell for words. The cell therefore reads `✓ reviews 2/2 · 1 asked for changes`, as the build did, and the tests in the builder's report (the titles and amber tests) cover it.
- SETTLED: D3: R9's list of orange cells (`reviews`, `arbiter kept`, `✗ gate`, `stopped`) leaves out `set aside`. The build draws it muted, and R4 of the spec asks only that it is always drawn, with its why as the title.
- SETTLED: D4: R7 of the spec says a stop is "marked the same way" as the live step, and a live `patching` leaves the gate cell as recorded. The build keeps the gate for a stop after `patch`, and `test_a_landing_marks_its_live_step_and_keeps_red_for_you` pins this for `patch`.
- CONFIRM: D1: The build added a `verdict` key to the gate step in `_gate_as_recorded()`. State and label are unchanged, so a build round with no review folder can still read `✗ gate` (R5). A person's yes at the landing is enough, because it is one read-only key on the track and the diff shows it.

**What the person should see at the landing:**
- SHOWN: `verdict` is a new key on the gate step of the server's track (D1). It is the only change to what `_progress()` feeds the page. — the spec asks first before any change to the track.
- SHOWN: the notes item says a round's wrapped cells start under its `B1`/`L1` label, not after it. R13 only requires that nothing spills, and that holds. — it is a polish item for a later change.

**A check only the person runs:**
- PERSON: Look at a real landing card with `uv run --quiet --script scripts/sdlc.py board` at the narrowest column (five columns) and on a phone, and judge whether the failed gate's hover and `aria-label` read well. The maintainer does this.

**For the person at ship:** Look first at `scripts/board.html` (`roundRows()`, `landRow()`, `gateCell()`) and at `run_records.py` (`patch_ask_gate()`, `card_reading()`'s `answered`). No published interface is touched. The board still writes nothing and serves `127.0.0.1` alone, and no column moves. `docs/REFERENCE.md`'s board paragraphs were updated.

- IMPACT: patch — the board's cards show only the steps that ran, a failed gate in orange, and the landing's clock. Nothing anyone holding the previous release has to do differently.

- UNDONE: A round row's cells that wrap start under its `B1`/`L1` label, not after it (`.round-row` is one flex row that wraps). Indenting the wrapped cells, a grid with the label in its own column, would read better at the narrowest column; 849 R13 asks only that nothing spills, which holds. → nit: scripts/board.html: Indent a round row's wrapped cells under the label {ui S low}
