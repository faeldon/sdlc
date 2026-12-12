VERDICT: PASS

I reviewed the diff and the round-1 gate record. I did not run any tests myself, and I did not run the gate.

- **`EVIDENCE` import:** The shared `factory_helpers.EVIDENCE` is byte-identical to the deleted local copy, so no assertion in `test_decision_alternatives.py` changes.
- **`_rows()` fix:** `row.get("record", "")` keeps a `closes` row and still drops evidence records. The new `test_rows_keeps_a_closes_row` uses the factory's own writer, `factory._closes_line`. It would have raised `KeyError` before the fix, so it can fail.
- **Docs pass:** `("Docs review", "docs")` is added to the parametrize list. `PASS_LINES["docs"]` exists in `scripts/sdlc.py`, so the case runs against the real reader.
- **Scope:** Only files under `tests/` changed, and no script or plugin file is touched.

## Notes
- Done well: the new ledger test is built from the factory's real writer, not a hand-typed row. The acceptance check in `checks.md` covers "no local copy", which a test can't.
- The gate record is `build/round-1.gate.md`, with Scope: round and Exit: 0. I read it and did not rerun it.
