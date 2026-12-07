VERDICT: PASS

After the rebase, the park and `ready` commands still behave as they did on `61532b4c`. I ran the same sequence in scratch repos with that commit's `factory.py` and with this change's:

- `ready` with nothing ready, then with one ready change
- `check`, then a busy `gate` that parked the change, and a second busy `gate`
- `park --clear` on a live park (refused) and on an expired one (removed)
- `park --wait` through to the deadline
- `park --help` and `ready --help`

With times and temporary paths masked, the only difference was each scratch repo's own `head` hash. The park record, refusal wording, `ready` JSON and help text matched.

I set both loop markers in the calling environment for that run. The host's check saw neither, and it did get `SDLC_CPUS`.

## Notes

**`checks.md`** (read, not run):
- **No test is removed or renamed (R7):** I expect it to pass. The only `def test_` line removed from `tests/` is `test_take_markers_moves_both_markers_out_of_the_env`, and it is added back under the same name without its `tmp_path` argument.
- **No test is skipped (R7):** I expect it to pass. The diff of `tests/` adds no `skip`, `skipif` or `xfail` mark.

**The spec's Verification:**
- The targeted pytest command passed, 191 tests.
- The two R10 tests passed, and so did `tests/test_factory_ui.py` (20 tests).
- `factory.py` is 9,389 lines and `parking.py` is 354.
- For `./check.sh` I relied on the gate record, `build/land-1.gate.md` (PASS, exit 0), and did not run it again.
- I did not run the spec's two R7 commands, since they repeat the checks in `checks.md`. I read the `tests/` diff instead.

**Not run end to end:** `claude`, the worktree setup through `open-seed`, the UI server and screenshot commands, and a landing's busy gate. The tests above cover the environment those commands are given. I ran no named test for the landing's busy gate, so that rests on the gate record.

## Evidence

$ uv run --group dev python -B /tmp/beh293-land1.x0IcrA/e2e.py "$PWD"
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_factory_park.py tests/test_windows.py tests/test_autopilot.py -k "parking or park or child_env or env or windows or ready or markers"
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
$ uv run --group dev pytest -q -n auto tests/test_factory_ui.py
$ wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py; grep -rlE 'cmd_shots|\bshots\(' tests/*.py
$ git diff 61532b4c288517abeedc64a97f641f72483aa822...HEAD -- tests/
