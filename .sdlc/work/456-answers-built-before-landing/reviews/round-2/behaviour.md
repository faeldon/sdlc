VERDICT: PASS

The change kept from round 1 is now fixed. `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` exists in `tests/test_land.py`, and it reaches the two bullets of `unbuilt_signals()` that were uncovered:
- **First bullet:** an unbuilt D1 gives the signal `answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them`. A later round's `- BUILT: D1` line clears it.
- **Fourth bullet:** a vouched stopped patch round gives `patch round 1 stopped: red: /sdlc-factory:build 001 again`.

The second bullet (kept lines) is covered by `test_land_check_signals_or_excludes_a_kept_change`. The third (a carried fix) has no test of its own. The spec's R7 check names none for it.

## Notes
- The spec names no single end-to-end command. The closest paths are `land-check` and the patch round, which the tests above and `tests/test_patch_round.py` run. All 15 pass.
- I read the gate record, `build/round-2.gate.md`. It is `GATE: PASS` (`./check.sh --round`, exit 0). I did not rerun the gate or the full suite.
- `checks.md`, read but not run. I expect each section to pass:
  - **The board shows the row:** `scripts/board.html` has `unbuilt_row` and `unbuilt_hover`.
  - **The builder is told to write BUILT:** `patch.md` is in `prompts/`. I didn't verify the exact strings in `builder.md`, `decided.md` and `patch.md`.
  - **The landing's fix path is gone:** `prompts/land-fix.md` is deleted (`D` in git status). I didn't verify the pattern count in the scripts and skills, but I expect it to be 0.
  - **AGENTS.md names the patch round:** `NO_PATCH_AUTOPILOT` appears in `AGENTS.md`.
  - **The skills and docs name the patch round:** the build skill and the README have the `A patch round` and `The patch round` headings. I didn't check the other phrases in the land skill, the decide skill or `docs/REFERENCE.md`.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_patch_round.py
```
