VERDICT: PASS

The spec names no end-to-end command, so I ran the closest path: the change's own pin test. The brief now says to return the spec and its questions as plain text, with only an optional preamble line before the opening `---`. `split_draft()` and `_wrapped_end()` are untouched. There is no `checks.md` for this change.

## Notes
- Gate record `build/round-1.gate.md` reads `GATE: PASS`. I did not rerun the gate.
- The change has no `checks.md`, so there are no acceptance checks to read.
- Not exercised: a live spec-writer run. It would be a paid model call, and the intent asks only for the brief's wording and a pin.

## Evidence
$ uv run --group dev pytest tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft -q -p no:xdist
