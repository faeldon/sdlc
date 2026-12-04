VERDICT: PASS

The new test passes with the fix and fails with it reverted. I restored the tree afterwards.

## Notes
- **Coverage:** The intent has two outcomes, with no `R<n>` and no spec.
  - A rerun after a failed commit keeps the "Changed since its last review" paths and `unreviewed=<n>`. The test checks the paths in the commit body and `landed == {"by": "person", "unreviewed": 1}`.
  - An already-landed change still reads nothing. The test ends on `_unreviewed_at_test(...) == []`.
- **Edge cases:** The test uses `ship` stamping `shipped` and the hook then refusing, so the failure comes from a real failed commit. It also checks `land_check` shows the signal at `shipped`.
- **Gate:** The gate record `build/round-1.gate.md` shows validation passing. I didn't read its test count, only that it passed.
- **Test run:** `uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q` gave 1 passed with the fix, and 1 failed with the fix reverted.
- **`checks.md`:** The change has none, so there is nothing to judge there.
- NIT: tests/test_land.py:3079: the test reads a private function (`_unreviewed_at_test`) for its final assertion. The commit-body assertions already cover the landed case, but this one stays cheap {tests S low}
