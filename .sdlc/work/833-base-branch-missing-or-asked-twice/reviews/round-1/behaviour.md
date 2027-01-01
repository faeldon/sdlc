VERDICT: PASS

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`). I didn't run the gate again.
- I did not run the preflight git-process-count test or the board rename test. I read them in the diff (`tests/test_preflight.py`, `tests/test_board.py`), and the green gate covers them.
- The `retro --json` grep for the workaround counts printed nothing, so I did not see the "null with its reason" line. The only evidence for it is the round's tests (`tests/test_retro.py`), which passed in the gate. `retro --report` printed no `workaround` or `null` line either.

## Evidence
I built a scratch repo on branch `feature`. It had one commit, no `main`, no `origin/HEAD`, and no `.sdlc/` config.

I ran `sdlc.py retro`, `retro --report` and `retro --insights` against it, with the code from `be3896a14` and with this worktree's code.
- **Before the change:** all three exited 1 with `TypeError: expected str, bytes or os.PathLike object, not NoneType`. This is the crash the intent describes.
- **With the change:** all three exited 0.

I also ran the base-related tests in `tests/test_retro.py` with `-k base`. All 15 passed.
