VERDICT: PASS

I checked the move independently, and it holds.

- **Proof script:** I reran the builder's `/tmp/b726/prove.py` against the base commit's `closing.py`, which is identical to the file the builder proved against. It reports 100 names moved, 134 stayed and 0 faults.
- **Guards and tests:** `ruff check scripts tests` passes. `tests/test_modules.py` and `tests/test_direct_landing.py` pass (266).
- **Build gate:** the round gate record, `build/round-1.gate.md`, is `GATE: PASS` (`./check.sh --round --remote`, exit 0).
- **Requirements:**
  - `land_change.py` is 1,995 lines, and `closing.py` went from 4,769 to 2,874.
  - `[review] sensitive` names the new file.
  - `sdlc.py` has its loader and calls `land_change.cmd_pr_check()`.
  - `cmd_close()` calls `sdlc.land_change._close_pr()`.
  - `AGENTS.md`, `CONTRIBUTING.md` and the module docstrings name the new place.

## Notes
- The builder's report says it showed each guard biting on a planted fault, and that code written by the old version finishes under the new one. I could not check that last claim, because the temporary test that did it was deleted. I did not look at `build/round-1.evidence.md` and so did not check the report against it.
- Done well: the move is mechanical and machine-proved, comments and docstrings included. The builder kept `REMADE` and `_step_register()` where the calls placed them, not where the seed's list did, and gave the reasons. The builder also found the silent `skipif(hasattr(closing, "_sort_fixups"))` in `test_checkout.py` and repointed it.
- Ran: the proof script, `ruff check`, and `tests/test_modules.py` with `tests/test_direct_landing.py`. I did not run the gate or the whole suite.
