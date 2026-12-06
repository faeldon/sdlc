DECISION: READY

**Why:** The last round (round 2) has `VERDICT: PASS` from all five reviewers. Both changes kept from round 1 were made, and no Critical or High finding is open. The gate (`./check.sh`) is green on the build as it stands, and the only warning is the missing plugin icon. The build follows the intent, and nothing in the reviews suggests the spec was wrong.

**Open items:** None. There is no `notes.md`, so no CHANGE is carried over.

**Decisions to confirm:**
- SETTLED: D1: The intent's open question was whether a held ESCALATE moves to `test` like a held READY. The build moves both, as the supervisor's step 3 does and as `finish()` already does for an ESCALATE that isn't held. `land-check` still reports an ESCALATE as one, and the round 2 reviewers found no problem with it. It moves a stage and lands nothing, so the hold and its causes are unchanged.

**For the person at ship:**
- Start with `plugins/factory/scripts/autopilot.py`, where a held change is staged to `test` at the hold and again at the run's end. Both `autopilot.py` and `landing.py` are `[review] sensitive` paths.
- Check that a held change is still never landed and never carries `Sdlc-Landed: by=autopilot`.
- Round 2 security noted that the `held` signal rests on the `runs/autopilot.md` record, which a hand edit could remove. It found no unattended way to exploit that and raised no CHANGE.
- The change touches no published interface.

- IMPACT: patch — someone holding the previous release merely gets better behaviour: a held READY or ESCALATE change now shows up for `land-check` without a hand `factory.py stage` step.

**Undone items:** None. There are no unticked items in `notes.md`.
