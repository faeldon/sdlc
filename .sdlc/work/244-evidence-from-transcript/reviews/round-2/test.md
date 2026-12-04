VERDICT: PASS

The security finding from round 1 is fixed. `SECRET_SHAPES` and `_redacted()` now redact credentials, and `redacted_calls()` runs them before `evidence_run_text()` and `_placeholders()` in the record write path. The shapes cover PEM private key blocks, `NAME=value` and `"name": "value"` secrets, `Authorization:` lines, bearer tokens, GitHub, Anthropic and OpenAI keys, AWS key ids and Slack tokens.

`test_no_secret_reaches_the_record` checks this directly. Every secret shape is absent from the record, a PEM block cut off by the output's end is covered, and the non-secret lines survive. A citation still matches the call it names, and the input calls are left unmodified.

## Notes
- Tests run: `uv run --group dev pytest tests/test_evidence_record.py -q -n0` gave 21 passed. The gate's record, `build/round-2.gate.md`, is green.
- Checks in `checks.md`: none.
- Round 1 nit on `tests/test_evidence_record.py:293` (the `holds()` call): the rework made it. `holds()` is now called in the R10 test with builder, behaviour and `code` review text.
- NIT: tests/test_evidence_record.py:34: R1's test covers the behaviour land-mend and both mends, but not the resolver's land-mend path if it also fills `${problems}`. A one-line assertion would pin it. {tests S low}
- NIT: tests/test_evidence_record.py:121: the R2 test never asserts that the fixture holds a sub-agent call, so dropping the `parent_tool_use_id` filter could still pass if that entry were removed. Add an assertion on the fixture's `parent_tool_use_id` count. {tests S low}
