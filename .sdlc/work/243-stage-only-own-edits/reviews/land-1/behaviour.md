VERDICT: PASS

I ran the targeted tests for both fixes (`resolve --continue` and close's register edits), and they passed. The spec's end-to-end path is covered only by those tests. I did not run a manual rebase or close.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The gate record `build/land-1.gate.md` reads `GATE: PASS`.
- I ran 30 tests selected by keyword from `tests/test_register_lands.py` and `tests/test_sdlc.py`. They cover `resolve --continue` staging and refusing, and close's `_close_commit()` keeping other sessions' register edits out of the `Close` commit. All passed.
- I did not run the whole suite, since the gate record covers it.

## Evidence
$ cat .sdlc/work/243-stage-only-own-edits/build/land-1.gate.md | head -5
GATE: PASS

## Attempt 1

Verdict: PASS
exit: 0

$ uv run --group dev pytest -q -n 4 tests/test_register_lands.py tests/test_sdlc.py -k "resolve or register or close_commit or unrelated or own" 2>&1 | tail -8
..............................                                           [100%]
30 passed in 58.34s
exit: 0

(I also ran `git diff 870c2a8…HEAD --stat` and `tail` on the two gate records. Both exited 0. The diff stat lists `scripts/sdlc.py`, `scripts/closing.py`, `skills/ship/conflict.md`, `docs/REFERENCE.md` and the three test files.)
