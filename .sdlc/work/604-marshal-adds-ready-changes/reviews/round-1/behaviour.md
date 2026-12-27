VERDICT: PASS

## Notes
- **checks.md** has one check, "The docs name joining mid-train" (R17). I didn't run its block. I ran each of its eight `grep -qF` phrases myself, against the same files, with whitespace squeezed the way the block does it. All eight are present, so I expect the check to exit 0. The files are `agents/marshal.md`, `factory/README.md`, `skills/land/resume.md`, `docs/REFERENCE.md` and `scripts/metrics.py`.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows PASS for both attempts: attempt 1 was local, and attempt 2 ran remotely with `Scope: round`.
- The spec names no person-run command for this change. The closest end-to-end path is the factory train driven through a fake marshal, which the change's own tests exercise.

## Evidence
I ran the tests that cover the spec's requirements, using 2 workers (`SDLC_CPUS=2`). The command was `pytest -n 2` over `tests/test_train.py`, `test_land.py`, `test_status.py` and `test_train_lifecycle.py`, filtered by `-k` on add, joined, joins, next, lifecycle, garbled, marshal and ruling.

All 83 selected tests passed in 89 seconds. Judging by the `-k` filter, they should include:
- the ADD-line reader (R1);
- the refusal cases for who may join, dependencies, the batch limit, autopilot's train and a train begun before 604 (R2, R5–R7);
- a signal, or `land.auto` off, sending a change to the next landing (R3, R4);
- a stop taking no addition, and an addition riding on a fault call (R8);
- the mid-train join, its commit message, and a change leaving at its commit (R9–R11);
- the status output (R13);
- the lifecycle table (R14).

I didn't list the test names to confirm each one ran.
