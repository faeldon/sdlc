VERDICT: PASS

No CHANGE needed. The new card wording and the gone-seed lines both work for the person, and I found nothing that leaves them stuck or misled.

## Notes

**What I read:**
- The intent, the spec, `decisions.md`, and both screenshots (1280 and 390 wide).
- `board.html`: `actionRow`, `seedCard`, `goneLine`, `YOURS_ICONS`.
- The `yours()` and `YOURS_WHY` parts of `board.py`.

**What I couldn't see:**
- The screenshots show only the stock fixture, with no `Fixed in patch round…` row and no gone-seed line. I judged both from the code.
- I didn't read the gate record.

**The task:**
- **Fixed card.** A change whose patch round is done now reads `Fixed in patch round <k> · land it` under Ready. It no longer says `fix it, then land again`, and the next step names `/sdlc-factory:land NNN`.
- **Stopped round.** A round that stopped reads `patch round <k> stopped: <why>` under Needs you. The person can see what to do in both cases.

**The states:**
- **Gone seeds.** Each one gets its own line, `<id> left the register` or `<id> taken by <change>`. The text is set with `textContent`, so it's safe and is plain text for a screen reader.
- **Missing lead.** When the lead has gone, `seedCard` falls back to the draft's name for the number, so the card's heading is never blank.
- **Register unreadable.** Every draft card stays, as the spec asks.

**The words:**
- "left the register" and "taken by" match how the register and changes are named elsewhere.
- The `fixed` row has the same structure as the other rows. It has no icon (D2), so there's no mislabelled icon for a screen reader.
- The hover sentence in `YOURS_WHY` says only the landing is left.

**Smaller findings:**
- The `.gone` lines use the muted colour at 12px. That is readable, but it is the lowest-contrast text on the card.
- D1–D3 are open defaults of the builder's. I found nothing in them that changes the person's path. I didn't supersede any.

**What the change does well:** A landing in flight stays under Landing, and a stop with no order stays under Needs you. The card therefore never claims "land it" while the factory is already landing it.
