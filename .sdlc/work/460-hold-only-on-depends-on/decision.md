DECISION: READY

**Why:** All ten requirements (R1–R10) are built and tested by the reviewers' account. Round 1 is all `VERDICT: PASS`, with only style nits. The change is one expression in `waits_on()` plus `release_state()` and the question's wording. The same-code measure and the `runs/held.md` record are unchanged. `autopilot.py`, a sensitive path, is not edited. `build/round-1.gate.md` records GATE: PASS, and `tests/test_holding.py` passed 83 tests.

**Open items**
- None. There are no unresolved CHANGE findings. The four nits are style or an optional autopilot-level test, and none would stop a later run:
  - `SKILL.md:208` has an overlong line (code, docs).
  - `README.md:53-57` has an overlong line (docs).
  - `holding.py:133` has a docstring line that breaks mid-sentence (code).
  - No autopilot-level test pins the same-code seed case (test).

**Decisions to confirm**
- None. The change has no `decisions.md`, so no blocking or default lines are open.

**For the person at ship**
- Look first at `plugins/factory/scripts/holding.py`: the `waits_on()` hold expression, `same_code()`, the `where()` helper in `held_question()`, and `release_state()`'s `new` filter.
- Then read the question wording in `tests/test_holding.py::test_a_same_code_overlap_asks_yes_first_and_says_so`.
- No published interface is touched beyond what the approved spec names under *Contracts touched*. The build skill's WAIT, `yes` and `hold.answer` approve what they did before. Only the order of the answers changes, and a released yes is spent less often. `autopilot.py` was not edited.
- I did not run `checks.md`, and no reviewer did either. Its five `grep -qF` phrases were each confirmed on a single line by search.

- IMPACT: patch — a same-code overlap no longer holds a build or voids a released hold's yes. It is still shown, and the hold can still be typed. Someone on the previous release gets fewer holds and nothing new to do.

**Each undone item's disposition**
- None. There is no `notes.md`, so there are no unticked items.
