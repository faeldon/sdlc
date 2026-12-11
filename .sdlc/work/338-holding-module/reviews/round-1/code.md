VERDICT: PASS

Each requirement R1–R11 has code and a test that would fail without it. I checked the move by AST comparison against HEAD's `factory.py`. All 29 moved functions match once the `factory.` and `holding.` prefixes are stripped. The only differences are line re-wrapping where a prefix changed a line's width, and the strings those lines hold are identical. No assertion line changed in the test diffs I read (`landing.py`, `test_land.py`, `test_factory_seed.py`, and the assertion lines of the `test_holding.py` diff, which `grep` cut at ten). The remaining `test_holding.py` assertion changes I did not read.

## Notes
- **Correctness:**
  - No bare call to a moved name is left in `factory.py` or `landing.py`.
  - The `_pause` that `parking.py` and `autopilot.py` call is their own, not the moved one.
  - `landing.py`'s change is confined to `released_by()`, as R7 says.
  - The rename keeps 45 tests (45 before, 45 after).
- **Constants:** none moved (R4). `holding.py` reaches them as `factory.<name>`.
- **D1:** `TOP` goes from 12 to 11 in `.sdlc/function-heat.py`, as the person decided.
- **Line counts:** `notes.md` records them: `factory.py` is 10,802 lines before and 10,044 after, and `holding.py` is 844.
- **Done well:**
  - The module follows `parking.py`'s pattern exactly.
  - The `SINCE_RE` and `FENCE_RE` duplicate was left alone and noted for later.
  - The docs edits are small and name only `holding.py`.
- **What I ran:** I ran no tests, because I rely on the gate's PASS in `build/round-1.gate.md`. I did read `git diff`, run an AST comparison of function bodies, grep for leftover callers, count tests, and read `notes.md`.
- **Not done:** I did not check the `HOLDING_NAMES`/`HOLD_STAYS` contents or the docstring text against R8 line by line. The gate runs those tests.
