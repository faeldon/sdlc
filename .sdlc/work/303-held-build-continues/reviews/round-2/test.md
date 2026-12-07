VERDICT: CHANGES

- CHANGE: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes.

## Notes

**What is left of that change.** Only one assertion is missing. `test_the_run_fields_are_the_run_start_names` (tests/test_factory.py:1216) now compares every `RUN_KEYS` field and checks that the digest moves with `sensitive`. It never shows that `hold` accepts `start`'s `hold.run` on that host, although its docstring says it does.

- Its only `cmd_hold` call (line 1239) passes the old digest and expects a refusal.
- Every approving hold that succeeds elsewhere in the tests is on a host with no `[commands] check` and an empty `sensitive` list.
- So if `cmd_hold` hashed `None` or `[]` in place of the base branch's gate and list, these tests would still pass. On a real host with a gate, every approving hold would then be refused. I found this by reading the code and tests, not by mutating the code.

The fix is to call `cmd_hold(tree, "008", "288", "build", run)` before the `sensitive` edit and assert exit 0. Setting a `[commands] check` in that host's config would pin the gate too.

**The other kept changes are done:**
- The mixed wait now releases, and a later overlap still blocks.
- `hold --wait` survives a removed folder.
- The autopilot cases assert the exact refusal.
- The release's sixth condition is covered.
- The rerun test advances the clock.
- The wait's stage and bound exits are covered, with a stub that fails instead of looping.
- `test_land` reports a hold that doesn't start.
- `test_train` runs two closes.
- The board and `status` wiring is read from a real record.
- Both UX lines are in the build skill and pinned.

**Nits:**
- NIT: tests/test_factory.py: no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included {tests S low}
- NIT: tests/test_factory.py: R3's vouch-before-write order is untested; `vouched()` passes in either order {tests S low}
- NIT: tests/test_factory.py: `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested {tests S low}
- NIT: tests/test_land.py: `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out {tests S low}
- NIT: tests/test_land.py: the rework's catch around `released_by()` in `cmd_land_close()` is untested; make it raise and assert the close still succeeds with `released: []` and `released_problem` {tests S low}

**Checks and runs:**
- The change has no `checks.md`.
- The gate record (`build/round-2.gate.md`) is `GATE: PASS` on attempt 2, with `./check.sh` exit 0. Its saved tail shows no test count.
- Attempt 1 failed with `1 failed, 4936 passed, 30 skipped`, on `test_no_test_takes_a_fixture_it_never_uses` (`test_the_build_skill_waits_out_a_hold_in_the_open: tmp_path`). That is fixed.
- I ran `uv run --group dev pytest -q tests/test_factory.py::test_the_run_fields_are_the_run_start_names tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes tests/test_factory_seed.py::test_a_held_seed_opens_at_plan_with_no_spec_and_holds -p no:cacheprovider`: 3 passed.
