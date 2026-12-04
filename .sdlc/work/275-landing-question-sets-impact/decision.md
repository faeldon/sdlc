DECISION: READY

**Why:** Both rounds ended in all `VERDICT: PASS`. Round 2 made the one change round 1 had kept: `docs/REFERENCE.md` now describes the `impact=`/`proposed=` trailer. The new retry test covers a rerun after a failed commit. The gate record `build/round-2.gate.md` reads `GATE: PASS`. The security review re-checked the new input path: a person's impact is accepted only under `--by person`, only as one of `factory.IMPACTS`, only for a change in the batch, and only once per change. What remains is nits. I read the review files and the plan; I did not read the diff or the code, and I ran no tests.

**Open items:**
- NIT (docs reviewer): `plugins/factory/README.md:98` leaves a dangling "and" on a line of its own. Rewrap the paragraph.
- NIT (code reviewer): `docs/REFERENCE.md:1741` has a long line next to short ones. Rewrap the paragraph.
- NIT (test reviewer): no test in `tests/test_train.py` covers a person's `none` impact over an approver's part.

**Decisions to confirm:** none. The change folder has no `decisions.md`, so there is no ledger line and no open default.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`: `_persons_impacts()`, `_land_readiness()`, `cmd_land()` and `land_message()`.
- Next, the reworded `land` skill WAIT (`yes, with a change`) in `plugins/factory/skills/land/SKILL.md`.
- The question's answer set changes from `yes, with a fix` to `yes, with a change`, which the approved spec covers (R2, R8).
- `impact: major` stays a signal, and a changed impact never clears a self-approving landing (R7). A test covers it.
- No published interface beyond those in the approved spec is touched.

- IMPACT: minor — someone landing with the factory can now change a change's impact at the landing, and `Sdlc-Landed` gains optional `impact=` and `proposed=` fields. `yes, with a fix` is renamed `yes, with a change`.

**Each undone item's disposition:** `notes.md` does not exist, so there are no unticked items.
