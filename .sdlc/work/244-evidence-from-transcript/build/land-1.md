FIX: MADE

`redacted_calls()` now redacts each call's `why` the same way as its command and output; I edited only `factory.py` and the test.
- **`factory.py`:** a `why` that is present is passed through `_redacted()`; a `None` one stays `None`. This matters because `why` is what the record prints as `Exit: none (<why>)`, and a refusal can quote the command it blocked, secret included.
- **Test:** `test_no_secret_reaches_the_record` in `tests/test_evidence_record.py` gained a call with no exit whose `why` quotes a `Bearer` token and a GitHub token. It checks both are gone from the redacted call and from the record text it renders. It also checks the rest of the message is kept, the call it was given is unchanged, and a `None` `why` stays `None`. The test failed before the fix and passes after it.

I ran no git command and didn't rerun the full suite.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_no_secret_reaches_the_record 2>&1 | tail -1
1 failed in 0.24s
exit: 0
(red before the fix, as intended; the exit is `tail`'s)

$ uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_evidence_record.py 2>&1 | tail -1; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py --output-format concise 2>&1 | grep -v warning; uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -1; echo "exit: $?"
2 files left unchanged
All checks passed!
21 passed in 2.78s
exit: 0
