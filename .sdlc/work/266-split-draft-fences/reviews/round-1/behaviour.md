VERDICT: PASS

The change does what its intent says. A draft wrapped whole in a fence, the shape the notes trace for both 240 and 246, now splits into the draft and its questions. I didn't run the pre-fix code to confirm the new tests fail without the fix.

The notes name the cause: `split_draft()` didn't see the wrapper open. The fix is `_wrapped_end()`. When the preamble's last line opens a fence, the draft ends at the first closing line followed by a bare `---` or the end of the reply. A `bash` block inside the draft therefore can't end it early.

The new tests cover the 240 shape, the 246 shape with a nested `bash` block, a wrapper with no questions after it, and a wrapper that never closes.

I ran the 11 `split_draft` tests and all pass. The gate record reads `GATE: PASS` (`./check.sh`, exit 0).

## Notes
- The spec names no end-to-end command beyond `split_draft()`. I ran the closest path, the tests that build replies in each recorded shape.
- There is no `checks.md` in the change folder, so there is nothing to read or expect.
- The pre-fix comparison wasn't run. I extracted the old `factory.py` to a scratch folder but didn't run it.
- The raw session transcripts aren't in the tree, so I didn't re-run the real 240 and 246 replies. The notes report 301/34 lines for 240 and 239/9 for 246.

## Evidence
$ cat .sdlc/work/266-split-draft-fences/build/round-1.gate.md
$ uv run --group dev pytest tests/test_factory_agent.py -q -k split_draft
