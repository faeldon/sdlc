The change is built and the full check passed. Nothing is committed.

**What it does:**
- **Patch-round and slow-build gates** now get their own figures in the retrospective, `patch` and `build`, next to `round` and `land`. Each has the same seconds, slot wait, per-machine split and comparison with the last window. They never count in the round or landing figures. The report prints a "Patch round gates" line and a "Slow build gates" line for each window.
- **Acceptance checks are timed.** Each check's line in `build/land-accept.md` now ends with its seconds (`- It runs: exit 0, passed, 0.7s`). The retrospective gets a new `accepts` figure: the checks' median seconds, the landing's `checks` step from `runs/land-times.jsonl` beside it (the `recheck` step is not counted), and the ten slowest checks by name and change. Lines written before this change have no seconds. They are counted as `untimed` and left out of every figure, never read as 0.
- **The board** now uses only round and landing records for its typical gate times. Without this, a patch or slow-build record made it crash with a `KeyError`.
- `docs/REFERENCE.md` and `plugins/factory/README.md` describe the new figures and the new line format.

The accept record is written in `factory.py`, not in `sdlc.py` as the Approach says. `sdlc.py accept` already returned each check's seconds; the factory was dropping them when it wrote the record. No reader parses the check lines today, so adding the seconds broke nothing.

**Tests added**
- `tests/test_retro.py::test_patch_and_slow_gates_have_figures_of_their_own`: patch and slow-build attempts reach their own figures in this window and the last, `round`, `land` and the red-gate count stay as they were, and the report prints both lines.
- `tests/test_retro.py::test_acceptance_checks_are_timed_by_name`: the seconds, the untimed count, the checks step, the slowest list and the report line.
- `tests/test_retro.py::test_an_accept_line_reads_back_its_seconds`: the record reader. Seconds are `None` on an old line, and indented output and `problem` lines are not read as checks.
- `tests/test_board.py::test_patch_and_slow_gates_stay_out_of_typical_gate_times`.
- `tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict` now checks that a real `accept` run writes each check's seconds and that they read back as `sdlc.py accept` gave them.

Three existing accept tests in `test_land.py` compare the record's exact text. A new helper, `_unclocked()`, strips the seconds before they compare, since the times vary from run to run.

**Proof each test can fail**
- I removed `patch` from `gate_kind()`'s kinds, and the patch-gates test failed because the patch seconds counted 0 attempts instead of 3.
- I made `gate_kind()` return None for `land-<n>.build.md`, and the same test failed because the `build` median was None instead of 900.
- I put back the board's old match (anything `gate_kind()` names), and the new board test failed with `KeyError: 'build'`. That crash is what the change prevents, so the failure is an error, not an assertion.
- I removed the line that adds the seconds in `_accept_attempt()`, and the `test_land` accept test failed on its line-format assertion.
- I made the reader give `0.0` for an old line, and both the reader test and the timed-by-name test failed (5 checks counted instead of 3).
- I let every landing step but `resolve` count as the checks step, and the timed-by-name test failed (`step` counted 3 instead of 2, with the 999-second recheck in it).
- I took the acceptance line out of the report, and the timed-by-name test failed on the report text.

Each break was put back with Edit, and all five tests ran green again.

**Runs**
- The new and changed tests: 5 passed.
- Retro tests matching pipeline or gate: 18 passed.
- Land tests matching accept or timeout: 21 passed.
- `tests/test_feature_map.py`: 15 passed.
- A broad run of eight whole test files on one core hit its time limit and was stopped, so it gave no result. The full `check` stands in for it.
- The full `factory.py check 619` was green on its last two runs, both remote and local parts. One run before them exited 1, and I didn't capture its output, so I don't know why.
- The remote gate warns that the gate mirror's Actions budget runs out around 2026-12-28, before the month resets.

**Not done**
- The intent's two open questions (timing ship's gate run by hand, and a separate figure for bisect attempts) were left alone, as it proposed.
- No `plan.md` and nothing added to `notes.md`.

- BUILT: none
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_patch_and_slow_gates_have_figures_of_their_own tests/test_retro.py::test_acceptance_checks_are_timed_by_name tests/test_retro.py::test_an_accept_line_reads_back_its_seconds tests/test_board.py::test_patch_and_slow_gates_stay_out_of_typical_gate_times tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict
$ uv run --group dev pytest -q tests/test_feature_map.py
$ uv run --group dev ruff check scripts plugins tests
$ git grep -n "\`round\` and \`land\`\|round_check\` the same\|gates\.window\|accept_stops" -- docs README.md plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 619
```
