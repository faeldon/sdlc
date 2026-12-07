VERDICT: PASS

The park and `ready` commands behave as they did before the change. In scratch repos I ran these with both the base commit's `factory.py` (`d38f0b37`) and this change's:

- `check`
- `gate`, which was busy and so parked the change
- `park --clear` on a live park, which was refused
- `park --wait`, through to past its deadline
- `ready` twice, first empty and then with one change

After masking times and temp paths, the only difference was each scratch repo's own `head` commit hash. The parked record, the refusal wording and the `ready` JSON matched. The base scripts I compared against have the same hashes as those in `d38f0b37`.

The check command saw no autopilot marker and did get `SDLC_CPUS`. No marker was set in that end-to-end run, so the two R10 tests are what cover the marker being dropped.

## Notes

**`checks.md`** (read, not run):
- **No test is removed or renamed (R7):** I expect it to pass. The only `def test_` line removed from `tests/` is `test_take_markers_moves_both_markers_out_of_the_env`, and it is added back under the same name without its `tmp_path` argument.
- **No test is skipped (R7):** I expect it to pass. The changed lines that mention `skip` are `# fmt: skip` comments or their surrounding code, and none adds a `skip`, `skipif` or `xfail` mark.

**The spec's Verification:**
- The targeted pytest command passed, 191 tests.
- `factory.py` is 9,389 lines, down from 9,649, and `parking.py` is 354.
- For `./check.sh` I relied on the gate record, `build/round-1.gate.md` (PASS, exit 0), and did not run it again.
- I did not run the spec's two R7 commands. They compare `<base>...HEAD`, and the work is still uncommitted, so they would print nothing whatever the tests held. I read the diff against the base commit instead.

**Not run end to end:** `claude`, the worktree setup through `open-seed`, and the UI server and screenshot commands. For setup I ran its named test. For the others, the targeted run includes the test that checks each call passes `child_env()`.

The end-to-end script and the base copy of the plugin were already in my scratch directory, `/tmp/beh293-r1`. I read the script and ran it again.

## Evidence

$ uv run --group dev python -B /tmp/beh293-r1/e2e.py "$PWD"
$ git rev-parse d38f0b37:plugins/factory/scripts/factory.py d38f0b37:plugins/factory/scripts/landing.py d38f0b37:plugins/factory/scripts/run_state.py d38f0b37:plugins/factory/scripts/autopilot.py d38f0b37:plugins/factory/scripts/evidence.py
$ git hash-object /tmp/beh293-r1/base/plugins/factory/scripts/factory.py /tmp/beh293-r1/base/plugins/factory/scripts/landing.py /tmp/beh293-r1/base/plugins/factory/scripts/run_state.py /tmp/beh293-r1/base/plugins/factory/scripts/autopilot.py /tmp/beh293-r1/base/plugins/factory/scripts/evidence.py
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_factory_park.py tests/test_windows.py tests/test_autopilot.py -k "parking or park or child_env or env or windows or ready or markers"
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
$ wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py
$ git diff d38f0b37 -- tests/
$ git diff d38f0b37 --name-only -G'skip|xfail' -- tests/
$ git diff d38f0b37 -U0 -G'skip|xfail' -- tests/test_board.py tests/test_modules.py
