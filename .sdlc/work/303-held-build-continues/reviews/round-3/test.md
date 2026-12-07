VERDICT: PASS

## Notes

**The kept change is done.** `test_the_run_fields_are_the_run_start_names` now sets a gate and a sensitive list on the host's base branch. It asserts that `cmd_hold` accepts `start`'s `hold.run` (exit 0, approves `build`), then that the digest changes and is refused once `sensitive` changes.

**D5, new in this rework, is covered.** `test_a_stop_that_asks_spends_the_yes` would fail without `spend_hold()` in `cmd_start()`. It checks four things:
- A hold that starts is left unspent.
- Under autopilot, `start` writes nothing.
- A stop records a vouched `RELEASED:` line.
- Nothing starts after the cause is reverted.

`test_the_build_skill_waits_out_a_hold_in_the_open` pins the skill and README wording.

**Nits:**
- NIT: tests/test_factory.py: no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included {tests S low}
- NIT: tests/test_factory.py: R3's vouch-before-write order is untested; `vouched()` passes in either order {tests S low}
- NIT: tests/test_factory.py: `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested {tests S low}
- NIT: tests/test_land.py: `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out {tests S low}
- NIT: tests/test_land.py: the rework's catch around `released_by()` in `cmd_land_close()` is untested; make it raise and assert the close still succeeds with `released: []` and `released_problem` {tests S low}

**A smaller gap, not weighed as a nit:** in `cmd_start()`, no test shows that a refused `start` leaves the yes unspent.

**Checks and runs:**
- The change has no `checks.md`.
- The gate record (`build/round-3.gate.md`) is `GATE: PASS` on attempt 1, with `./check.sh` exit 0 and the tree unchanged. Its saved tail shows no test count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider` on `tests/test_factory.py::test_the_run_fields_are_the_run_start_names`, `::test_a_stop_that_asks_spends_the_yes` and `::test_the_build_skill_waits_out_a_hold_in_the_open`: 3 passed.
