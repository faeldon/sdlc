VERDICT: PASS

The fix is correct. In `redacted_calls()` (`factory.py:1940`), `why` now goes through `_redacted()` when it is present, and a `None` or empty one is left as it was.

`test_no_secret_reaches_the_record` covers it. The test:
- gives a call with no exit a `why` that quotes a Bearer token and a GitHub token;
- checks both secrets are gone from the redacted call and the rest of the message is kept;
- checks the input call is unchanged and that a `None` `why` stays `None`.

I read the code and the test and ran nothing myself. The builder's report says the test failed before the fix and the full file passes.

## Notes
- `why` is read with `call.get("why")`, while `command` and `output` use `call[...]`. That is harmless and tolerant of a call with no `why` key.
- The fix is small and stays in scope. It reuses `_redacted()` rather than adding a second redactor.
- I did not run the gate. Its record is the script's.
