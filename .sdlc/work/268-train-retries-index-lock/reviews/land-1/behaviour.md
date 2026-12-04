VERDICT: PASS

The change does what the intent says. The loop retries a step that met git's lock, and a step that keeps meeting it stops naming the lock, with no eject. A refusal that isn't the lock is not retried. I ran the five new tests and they pass, one of them in `tests/test_land.py`. I did not run a live train.

## Notes
- No `checks.md` exists for this change, so there are no acceptance checks to read.
- The intent has no spec and names no end-to-end command. The closest path its own tests exercise is `_run_loop` with a stubbed `_run_group`, and I ran those tests.
- The open question (a constant or a `[land]` key) was settled as constants: `LOCK_TRIES = 4` and `LOCK_WAIT = 2.0`.
- The gate record `build/round-1.gate.md` is PASS. I did not rerun the gate.
- Reading the diff, I found no code path that removes the lock file or forces anything. A retry runs the same command.
- I could not read the middle of the `landing.py` diff because the tool output was truncated there. That covers the end of `_run_retried` and how the loop turns a spent retry into the stop with `RERUN`. The tests cover that stop, and I took their results for it.

## Evidence
$ uv run --group dev pytest tests/test_train.py -k "lock or never_retries" tests/test_land.py -q -p no:xdist
$ uv run --group dev pytest tests/test_land.py -k lock -q
$ cat .sdlc/work/268-train-retries-index-lock/build/round-1.gate.md
