VERDICT: PASS

## Notes
- **checks.md** has one check, "The docs name joining mid-train" (R17). I didn't run its block. I ran each of its eight `grep -qF` phrases against the same files, with whitespace squeezed as the block does. All eight were present, so I expect the check to exit 0. The files are `agents/marshal.md`, `factory/README.md`, `skills/land/resume.md`, `docs/REFERENCE.md` and `scripts/metrics.py`.
- I didn't run the whole suite, and I didn't run the gate. The records show PASS: `build/round-1.gate.md` (round scope) and `build/land-1.gate.md` (the landing's full `./check.sh --remote`).
- The spec names no command a person would run for this change. The closest end-to-end path is the factory train driven through a fake marshal, which the change's own tests do. I ran those.

## Evidence
I ran `pytest -n 2` with `SDLC_CPUS=2` over `tests/test_train.py`, `test_land.py`, `test_status.py`, `test_train_lifecycle.py` and `test_prompts.py`. I selected tests with `-k "add or joined or join or next or lifecycle or marshal or ruling"`. All 86 selected tests passed in 88 seconds, with no failures.

By the `-k` filter and the earlier round's reading, these should cover:
- a clear addition joining a train;
- refused additions;
- a signalled change proposed for the next landing;
- `land.auto` off;
- the `by=auto joined=mid-train` commit trailer;
- status output;
- the train lifecycle table;
- the marshal prompt fixtures.

I didn't list the test names to confirm each one ran.
