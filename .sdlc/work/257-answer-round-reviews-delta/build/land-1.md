`tests/test_evidence_record.py` is resolved: I kept both sides, and the file's 28 tests pass.

**`tests/test_evidence_record.py`**
- **From 254 and the changes before 257 (the HEAD side):** I kept the section on expected non-zero exits for `!`-led citations (255), with `test_a_negated_citation_expects_a_non_zero_exit` and `test_a_negated_citation_of_a_part`.
- **From 257:** I kept `test_an_answer_record_is_a_vouched_record`, which checks that a round's answered record is vouched by the ledger.
- **How I combined them:** the two sets of tests were added at the same spot but don't overlap. I removed the conflict markers and left two blank lines between the last HEAD test and the 257 test.

I didn't run the full suite or the gate. Nothing was left out of either side, and I noticed nothing else to flag.

## Evidence

$ grep -c -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_evidence_record.py
$ uv run --group dev pytest -q tests/test_evidence_record.py
