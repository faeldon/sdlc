DECISION: READY

**Why**
All five reviewers passed in round 1, and R1 to R6 each have code and a test by their account. The code and security reviewers found no stale read in the memo'd steps, the round gate is green, and what's left is three nits. There is no `decisions.md`, and `notes.md` has no unticked item, so there is no default to weigh and no undone item to dispose of.

**Open items**
None unresolved: no reviewer asked for a CHANGE. The nits are recorded in `findings.md`:
- F1 (code, minor): `_git_run()` drops `input` when `binary=True`; no caller passes both.
- F2 (test, recorded): `notes.md` calls 395 "a little above" the pre-change count, but the test reviewer measured 225 with only the new step memos removed.
- F3 (test, minor): R3's test never drives a step's refusal path.

**Decisions to confirm**
None.

**For the person at ship**
- **Look first:** `plugins/factory/scripts/landing.py`, a sensitive path. Check `_git_run()`, the callers moved onto it (including `_land_commit()`, which now checks the return code) and the three step wrappers. Then check the two memo-emptying points in `factory.py`, in `_run_check()` and at gate-slot entry.
- **Full suite:** the builder never got a full run to pass on the final code. The first had two failures, both fixed and passing by name; the second was cut off at 11%. The green gate is `./round-check.sh` at round scope, so the landing's gate is the first full run to rely on.
- **The speed gain is smaller than the notes suggest:** against the code before this change it is about 225 git calls down to 149, not 395 down to 149. `notes.md` and the `STEP_GIT_BOUND` comment give only the 395 figure.
- **R5 is a weak check:** it stayed green with a forget deliberately broken. R1 and R4 are the tests that catch a missing one.
- **Published interfaces:** the spec changes none; step output and records stay as they were.

- IMPACT: patch — landing steps start fewer git processes; no command, output, record or setting changes.
