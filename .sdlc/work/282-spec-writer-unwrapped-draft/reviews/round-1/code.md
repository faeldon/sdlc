VERDICT: PASS

The change meets the intent. The brief's *What you return* now tells the spec-writer to return plain text and never to wrap the spec or the questions in a code fence. It also allows "an optional preamble line" before the opening `---`. `split_draft()` and `_wrapped_end()` are untouched, as the constraints require. The gate record `build/round-1.gate.md` shows PASS.

## Notes
- The new test, `test_the_spec_writer_is_told_not_to_wrap_its_draft`, checks the brief's text only. That is the pin the intent asked for. It collapses whitespace first, so reflowing the lines won't break it.
- The wording "an optional preamble line" matches what `split_draft()` already accepts as the preamble.
- I did not run any test myself; I relied on the gate record.
