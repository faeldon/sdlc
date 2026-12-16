DECISION: READY

**Why**
- Every requirement is built, and round 2 is all `VERDICT: PASS` from the code, test, docs and behaviour reviewers.
- Both findings kept from round 1 are fixed. The README, the build skill and the refusal text in `decided_after_decision()` now say the same thing.
- `build/round-2.gate.md` is `GATE: PASS`. The behaviour reviewer ran four of the change's tests and they passed. I ran nothing myself.
- The change has no `notes.md` and no `decisions.md`. So there are no unticked items, no open defaults and no blocking lines to settle.

**Open items**
- None. Two reviewer nits are not in `notes.md`:
  - **Test (S, low):** add an assertion in `tests/test_factory_decisions.py` that an ESCALATE refusal doesn't name `/sdlc:ship`.
  - **Docs (S, low):** `plugins/factory/README.md` has no `stop` row for the build-after-decision stop, only a paragraph after the steps table.

**Decisions to confirm**
- None.

**For the person at ship**
- Look first at `decided_after_decision()` and its call in `_task_prompt()`'s `decided` branch in `plugins/factory/scripts/factory.py`. Then look at the new stop in `run_state.loop_state()`.
- The change adds no published interface. `autopilot.py` and `landing.py` are untouched, so there is no sensitive-path deep review.
- The change's own two `checks.md` sections cover R9 and R10 and are read, not run. Reviewers expect both to pass.

- IMPACT: patch — the factory now refuses `agent --task decided` once a `decision.md` exists. It also stops a run whose last builder report came after the decision, where before it handed back an unreviewed build. No command, config key or contract is added.

No `notes.md` exists, so there are no undone items to dispose of.
