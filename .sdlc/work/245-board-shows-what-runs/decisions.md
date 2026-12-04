# Decisions

- [x] D1 (builder round 1, default): Raise the ship skill's line budget from 480 to 483 for the `--shipping` sentence, which every ship run reads. Going ahead with 483 unless told otherwise. → settled by the approver: the 483-line budget in `tests/test_skills.py` (line 1341) is already in place and the gate is green. The spec (R10, *Contracts touched*) puts the marker sentence in ship's `SKILL.md`, and the budget test's own note says a clause that binds every run stays there and raises the budget. This is a test limit, not a published interface, and no `closes:` line on the intent bars settling it.
  - OPTION: 483 — the marking rule stays in `SKILL.md`, where every run reads it; the budget rises by 3
  - OPTION: keep 480 by moving the sentence to a side file — the budget holds; a rule every run needs would sit in a file only some runs read
  - WHY: the budget test's own note says a clause that binds every run stays in `SKILL.md` and raises the budget, as 210's did
