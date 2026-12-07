VERDICT: PASS

## Notes

**Kept change.** It was made as worded. AGENTS.md now says "Eight" writes before a WAIT, has the new `start --for build` sentence before "Never a stash", and says "outside the eight above" (line 260).

**Reworked code and tests.**
- `test_seen_names_only_what_the_train_absorbs` can fail: without the `not w["hold"]` filter, the record would read `SEEN: 289, 291`, which the test rejects. It also checks that 291 still blocks the release.
- `test_a_mixed_wait_releases_once_the_holding_change_closes` still covers the other side: an overlap the question showed (289) is recorded as seen and doesn't block.
- `test_the_run_fields_are_the_run_start_names` now asserts that `hold` accepts `start`'s digest on a host with a gate and a sensitive list.

**Checks.** The change has no `checks.md`.

**Run.** The gate record `build/round-4.gate.md` says PASS (`./check.sh`, exit 0, tree unchanged). The 80 lines of output it keeps don't include a test count. I ran three named tests in the foreground, and all 3 passed:

`uv run --group dev pytest -q tests/test_factory.py::test_seen_names_only_what_the_train_absorbs tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes tests/test_factory.py::test_the_run_fields_are_the_run_start_names`

**Nits from round 3 that are still true.**
- NIT: tests/test_factory.py: no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included {tests S low}
- NIT: tests/test_factory.py: R3's vouch-before-write order is untested; `vouched()` passes in either order {tests S low}
- NIT: tests/test_factory.py: `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested {tests S low}
- NIT: tests/test_land.py: `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out {tests S low}
- NIT: tests/test_land.py: the rework's catch around `released_by()` in `cmd_land_close()` is untested; make it raise and assert the close still succeeds with `released: []` and `released_problem` {tests S low}
