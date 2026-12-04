VERDICT: PASS

The fix does what the person asked. `redacted_calls()` now passes each call's `why` through `_redacted()`, and a missing or `None` `why` stays `None`. The test case covers it.

## Notes
- **End-to-end path:** the landing fix is only `redacted_calls()` and its test, so I ran the evidence-record test file. All 21 tests pass, including `test_no_secret_reaches_the_record`, which the builder says failed before the fix.
- **Minor behaviour:** a call that had no `why` key now gains `"why": None` in the redacted copy. That is harmless.
- **Gate:** I did not rerun it. The round-2 gate record ends with "Validation passed".
- **`checks.md`:** the change folder has no `checks.md`, so there was nothing to read.
- **Not run:** I did not run the whole suite and did not review the rest of the 68-file diff line by line. This round's change is only the `why` redaction.

## Evidence
$ grep -n "def redacted_calls" -A12 plugins/factory/scripts/factory.py
```
1940:def redacted_calls(calls: list[dict]) -> list[dict]:
...
1948:            "why": _redacted(call["why"]) if call.get("why") else call.get("why"),
```
exit: 0

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -2; echo "exit: $?"
```
21 passed in 16.17s
```
exit: 0

$ ls .sdlc/work/244-evidence-from-transcript; tail -5 .sdlc/work/244-evidence-from-transcript/build/round-2.gate.md
```
(no checks.md in the listing; gate record ends "✔ Validation passed")
```
exit: 0
