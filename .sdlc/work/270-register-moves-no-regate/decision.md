DECISION: READY

**Why:** All eight requirements have code and a test that fails without it, by the test reviewer's account. The gate is green (`./check.sh`, exit 0). Every round-1 verdict is PASS, with only style nits. The security review found that `register_only()` decides from the tree diff, fails closed on any git error, and sends a change that carries the register back to the old re-stack path. I read the reviews and spec, not the code or tests. No `notes.md` or `decisions.md` exists, so there are no open defaults or undone items.

**Open items:**
- None. Three NITs remain (code: `land_question()` docstring wrapping; test: a question pin split mid-phrase; docs: README wording on `[land] moves`), and none blocks the change.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`: `register_only()` and the two call sites in `cmd_land_close()`, before the close and in the race after a refused close. This file is in `[review] sensitive`.
- Check the wording of the new clause in `land_question()` against `plugins/factory/skills/land/SKILL.md` Step 2. The yes now covers register-only moves landing without a new gate. The docs reviewer didn't compare the two texts word for word. The `rg` check in `checks.md` and the question pins cover it.
- No published interface is touched beyond what the approved spec's *Contracts touched* names. The question wording is the only thing a WAIT approves here, and spec R7 approved it.
- The one residual risk is accepted in the spec. A host whose `[commands] check` reads the register could land a tree its gate never saw. The register commit was already on the base unchecked.

- IMPACT: patch — a landing train costs fewer gates and review rounds when only the register moved. Nothing a holder of the previous release must do, or can newly do. `register_moves` is one added key in the train state, which reverted code ignores.

**Undone items:** none.
