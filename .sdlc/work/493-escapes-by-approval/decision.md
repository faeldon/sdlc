DECISION: ESCALATE

**Why:** The build matches the intent. All three reviewers passed round 1, and the round gate is green. D3 is a default about scope, which only the person can decide, so the decision is ESCALATE. Nothing else blocks it.

**Open items**
- No CHANGE is open.
- code reviewer, nit: `scripts/retro.py:2240`. A link to a change older than the window counts as a link but not as a change, and the report doesn't say so.
- docs reviewer, nit: `docs/REFERENCE.md:1754-1758`. The rework sentence is long and nested in a parenthesis.
- docs reviewer, nit: `docs/REFERENCE.md` writes "28 days", where SKILL.md writes `horizon_days`. The behaviour reviewer's run showed `horizon_days` 28, so the number is right.

**Decisions to confirm**
- SETTLED: D1: The intent's Approach step 3 counts each link under its reworked change's class or version. The code reviewer's walk-through found the build does this, and `test_rework_links_are_split_by_the_reworked_change_s_approval` pins it.
- SETTLED: D2: The intent's Constraints keep `shipped` and `unrecorded` apart ("never guessed"). `_approval()` and `APPROVALS` give five classes, and the behaviour reviewer saw all five in the output.
- ESCALATED: D3: Whether to add an auto-approved escape-rate row to the scorecard is a scope call. A new row changes the scorecard the next retrospective reads back as `last`, and it would rest on a small `n`. The Outcome asks only for the report's tables.
  - OPTION: no row yet (the default). The split is in the report, and the scorecard waits until a window has enough auto landings to read. This leaves the scorecard unchanged.
  - OPTION: add a row now. It is visible at a glance, but it rests on a small `n` and changes the scorecard that the next retrospective reads back as `last`.
  - WHY: The Outcome asks for the report's tables, not the scorecard.

**Every other reason you escalate for:** none.

**What the person should see at the landing**
- SHOWN: In this repo's own window, 8 changes are `person`-approved with 3 escapes (rate 0.38), and the other four classes have 0 changes. — The new splits can't tell auto from person yet, which bears on D3.
- SHOWN: Rework by approval counts a link to a change older than the window as a link but not as a change. D1 already says so, but the report doesn't. — This could skew the per-change figure for a reader.
- SHOWN: The code reviewer didn't run the tests; it relied on the round gate. The behaviour reviewer ran the 23 selected tests but didn't render the report. The report's tables are pinned by `test_the_report_shows_the_approval_and_rework_splits` and the green round gate. — This shows how much of the report rendering was checked directly.

**A check only the person runs**
- PERSON: Render this repo's retrospective report and read the new escapes-by-approval and rework tables. The person runs `sdlc.py retro`. The reviewers didn't render the report.

**For the person at ship**
- Look first at `scripts/retro.py`: `_approval()`, `_version_split()` (now shared with `_version_rates()`), `_declared_links()` (lifted out of `_rework()`) and `rework_splits()`. The old `by_version` and rework figures must stay unchanged, and the existing tests pin that.
- No published interface is touched. The `Sdlc-*` trailers are read only, and `templates/retro.md` and `TEMPLATE_READS` are untouched.

- IMPACT: minor — a holder of the previous release can newly read the escape rate and rework links split by approval and by plugin version, and no existing key or figure changes.

No `notes.md` exists, so there are no `- UNDONE` items.
