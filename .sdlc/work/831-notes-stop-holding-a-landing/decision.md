DECISION: READY

**Why:** The last round is all `VERDICT: PASS`. The one kept change from round 1 (F2, notes read from `decision.md` instead of the landing commit) is made. `commit_notes()` now reads the notes from the commit's own message, and a new test covers a commit made before the train. The round-2 gate is green. What remains is nits and one autopilot reporting gap, which `notes.md` records. There is no `decisions.md`, so no default is open.

**Open items:**
- None that block. Round-2 nits are filed below the factory's bar: the untyped `read` in `landing.py:633`, the public `unseen_notes()`, the unchecked-note equality test, and two README wraps.

**Decisions to confirm:**
- None.

**What the person should see at the landing:**
- SHOWN: An autopilot landing whose only notes are plain `- SHOWN:` lines now lands by=autopilot with no signal. The notes reach only the commit body, under `Approver's notes:`, and autopilot's end-of-run summary doesn't list them. The spec approves this (R10). The UNDONE item below carries the reporting gap forward.
- SHOWN: A commit written before this change holds its notes under `Shown at landing:`. `commit_notes()` reads only the new headings, so if such a change is put back and relanded by an auto train, its exit JSON lists no notes. The commit itself still has them.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py` (`land_signals()`, `decision_shown()`, `land_message()`) and `train.py` (`commit_notes()` and `unseen_notes()` in `_train_reading()`).
- No published interface was touched beyond what the approved spec names. It covers the approver's reply, the WAIT's self-approval, the commit text and `signals=`.

- IMPACT: patch — some landings that only had plain notes stop asking, and a new `- UNCHECKED:` line is added to the approver's reply. Nothing a holder of the previous release must change.

- UNDONE: code: plugins/factory/scripts/autopilot.py:1779: An autopilot landing with only plain `- SHOWN:` notes now lands without a word to the person. The notes reach only the commit message. Before this change those notes raised the `shown` signal and counted toward change risk. Now `train_ran()` reads `landed`, `ejected`, `proposed` and `deploys` from the `train --run` output but never its new `notes`, so autopilot's end-of-run summary leaves them out. REFERENCE.md still says plain notes land 'its report listing them'. Fix: carry `run_out["notes"]` into `got` and into autopilot's run summary, or correct the docs. Failure scenario: Autopilot builds a change whose approver writes READY plus `- SHOWN: a test may flake — it leans on a clock`. land_signals gives no signal, so the change lands by=autopilot. The autopilot summary shows nothing of the note, and the person sees it only by reading the commit body. (true, but against the spec or a recorded answer: the spec approves this. R10 and the Design ("No code in `autopilot.py` changes", and the intent's *Downstream*) approve that plain notes stop weighing in change risk. `train_ran()` never reported notes before this change either, so the notes were already on the commit alone. The missing reporting is in `autopilot.py`, which this change doesn't touch (`untouched`), so it is for later. This drop is carried to `notes.md`.) → seed: Autopilot's end-of-run summary reports the notes of changes it landed unseen
