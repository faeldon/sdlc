DECISION: READY

**Why:** Every outcome in the Tier 1 intent is built and tested. A step that fails on git's lock once and then lands, one that fails every time and stops naming the lock, and a real refusal that gets one try are each covered by a test. All five round-1 reviews are `VERDICT: PASS`, the gate is green, and nothing Critical or High is open. The retry never forces, never removes the lock file, and never ejects the change for a lock refusal.

**Open items**
- NIT (code): `landing.py:130`: `_land_refused()` matches any `why` containing `index.lock`, so a refusal that merely quotes that text loses its own `plain` and its eject.
- NIT (code, docs): `plugins/factory/README.md:~108`: the new sentence leaves an over-long line. Reflow it.
- NIT (test): `tests/test_train.py`: no test pins that a gate's or accept's output is excluded from `_met_lock`, or covers its `problem` branch.
- NIT (test): the stderr line for a retry is never asserted.

**Decisions to confirm**
- SETTLED: D1: the intent's open question allows a constant, `GATE_FIXES` is the precedent, and the security and behaviour reviews agreed. `LOCK_TRIES = 4` and `LOCK_WAIT = 2.0` are internal to `landing.py`, so this is not a published interface or a policy.

**For the person at ship**
- Read `landing.py` first: `_run_retried()`, `_met_lock()`, and the `_land_refused()` branch that skips `_train_fail()` when the lock was the cause.
- No published interface is touched, and nothing destructive.
- `landing.py` is a sensitive path, and the reviews covered it at full depth.

- IMPACT: patch — a landing train now waits out git's lock instead of stopping; nothing anyone receives changed.

`notes.md` does not exist, so there are no undone items.
