DECISION: READY

**Why:** This is a docs-only change. It adds `plugins/factory/MACHINE.md` and one link each in the factory README and `REFERENCE.md`. All three round-1 reviewers returned `VERDICT: PASS`, and the gate record is green. The reviewers confirmed the names the page cites against the code. The page defines no rule, and where it disagrees with the README or REFERENCE, those win. The change has no `notes.md` and no `decisions.md`, so it has no open defaults, no blocking decisions and no undone items.

**Open items** (minor, none blocking):
- The `SLOT_WAIT` "shown as an hour" figure in `MACHINE.md` repeats a number the README states. `factory.py` and `sdlc.py` define `SLOT_WAIT` differently, so the figure could mislead (code reviewer, NIT).
- The link added to `docs/REFERENCE.md` at about line 303 wraps onto an overlong line, and the lines after it are ragged (docs reviewer, NIT).
- Change 411 is rewording the machine strip, so the strip and `waiting for …` quotes in `MACHINE.md` need rechecking when 411 lands (docs reviewer, NIT).
- Reviewers could not confirm that no doc list or test enumerates the factory's docs. They did not run the `checks.md` checks, and some of their shell calls were refused for lack of machine slots. The gate is green, which covers the doc-citing tests.

**Decisions to confirm:** none.

**For the person at ship:**
- Skim `plugins/factory/MACHINE.md` first, especially the worked case that matches the 2026-12-17 incident.
- Then read the two link edits, in the README's *One machine budget* bullet and in `REFERENCE.md`'s *The machine's share*.
- The change touches no published interface.

- IMPACT: none — documentation only. Nothing anyone receives from a release changed.

**Undone items:** none, because `notes.md` has no unticked items.
