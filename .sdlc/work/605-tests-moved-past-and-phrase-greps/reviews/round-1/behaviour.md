VERDICT: PASS

The warning does what the intent says, and the change adds no `checks.md` of its own.

## Notes
- The change has no `checks.md`, so there was nothing to read or predict.
- The gate record `build/round-1.gate.md` shows PASS on both attempts. I did not rerun the gate.
- The intent's Approach describes the warning as covering a grep against a `.md` path. The built version also covers `git grep` and a pipe fed the file by an earlier stage. That is wider than described but fits the intent, and a false positive only shows a line.
- The builder's report asks for a decision on one warning line per check, with both shapes joined. I raise no objection. The intent asks for one warning per check, and `landing.py` is a sensitive path.
- FINDING: the new warning is a landing risk signal, like the `merge-base` one. A factory change with a phrase-grep check no longer lands on the auto-approval path.
- I did not review the ten test rewrites file by file. Their evidence is the gate and the builder's mutation checks.

## Evidence
I called `_greps_a_phrase` from `scripts/sdlc.py` directly on six sample commands:
- `grep -q 'a b' docs/x.md` → warns.
- `tr -s '[:space:]' ' ' < docs/x.md | grep -qF 'a b'` → no warning.
- `grep -q word docs/x.md` (one word) → no warning.
- `grep -q 'a b' src/x.py` (not a `.md` file) → no warning.
- `! grep -q 'a b' f.md` (negated) → warns.
- `cat f.md | grep -F 'a b'` → warns.

All six match the Outcome's description of the warning.

I also ran `tests/test_acceptance.py` and `tests/test_land.py` by name. The result was 404 passed. That includes the new phrase-grep and both-shapes tests, and the in-process helper test.
