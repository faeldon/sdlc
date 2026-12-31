VERDICT: PASS

Both README changes kept from last round are done:
- **Busy-lock sentence:** "A busy file no process holds stops nothing." now follows "...and a later tick carries on." at line 2035.
- **Cancel text:** the cancel paragraph at lines ~2182-2190 is rewrapped. No line the diff adds to the README runs past about 102 characters, and the wider lines (2046 and 2047) are not among the added lines. The paragraph also says that a loop that reads the cancel within `CANCEL_WAIT` leaves the run cancelled (`CANCEL_DONE`), and that "nothing cancelled" is only said of a run that ended for another reason.

I did not raise the four settled code points again.

## Notes
- The reworked path is the README only, so I read no test beyond confirming that `CANCEL_DONE` is asserted. `tests/test_autopilot.py:5441` checks the `said` field against `ap.CANCEL_DONE`, so the README's claim has a test.
- The gate record `build/round-3.gate.md` is green (`./check.sh --round --remote`, `Scope: round`, exit 0). Its output section only says the output went to the session that ran the check, so I can't quote a test count from it. I ran no tests.
