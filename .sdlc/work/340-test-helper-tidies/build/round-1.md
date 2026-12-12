All three test fixes are in, and the three files pass together: 71 tests. I didn't run `./check.sh`; the gate runs it on this build. Nothing is committed, and no file outside `tests/` changed apart from the new `checks.md` in the change folder. There's no `plan.md`: it's Tier 1 and only three small edits.

**What changed:**
1. **`tests/test_findings.py`:** `test_the_note_says_whether_each_pass_ran` now also runs for `("Docs review", "docs")`, and passes. The docs pass's note line reads the same way as the other four, so there was nothing to raise as a seed.
2. **`tests/test_records_ledger.py`:** `_rows()` now uses `row.get("record", "")`, so a `closes` row is kept and only evidence records are dropped. I added `test_rows_keeps_a_closes_row`, which writes one evidence row and one `closes` row (using `factory._closes_line`, the factory's own writer) and checks that only the `closes` row comes back. Before the fix it failed with `KeyError: 'record'`, as the intent predicted.
3. **`tests/test_decision_alternatives.py`:** it now imports `EVIDENCE` from `factory_helpers` and its own copy is gone.

**Tests run:** the new ledger test and the five-case findings test first (1 failed as expected, 5 passed). After the fixes, all three files: 71 passed. `ruff check` and `ruff format --check` on the three files are clean.

**Acceptance check:** the new `checks.md` has one check, confirming the decision-alternatives file imports `EVIDENCE` and has no copy of its own. A test can't catch that, because a copy would have the same value. I ran it and it passed.

`notes.md`: nothing left.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py
$ uv run --group dev ruff check tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py && uv run --group dev ruff format --check tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py
$ grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py
