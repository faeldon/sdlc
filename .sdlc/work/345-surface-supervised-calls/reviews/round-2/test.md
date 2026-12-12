VERDICT: PASS

## Notes

**Kept change from round 1: done.** `test_an_idle_window_is_passed_over_in_the_retire_walk` now has the third repo, with the idle window newest, and asserts `"sdlc.py:mark-spec" in names and windows == 4`. From reading `_retire()`, adding `IDLE_CALLER_WHY` to `never` would drop `mark-spec` from `runs` when the current window is idle, so that assertion would fail. I did not run that mutation.

**The other rework.** The `docs/REFERENCE.md` edit still quotes every why, and `test_the_reference_quotes_every_surface_why` passes.

**Round 1 nits, both still true:**
- NIT: tests/test_surface.py:497: no test covers the spec's edge of a command run by both `batch.md` and a `SKILL.md`, which should still be measured through the `inside` site {tests S low}
- NIT: tests/test_surface.py:549: R6's test has only one idle reader; one idle reader plus one outside-only reader would pin that the idle why wins over `UNSEEN_READ_WHY` {tests S low}

**Gate.** `build/round-2.gate.md` reads `GATE: PASS`, `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. The 80 lines of output it keeps are all plugin validation, so it shows no test count and no failure.

**Checks.** The change has no `checks.md`.

**Test run.** I ran this in the foreground and got `2 passed`:

`uv run --group dev pytest -q "tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk" "tests/test_surface.py::test_the_reference_quotes_every_surface_why" 2>&1 | tail -8`
