DECISION: READY

**Why:** All three outcomes in `intent.md` are built, and the reviewers' round 1 account shows them tested. The code, docs and behaviour reviewers all returned `VERDICT: PASS`, and the round gate record is green. The change touches only `tests/`, as the intent's constraints require. No `notes.md` or `decisions.md` exists, so no open default or blocking decision is left. I judged this from the files alone and ran no tests.

**Open items:** None.

**Decisions to confirm:** None.

**For the person at ship:**
- Look first at `tests/test_records_ledger.py`. It has the `_rows()` change to `row.get("record", "")` and the new `test_rows_keeps_a_closes_row`, which uses the factory's own `_closes_line` writer.
- Then look at the one-line `EVIDENCE` import in `tests/test_decision_alternatives.py`. The shared `factory_helpers.EVIDENCE` is byte-identical to the deleted local copy.
- Then look at the new `("Docs review", "docs")` case in `tests/test_findings.py`.
- No published interface is touched.

- IMPACT: none — tests only, and nothing anyone receives changes.

**Undone items:** `notes.md` doesn't exist, and the builder reported nothing left, so there are no unticked items to dispose of.
