VERDICT: PASS

The spec names no interactive path, and its person-run check is a paid `/sdlc:ship` pass. I ran the closest path the change's own tests exercise: the new round, scope and question tests, plus the skill and module invariants. All 615 tests passed. `drift` reports nothing, as the spec's Verification asks.

## Notes
- `checks.md` does not exist in this change folder, so there are no acceptance checks to read.
- The gate record, `build/round-1.gate.md`, reads `GATE: PASS` with exit 0 on `./check.sh`. I did not rerun the gate.
- I did not run the person's interactive `/sdlc:ship` pass on a deep diff, since it is paid and interactive.
- The test file `tests/test_ship_rounds.py` holds the R1–R17 tests. I did not check each named test against its requirement one by one, only that the file passes.

## Evidence
$ cat .sdlc/work/251-ship-rereview-reads-fixes/build/round-1.gate.md
$ uv run --group dev pytest -q -n auto tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_skills.py tests/test_modules.py
$ uv run --quiet --script scripts/sdlc.py drift
