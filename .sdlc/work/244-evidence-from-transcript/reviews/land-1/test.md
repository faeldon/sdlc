VERDICT: PASS

The fix has a test that fails without it. `redacted_calls()` now runs a call's `why` through `_redacted()` when there is one, and leaves a `None` `why` as `None`.

## Notes
- **Test coverage:** `test_no_secret_reaches_the_record` gained a refused call with no exit, whose `why` quotes a `Bearer` token and a GitHub token. It checks both are gone from the redacted call and from the rendered record text. It also checks that the start of the message ("Blocked: curl -H") is kept and that the original call is unchanged. A call with no `why` stays `None`. The builder reports the test failed before the fix; I didn't revert the change to confirm that.
- **Gate record:** there is no `build/land-1.gate.md` in the change folder. The gate record this round relies on is `round-2.gate.md`, so I did not check the whole-suite count against a landing-round record. I did not run the whole suite.
- **Checks:** this change has no `checks.md`, so there are no acceptance checks to review.
- **Command run:** `uv run --group dev pytest -q tests/test_evidence_record.py::test_no_secret_reaches_the_record`, which gave 1 passed. The builder's run of the whole `tests/test_evidence_record.py` file gave 21 passed.
