VERDICT: PASS

No doc is false after this diff, and the diff adds nothing a reader needs that the docs don't already say.

The only doc the change edits is `docs/REFERENCE.md` (the board paragraph, about lines 795–805). It now says what the code does:
- A card's own problems fold under the card, and its `needs you:` line counts them as `fix its 2 problems`.
- A stopped-early run shows one reason in full as a line that is not red, and counts more than one (`stopped early, for the approver: 2 reasons`).
- Those reasons fold under the card.

A grep of `README.md`, `AGENTS.md` and `docs/*.md` for "stopped early", "won't read" and "stuck)" found no other line describing red flags for these cases. The board paragraph in `AGENTS.md` says nothing about them, so nothing there became false.

## Notes
- NIT: docs/REFERENCE.md:797: the sentence now reads "Its problems, a stopped landing's, and a card's own (…) fold under the card". It is long and nested but still readable. {docs S low}
- Done well: the doc edit matches the HTML. The `fix its N problems` wording, the "not in red" rule and the count-then-fold behaviour all agree with `board.html`.
- Read: `intent.md`, the full diff, and the REFERENCE board paragraph. Grepped README, AGENTS, CONTRIBUTING and REFERENCE for related claims. I did not read `spec.md` or `plan.md`; this is a Tier 1 change, which has only an `intent.md`.
