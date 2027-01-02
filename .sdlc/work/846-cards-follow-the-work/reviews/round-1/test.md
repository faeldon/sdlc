VERDICT: PASS

Every requirement has a test that fails without it, and the gate is green.

- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, with `Scope: round` and exit 0. I didn't rerun the suite or run any named test myself. The result rests on that record and on reading the test diffs.

**Coverage, by requirement**
- **R1, R2:** `tests/test_land.py` checks the count recorded after round 2, the `0` with no round, and that a `checks` step carries no `PATCH-ROUNDS` line. It also checks that both readers return `patched`, and that a record with no line reads `patched: None` with the same `after` and `problems`.
- **R3:** `tests/test_patch_lifecycle.py` has a `land_fix()` row per state, with a separate cell for a landing in flight. An assertion fails if the in-flight cell is missing.
- **R4–R8:** `tests/land_fix_cells.py` builds each R6 cell as a real change in its own worktree. `tests/test_board.py` and `tests/test_status.py` check the same cells. They cover the second stop after a done round, the in-flight case (round running and round done), and the fixed card never saying "fix it".
- **R10–R13:**
  - `tests/test_factory_seed.py` covers a retired lead, a lone lead's command, a seed an open change takes, and the `_other_folders()` old rule against the new `drafts` rule.
  - The folder survives until `--discard` removes it.
  - `tests/test_board.py` covers the board reading with a failing register.
- **R14:** `tests/test_land_checks.py` stubs `_base_factory` to raise and asserts the attempt is recorded with the shape redacted.
- **R9:** the two `checks.md` sections match across whitespace, with no single-line phrase grep. `build/round-1.evidence.md` Call 5 shows `sdlc.py checks` run with no warnings, both sections exiting 0, and the same phrases failing against the base files. So they can fail without the change. I didn't run them myself.

## Notes
- **Decision D4:** the builder found that `factory.py` no longer has its own `read_land_step()`, so the pin covers the new field through the one shared reader. I accept that.
- **`tests/land_fix_cells.py`:** it is a helper module, not a test module, and it loads no script, so it can't collect zero tests.
- **Nits:** none.
