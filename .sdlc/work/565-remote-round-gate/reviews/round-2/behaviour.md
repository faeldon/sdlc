VERDICT: PASS

The kept change is made. The gate now checks that the mirror is private before it builds the scratch commit. CONTRIBUTING.md now says so.

## Notes
- `checks.md` isn't in the change folder, so there were no acceptance checks to read.
- **R3-style test:** `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed` has the stand-in `gh` answer something other than `true`, and the run exits 75. It also asserts the bare mirror received nothing.
- **Gaps:** a failing `gh` call is covered at `tests/test_remote_gate.py:734`.
- **Not run:** a real GitHub mirror. I didn't run a live dispatch, and the tests use stand-ins.

## Evidence
- **Gate record:** `build/round-2.gate.md` reads PASS (`./check.sh --round`, Scope: round, exit 0). I did not rerun the gate.
- **Code:** `attempt()` in `tests/remote_gate.py` (lines 330–335) runs `gh api repos/{mirror} --jq .private` right after the mirror is read. It falls back unless the call exits 0 and prints `true`. This happens before `scratch_commit()` and before any push.
- **Docs:** `docs/CONTRIBUTING.md` lines 199–202 now say the mirror must be private, that the gate checks it with `gh api … --jq .private`, and that it falls back on a mirror that isn't private or that `gh` can't read.
- **Tests:** `uv run --group dev pytest tests/test_remote_gate.py -q -n 2` ran with `SDLC_CPUS=2`. All 36 passed.
