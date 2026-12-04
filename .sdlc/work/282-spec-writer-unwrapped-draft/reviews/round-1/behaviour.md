VERDICT: PASS

The brief now tells the spec-writer to return the spec and its questions as plain text, with only an optional preamble line before the opening `---`. The new test passes. `split_draft()` and `_wrapped_end()` are untouched, as the intent requires.

## Notes
- The intent names no command to run end to end. The closest path is the brief's wording and the test that pins it, and both match the Outcome.
- `checks.md` does not exist for this Tier 1 change, so there are no acceptance checks to read.
- I did not run the full suite. The gate record `build/round-1.gate.md` shows `GATE: PASS`, exit 0, for build 5759811ed8d403b4.

## Evidence
$ git diff
$ uv run --group dev pytest tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft -q -p no:cacheprovider -n0
$ cat .sdlc/work/282-spec-writer-unwrapped-draft/build/round-1.gate.md
