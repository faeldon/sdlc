VERDICT: PASS

The change does what the intent's Outcome asks. In `landing.py`, a train step that fails on git's lock is retried up to 4 times, 2 seconds apart, by `_run_retried()`. After the retries are spent, the stop names the lock and says to rerun, and `_land_refused()` skips `_train_fail()`, so the change isn't ejected. Any other refusal is recorded at once, as before.

## Notes
- The intent is Tier 1 and the change has no `checks.md`, so there are no acceptance checks to read.
- The intent names no command a person would run end to end. I ran the change's own lock tests, six in all. They cover a step that fails on the lock once and then lands, one that fails every time and stops with the lock named, and a real refusal that is not retried.
- The gate record `build/round-1.gate.md` is `GATE: PASS`, from `./check.sh`, exit 0.
- The intent's open question (a constant or a `[land]` key) is settled as constants: `LOCK_TRIES = 4` and `LOCK_WAIT = 2.0`. The intent allows this, since `GATE_FIXES` is also a constant.
- A gate or an accept that fails is never read as a lock failure (`_met_lock()`), which is correct.
- The README note matches the behaviour.

## Evidence
$ cat .sdlc/work/268-train-retries-index-lock/build/round-1.gate.md
$ git diff HEAD -- plugins/factory/scripts/landing.py plugins/factory/README.md
$ uv run --group dev pytest tests/test_land.py tests/test_train.py -q -k "lock" -p no:cacheprovider
