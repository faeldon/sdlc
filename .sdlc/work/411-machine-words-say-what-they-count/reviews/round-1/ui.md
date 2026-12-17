VERDICT: PASS

The change is text-only, in `scripts/board.html`. It uses the same `h()` builders, the existing `.meta` and `.queue-strip` classes, and `textContent` nodes. It adds no new CSS, colours or sizes.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Neither shows a machine band, a gate-queue strip or a `machine-wait` line. I couldn't check the new wording, such as "N of M slots in use" or "(N slots)", in the images.
- **Layout at the phone width:** the strip lines are long (a kind, a weight, a level, dependents, a wait and a cause). The 390px shot doesn't show them, so I can't confirm they wrap. `.needs` uses `overflow-wrap: anywhere`. If `.queue-strip` and `.machine-wait` don't wrap the same way, a long line could overflow at 390px. A later change could check this with a fixture that fills the band.
- **Done well:** the cause words are one `CAUSE_WORDS` map that matches `status`'s wording. The plain-words change therefore stays consistent between the board and the terminal, and the styling system is untouched.
