VERDICT: PASS

The R1–R6 tests all pass, including the end-to-end R3 test, and the code matches the spec's design.

## Notes

- **R1 and R6.** `factory.py` has `OWN_SCRIPT_ENV`, which `UNSET_FOR_SDLC` uses. `_sdlc(..., *, pinned=False)` sets `env[OWN_SCRIPT_ENV] = "factory"` only when `pinned` is true. The pinned/unpinned test and the constant-equality test both pass.
- **R2.** `_preflight()` and both `ship` calls in `cmd_land()` pass `pinned=True`. The stand-in test passes, and so does the source-scan test that catches a later unpinned call.
- **R3.** `test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory` passes. Its change's `ship` demands a new flag, and the landing still reaches `state: committed`.
- **R4.** The `close` call is unpinned and `closing.py` is untouched. The stand-in test checks this, and `test_a_close_that_hands_off_runs_under_the_parents_hold` passes.
- **R5.** `sdlc.py` is unchanged. The `tests/test_archive.py` own-script tests pass, including the three the spec names.
- **Docs.** `docs/CONTRIBUTING.md` and `plugins/factory/README.md` are edited, as the spec says.
- **Gate.** The record shows `GATE: PASS` for `./check.sh`. I didn't rerun the suite.
- **checks.md.** The change has none, so there is nothing to read or run.
- **Not run.** The spec's person's check needs a later real landing of a change that edits `ship` or `preflight`. That can't happen in this change.

## Evidence

$ cat .sdlc/work/269-landing-ship-args-agree/build/round-1.gate.md
$ git diff plugins/factory/scripts/
$ uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto -k "pinned or own_script or hands_off or handoff or landing_ships or owns_script_env or OWN_SCRIPT or runs_its_own or never_runs"
$ uv run --group dev pytest tests/test_land.py tests/test_archive.py tests/test_train.py tests/test_factory_decisions.py -n 4 -k "pinned or own_script or handoff or hands_off or runs_its_own" -v
$ uv run --group dev pytest tests/test_land.py -k "wants_a_new_flag or pins_every_ship" -v -n 2
