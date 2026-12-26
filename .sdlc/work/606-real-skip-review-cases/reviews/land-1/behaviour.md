VERDICT: PASS

No failures. The new test cases use the real builder wording, and they pass.

## Notes
- `checks.md`: the change has none, so there is nothing to read.
- The spec names no end-to-end command, because this change only adds test cases. The closest path is the change's own tests, which I ran.
- The gate's own record is `build/round-1.gate.md`, with `land-1.gate.md` beside it. I didn't rerun the gate or the full suite.
- The `git log` search found 3 commits. One is 586's close, one is a commit that mentions the tag in a message, and one is this change's own. 586 is the only real skip line, as the intent says.

## Evidence
- I compared the new test inputs with the real reports in history.
  - 586's skip line in `d048a465^:.sdlc/work/586-register-and-gate-wording/build/round-1.md`, line 23, is byte-identical to the test string, with its backticks and closing stop.
  - 590's prose line in `75335430:.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md`, line 90, matches the test string too.
- I ran `uv run --group dev pytest tests/test_run_records.py -q -k "skip or real"`. All 9 tests passed.
  - The two new parametrized cases are `586-skip-line` and `590-prose-mention`.
  - 586's line reads as `("behaviour", <its reason>)` with no problem.
  - 590's prose mention reads as no skip and no problem.
- The diff moves the old invented `behaviour:` case out of the first test, since 586's real line now covers that shape. It keeps the backtick, `UX`, `none` and fenced edge cases. This matches the intent's rule to drop an invented case only when a real one tests the same shape.
