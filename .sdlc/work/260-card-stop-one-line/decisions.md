# Decisions

- [x] D1 (builder round 1, default): A stopped card's one red line is the existing `needs you: stopped: <way>` from `needs_of()`, with the way-on sentence (`rerun /sdlc-factory:build NNN, …`) left on its `next:` line, rather than a second red line repeating it. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: keep the `needs you:` line as the one red line — one red line, the same words `status` prints; the rerun command is on `next:`, not on the red line
  - OPTION: replace that line's text on the board with `stopped.next` — the command sits in red, but the board and `status` then word the need differently
  - WHY: the intent asks for one red line, and `needs_of()` is the single rule both the board and `status` read
- [x] D2 (builder round 1, default): Open question 1: the fold is enough, with no link to `runs/stopped.md` on the card, since the drawer already lists that file. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: fold only — no second clickable thing on the card
  - OPTION: add a link — one click to the record, but a second interactive control beside the card's button
  - WHY: the fold shows every problem word for word, and the record is one click away in the drawer
- [x] D3 (builder round 1, default): Open question 2: a park stays neutral until its deadline; past it, `needs_of()` already makes it a red `parked past its deadline` need. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: as now — red only once the person can act
  - OPTION: red as the deadline nears — earlier warning, but red for something not yet the person's
  - WHY: the intent keeps red for what sits under Needs you
