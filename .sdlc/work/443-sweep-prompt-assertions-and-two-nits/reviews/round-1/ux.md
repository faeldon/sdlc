VERDICT: PASS

This change adds no screen, control or flow. It tightens tests, corrects the quotes in `MACHINE.md`, and moves the `mode` derivation into one helper. The only user-facing surface it touches is the board, and there it swaps the `mode` derivation for a call to the shared helper, `sdlc.run_mode(folder)` (`scripts/board.py:468`).

## Notes
- **Read:** `intent.md`, both board screenshots (1280x800 and 390x844), and the `mode` uses in `scripts/board.py`. I didn't read the diffs of the other changed paths, the gate record, `decisions.md` or `plugins/factory/MACHINE.md`.
- **Wide board:** every column renders and the cards read normally. The empty Stalled column says "nothing waiting here". The "next:" lines and badges are consistent with each other.
- **Phone width:** the cards stack in one column, led by a "Needs you" section, and nothing is cut off. Each card gives a clear next action, such as "rerun /sdlc-factory:build 006, or /sdlc:ship 006". The "3 problems" disclosure is a collapsible control.
- **Not checked:** I couldn't see whether a stalled card still looks right now that `mode` comes from the shared helper. The screenshots show an empty Stalled column. The intent's constraint that `status`'s non-JSON output stays the same for changes it reads correctly is for the other reviewers and the tests to verify.
- **Done well:** moving `mode` into one helper means `status --stalled`, `status` and the board's Stalled column stop disagreeing about which changes are stalled. That is a fix the person using them will notice.
