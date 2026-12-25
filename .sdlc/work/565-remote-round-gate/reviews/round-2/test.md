VERDICT: PASS

The kept security change was made. `attempt()` in `tests/remote_gate.py:331-335` now asks `gh api repos/<mirror> --jq .private`. It raises `Fallback` unless the answer is `true`, and it does this before `scratch_commit()`, so nothing is committed or pushed first.

The new test, `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed`, runs three cases: public (`false`), unknown (empty answer) and unreadable (`gh` exits 1). I ran it with `-k private` and all 3 passed. For each case it asserts three things:
- The run exits 75 and says "not a private repo".
- Neither the hook mirror nor `origin` receives a push.
- No `workflow run` was dispatched.

`docs/CONTRIBUTING.md:199-202` now says the mirror must be private and that the gate refuses one that isn't, or one it can't read.

I did not run the whole suite. The gate record `build/round-2.gate.md` reads `GATE: PASS` (attempt 1, `./check.sh --round`, 425.1 seconds).

## Notes
- Round 1's nit, that the signal, poll and budget tests use stand-ins and a faked clock, still stands. A real round-trip against a live mirror stays with the person's Verification steps.
- `- NIT: tests/test_remote_gate.py: the signal, poll and budget tests rely on stand-ins and a faked clock, which is right for these boundaries; a real round-trip against a live mirror stays with the person's Verification steps {tests S low}`
- There is no `checks.md` in this change, so I had no acceptance checks to read.
- Command I ran: `SDLC_CPUS=2 uv run --group dev pytest tests/test_remote_gate.py -q -n 2 -k private`, which gave 3 passed.
