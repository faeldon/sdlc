DECISION: READY

**Why**
Round 2 passed all five reviews, and the one kept change (the `checks.md` greps that a rewrap could fail) was made. By the reviewers' account, R1–R16 have tests, R17 and R18 have `checks.md` sections, R19 is covered by the gate, and the round 2 gate is green. What's left is minor nits, recorded in `findings.md`, and none would stop a later run.

**Open items**
None. There is no unresolved CHANGE.

**Decisions to confirm**
None. There is no blocking decision or open default.

**What the person should see at the landing**
- SHOWN: the train's reason offers raising the check's own `Timeout:` line while the change is paused, already committed as stacked. No test edits the line during that pause — the code reviewer didn't trace it. From reading `_amend_record()`, the edit would be amended into the change's commit with the rest of its folder, but I ran nothing.
- SHOWN: an open change whose `checks.md` already has a prose line starting `Timeout:` will now have it read as a limit, or reported as a problem — the spec's compatibility note.
- SHOWN: the outer limit on `accept` grows with the number of checks and their limits, so many 1800-second checks could hold a train's run lock for hours — spec R14 asks for this, and each check is still bounded.
- SHOWN: the suite shows a raised limit passing by recording the limit handed to the check, not by waiting past 300 seconds — the maintainer's `sleep 310` step is the only real-time proof, as the spec's Verification says.

**For the person at ship**
- Look first at the diff of `plugins/factory/scripts/landing.py`, `train.py` and `autopilot.py`. They are sensitive paths: the timed-out wording, the rerun offered on a pause, autopilot's hold, and a changed limit counting as a changed check.
- The published interfaces were all approved in the spec:
  - the `[checks] timeout` key (R1, R2);
  - the `Timeout:` line in `checks.md` (R4, R5);
  - `timeout`, `timeout_set` and `timed_out` in the JSON (R6, R7);
  - the `Timed out:` line in `build/land-accept.md` (R8, *Contracts touched*);
  - the note in `templates/checks.md` (*Contracts touched*, irreversible path).

- IMPACT: minor — a repo can now set the acceptance checks' time limit, per repo or per check, and a timeout is reported as one. With nothing set, the limit stays 300 seconds.

**Undone items**
There is no `notes.md`, so there is nothing to carry forward.

**How to recover**
- RECOVER: templates/checks.md: fix forward: a follow-up release corrects the template's note about the `Timeout:` line. A host that copied it into `.sdlc/templates/checks.md` corrects its own copy by hand, as a revert doesn't reach it.
