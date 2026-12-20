VERDICT: PASS

The change does what the intent's Outcome says. A `Before the slow gate:` line answered `done` or `not needed` (any case, version dropped) is no longer in `unbuilt_answers()` or in core's `unbuilt()`. An answer in the person's own words still counts as changed.

## Notes
- **Gate:** the build's gate record, `build/round-1.gate.md`, is `GATE: PASS` (`./check.sh --round`, exit 0). I did not rerun it.
- **Tests I ran:** four tests passed. They cover the new case in both copies and `tests/test_modules.py`'s pin. The pin checks that `unbuilt()` and `unbuilt_answers()` agree on the same fixture, and that `BEFORE_BUILD_TEXT` and `BEFORE_BUILD_ANSWERS` match between the two files.
- **Code read:** `slow_gate_settled()` in `factory.py` skips the line only when its kind is `blocking`, its text starts with `BEFORE_BUILD_TEXT`, and its answer is exactly `done` or `not needed`. `before_build_raises()` now builds its options from the same `BEFORE_BUILD_OPTIONS` tuple, so the words aren't written twice. Core's copy has the same condition.
- **Not run:** `ask --answered` and `start --for build` on a live run. I relied on the fixture-based tests, which read the same functions.
- **checks.md:** none exists for this Tier 1 change, so there was nothing to read or run.

## Evidence
```
$ cd .sdlc/work/483-slow-gate-step-done-is-not-unbuilt && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; head -30 build/round-1.gate.md; git log --oneline -3; git diff --stat HEAD~1 | tail -15
$ cd <path-to-clone>/.claude/worktrees/483-slow-gate-step-done-is-not-unbuilt && git diff HEAD~1 -- plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/483-slow-gate-step-done-is-not-unbuilt && uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does tests/test_factory_decisions.py -k "slow_gate or unbuilt" 2>&1 | tail -15
```
