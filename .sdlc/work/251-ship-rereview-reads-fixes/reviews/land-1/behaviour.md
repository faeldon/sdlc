VERDICT: PASS

The spec names no end-to-end command beyond `preflight <NNN> --fixes`. I ran that, and the tests the spec names for R1–R17.

## Notes
- **No `checks.md`:** this change has none, so there is nothing to read or expect.
- **`preflight --fixes` on this change:** it printed `scope: full` with `why: no review round is recorded`. That is what the spec says for a change with no recorded round, and it exited 0.
- **Tests:** the `test_ship_rounds.py`, `test_ship_marker.py`, `test_skills.py` and `test_modules.py` run passed, all 615.
- **Gate:** the record `build/round-1.gate.md` says `GATE: PASS`, from `./check.sh`. I did not run the gate again.
- **Not run:** the spec lists one person's check in Verification, a paid interactive `/sdlc:ship` on a deep diff with two fix rounds. It is not a requirement's check, so I left it.

## Evidence
$ cat .sdlc/work/251-ship-rereview-reads-fixes/build/round-1.gate.md
$ uv run --group dev pytest -q -n auto tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_skills.py tests/test_modules.py
$ uv run --quiet --script scripts/sdlc.py preflight 251-ship-rereview-reads-fixes --fixes
