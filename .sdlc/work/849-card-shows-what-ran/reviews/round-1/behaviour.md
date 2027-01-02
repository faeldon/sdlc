VERDICT: PASS

## Notes

I read both `checks.md` sections and did not run them.

- **`## The card names no command the person doesn't run`**: I expect it to pass. `grep -n 'takes each'` over `scripts/board.html` and `scripts/board.py` finds nothing. The section's patterns are `grep -c … | grep -qx 0`, so zero matches exit 0.
- **`## REFERENCE.md says what the card draws`**: I expect it to pass.
  - `docs/REFERENCE.md` holds `✗ gate` 3 times, `then P<k>` once and `landing <dur>` once.
  - Its only "takes each" hits are lines 1861, 2224 and 3034. None is the `train --run takes each step` phrase. Line 2224 is the closest, and it reads "takes each step itself".
  - The section uses `grep -z` across line breaks, and I only counted single lines. So this one rests on my reading, not a run.
- I did not run `./check.sh` or the full suite. The gate record `build/round-1.gate.md` shows `GATE: PASS`, `Scope: round`, exit 0.

## Evidence

The spec's path is the board card. I ran the tests that draw it, with `SDLC_CPUS=2`.

- **`tests/test_board.py` plus `tests/test_board_browser.py`, `-k` selected:** the selection covered rounds, patch, landing, foot, notes, unattended, drawer, fits, amber and ask_record. The result was 238 passed and 35 skipped, and nothing failed. The skips come from the `-k` selection, not from a missing browser.
- **`SDLC_BROWSER=required pytest tests/test_board_browser.py`:** 26 passed, 0 skipped, with Chromium present. That includes R13's fit test at 1101 px and 390 px, and the amber test with its new texts.
- **Code check:** `scripts/board.html` has the `✗ gate` hover, which says the gate ran on the stack and not this change alone. It also adds `, then P<k>` for an answered gate, and `landing <dur>` from `c.land_clock` in the foot. The foot's cost title adds that it includes the landing's agent sessions.

I did not open a live board or take a look at the real card, which the spec leaves to the person.
