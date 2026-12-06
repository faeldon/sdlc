VERDICT: PASS

I made no changes. I read only the two screenshots, `intent.md` and `scripts/board.html`. I did not open `board.py`, the tests, the docs or the gate record.

## Notes

- **Screenshots.** At 1280 and at 390 the header shows a labelled "4 open seeds" button, and it wraps cleanly on the phone. The Designing card for seed 2026-11-20-1 is dashed, has a "seed" badge, and says "the spec-writer is running · 3s so far". That is distinct from the change cards, and it matches the intent's Outcome.
- **Not seen in a screenshot.** I judged these from `board.html` alone, because the screenshots show only the closed view and the card.
  - The open register view reads correctly in the code: its title is "The register", and the recommended seed is marked with "next:" in text and with `aria-current`.
  - The empty case says "no open seeds". An unreadable register shows "register: can't read", and the view shows the reason.
  - The drawer's file list and Raw button are hidden for the register view and shown again for a change (lines 859 and 862). Focus goes to the close button on open and returns to the header button on close.
- **Smaller findings:**
  - A seed card is a non-interactive div, so there is no keyboard stop on it. That fits, since it opens nothing.
  - The seed card's "no spec draft yet" state is clear.
  - Where "waiting" seeds sit in the view is ambiguous, because `h5` "waiting" has no explanation. A hint such as "waiting on an After: seed" would help. This is minor and not required.
- **Done well.** The recommended seed is marked in text as well as colour, the count button is a real button with `aria-haspopup`, and every state has plain-language wording.
