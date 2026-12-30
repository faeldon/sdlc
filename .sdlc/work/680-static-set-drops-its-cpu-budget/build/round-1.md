The CPU budget is gone from the static set's test, and the rest of that test stays. The changes are uncommitted. The renamed test passes, as does an acceptance check that the removal stays removed. I didn't run the full gate.

**What changed**
- **`tests/test_static_gate.py`:** the old test `test_the_set_passes_within_its_budget` is now `test_the_set_s_run_passes_and_holds_exactly_the_set`. It no longer reads `os.times()` or asserts `cpu < BUDGET_S`. It still runs `pytest --static` in a process of its own and asserts that the run passes and that exactly `len(STATIC)` tests passed. Both docstrings now say that `offenders()` is what keeps the set static and small.
- **`tests/static_gate.py`:** `BUDGET_S` and its comment are removed, and the docstring's last sentence is reworded the same way.
- **Unchanged:** `offenders()`, `missing()`, `STATIC`, their tests, `check.sh` and everything in `scripts/`.
- **`checks.md`:** one acceptance check, which fails if `BUDGET_S`, `os.times` or the old test name comes back, or if the renamed test disappears. It was red before the edits and green after. A removal like this is something only a revert could undo, so it gets a check rather than a test in the suite.

**Proving the tests can fail**
- **The removal:** the `checks.md` check covers it.
- **The kept test:** I made `static_gate.keep()` drop the first id it keeps. The renamed test failed on its count assertion (7 passed against 8). I put the line back with Edit and it passed again.

**Docs:** searching outside the register and this change's folder for `BUDGET_S` or the old test name finds nothing. Searching for `670 R16`, `CPU seconds`, `CPU time` and `os.times` finds the budget's wording only in the two files changed here.

The register entry 2026-12-30-10 is in the intent's `fixes:` line, so I didn't touch `inbox.md`. I wrote the round's report to `build/round-1.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff only removes a timing assertion and a constant from the tests' own harness and rewords two docstrings; no plugin behaviour, script or skill changes.

## Evidence

- `sdlc.py accept 680` before the edits: `"passed": false`. After the edits: `"passed": true`.
- `pytest -q tests/test_static_gate.py::test_the_set_s_run_passes_and_holds_exactly_the_set` with `keep()` broken: 1 failed, an AssertionError at line 80.
- `pytest -q tests/test_static_gate.py tests/test_round_gate.py`: 79 passed.
- `ruff check` and `ruff format --check` on the two files: clean.
- The last `git grep` for `BUDGET_S` and the old test name: no matches.
