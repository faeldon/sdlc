DECISION: READY

**Why:** All four round-2 reviewers (behaviour, code, docs, security) and the test reviewer returned `VERDICT: PASS`, with no CHANGE items or Critical or High findings. There is no `notes.md`, so nothing was left undone. The one departure from the spec's letter is that the code fingerprints skip `__pycache__/` and `*.pyc`. `plan.md` explains it, and the security reviewer judged it sound.

**Open items:** none.

**Decisions to confirm:**
- SETTLED: D1: Skipping `__pycache__/` and `*.pyc` is explained in `plan.md` as a departure from R4's "every file". The round-1 security review judged it sound, because bytecode only caches already-hashed sources, is gitignored, and hashing it would end every run at its first step. Round 2 raised nothing new. It is an implementation detail inside the spec's own aim (R4–R5), not a scope, policy or interface call.

**For the person at ship:** Look first at `plugins/factory/scripts/autopilot.py`:
- `code_digests()`, the `__pycache__`/`.pyc` skip, and the state's `code` key.
- The `code_changed()` check in the loop, including the `train --cancel` branch near line 1495.
- `own_paths()` holds.

This is a sensitive path. No published interface that the person hasn't approved is touched.

- IMPACT: patch — autopilot now holds changes to its own code and ends a run whose code changes under it. Nothing a holder of the previous release has to do differently, and nothing new they can do.
