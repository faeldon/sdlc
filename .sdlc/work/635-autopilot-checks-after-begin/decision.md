DECISION: READY

**Why:** All five reviewers in round 1 gave `VERDICT: PASS`, and the gate record is `GATE: PASS`. I found no open Critical or High finding, no disagreement and no departure from the spec. The only findings are two nits, F1 and F2, both marked minor. The one open default, D1, is answered by spec R7.

**Open items:** none.

**Decisions to confirm:**
- SETTLED: D1: Spec R7 asks for one `_moved_undo()` helper shared by `train --stop` and `train --eject`, with the eject's JSON carrying `moved_undo` by the same rule `--stop` uses. The build does that for every eject. It only affects what the eject prints, and the person already approved the spec (Design, "The `moved_undo` rule in `_train_stop()` becomes a helper…").

**What the person should see at the landing:**
- SHOWN: `autopilot.py`, `landing.py` and `train.py` are sensitive paths, and `autopilot.py` is under `[autopilot] guards`. Autopilot holds this change, so it lands only through the person.
- SHOWN: `train --eject` now takes "checks still due before the commit" as a fault, with cause `refusal`, so autopilot can eject a change whose post-begin checks fail. This is what the approved spec's R5 and R6 describe, and `EJECT_CAUSES` is unchanged.
- SHOWN: F1 is a garbled `_moved_undo()` docstring in `train.py`, and F2 is an over-long line in `docs/REFERENCE.md`. Both are minor, and the findings note marks both as below the filing bar.

**PERSON:**
- PERSON: On a host with acceptance checks, watch one autopilot run land a batch that has a far-behind change. Its `land-accept.md` should show one `By: autopilot` attempt on the brought-up build. This is a paid run, so the person runs it (spec, Verification).

**For the person at ship:**
- Look first at `land_batch()` and `train_ran()` in `plugins/factory/scripts/autopilot.py`. Then read `_train_eject()`, `_accept_fault()`, `_moved_undo()` and `BRING_UP_WAY` in `plugins/factory/scripts/train.py`.
- The change touches no published interface beyond the one the spec's *Contracts touched* names, and the person approved the spec. The new `TRAIN_COMMANDS["eject"]` entry is internal to autopilot.

- IMPACT: patch — Autopilot's train no longer stops on a far-behind change, and a change whose checks fail now leaves the train alone. No config key, command or output a host relies on is removed. The eject gains a new fault and the output gains a `moved_undo` field.

`notes.md` doesn't exist, so there are no undone items.
