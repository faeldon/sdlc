VERDICT: CHANGES

- CHANGE: tests/test_factory.py: R12's `test_hold_refuses[autopilot-release]` can't fail. Its tree has no approving hold, so without the autopilot guard `hold --release` still exits 1 ("approves no run") and writes nothing. Assert the refusal says "never under autopilot" for every `autopilot*` case, or give the release case an approving hold that would otherwise start.
- CHANGE: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes.
- CHANGE: tests/test_factory.py: R5's sixth condition (`(tier, stage)` still in `HOLDS`, no `restart`, `upgraded` or `reask`) has no test; deleting both checks in `release_state()` passes. Add one that takes an approving hold, moves the change to `stage: build`, and asserts `hold --release` refuses and writes nothing. Also call `release_state()` with a `start` carrying `upgraded`, `restart` and `reask`, and assert `starts` is false.
- CHANGE: tests/test_factory.py: R3's "a rerun changes no byte" can pass while the record is rewritten, because `SINCE:` has one-second resolution and both calls can land in the same second. Stand in for `factory._clock` so it has advanced before the rerun.
- CHANGE: tests/test_factory.py: R7's "returns once `(tier, stage)` has left `HOLDS`" has no test, and neither does the `HOLD_WAIT` bound. Add a pause stub that moves the stage to `build` while the wait is still open, and assert one pause and a return. Add a `HOLD_WAIT = 0` case that returns with no pause and `starts` false. Have the stub raise after a few calls, so a broken exit fails instead of looping.
- CHANGE: tests/test_land.py: R8's only approving hold reported has `starts: True, why: []`, so `released_by()` could hardcode both and pass. Add an approving hold that doesn't start (a stale run digest, or a dropped second wait) and assert `starts` false with its `why`.
- CHANGE: tests/test_train.py: R8 says the loop's exit carries the union of `released`, but the stubbed loop runs only one `--close`, so keeping just the last close's list passes. Run two closes with different `released` entries and assert both are in the exit JSON.
- CHANGE: tests/test_board.py: R9's wiring is untested. `test_held_step_names_an_approved_run` hands `held_step()` a made-up dict, `test_status_records_only_gain_keys` checks only that the key exists, and nothing covers the `board.py` line. Add a test with an approving `runs/held.md` on disk, and assert that both `status` and the board's card give `held_approves` and the "approved run" next step.

## Notes

**Gate** (`build/round-1.gate.md`): `GATE: PASS`.
- Attempt 1 failed with `1 failed, 4928 passed, 30 skipped`: `test_each_command_sits_beside_its_handler[factory]`, `factory.py: adapters not beside their handler: [('hold', 'cmd_hold', 'hold_release')]`.
- Attempt 2 exited 0. Its recorded tail holds only the plugin validation output, so it shows no test count.

**Test run:** `uv run --group dev pytest -q -p no:cacheprovider "tests/test_factory.py::test_hold_refuses" tests/test_factory.py::test_an_approving_hold_records_its_run_and_is_vouched` gave 17 passed. The findings above come from reading the code and tests; I did not mutate any file to confirm them.

**Well covered:**
- R1: all the question forms.
- R4: the old two-line record, both while waiting and after the close.
- R5: the nine cases the spec lists.
- R6: the release is spent once.
- The seed and its opened change agree on the digest (`test_factory_seed.py`).
- The copied reader in `factory_records.py` is pinned to `factory.py`'s.
- R10, R11 and R13 have token tests on the skill and doc text.

There is no `checks.md`, so there are no acceptance checks to judge.

- NIT: tests/test_factory.py: no test covers a failing `_vouch()` in `hold --approves` or `--release`, where nothing should be written, `intent.md` included {tests S low}
- NIT: tests/test_factory.py: R3's vouch-before-write order is untested; `vouched()` passes in either order {tests S low}
- NIT: tests/test_factory.py: `--release` or `--wait` combined with `--on`, `--approves` or each other is refused in code but untested {tests S low}
- NIT: tests/test_land.py: `released_by()` has no case for a hold that doesn't name the closed change, or for a dropped held change; both should be left out {tests S low}
