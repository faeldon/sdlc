VERDICT: PASS

## Notes

**Read**
- Screenshots: `index-1280x800.png` and `index-390x844.png`.
- Change docs: `intent.md`, `spec.md` and `decisions.md`.
- Code: the new parts of `board.html`, `board.py`, `sdlc.py` (`gate_queue`, `machine_use`, `park_line`, `status`) and `factory.py` (`machine_slots`), plus the card test in `test_board_browser.py`.

**States I couldn't see**

The screenshot board has no waiting step, hold or parked-on-the-machine gate. Neither width shows the card's wait line, the band line or the new park wording, so I judged all three from the code.
- **Waiting card:** one line inside the card button with place, kind, time and cause, so it is part of the button's accessible name and doesn't rely on colour.
- **Idle machine:** the strip is hidden when nothing is held or waiting, leaving no blank region.
- **No reading:** the band says "no memory reading yet", and a ticket with no cause says "cause unknown".
- **Phone width:** the strip and card line are wrapping text. The spec's look in Verification is still the only check of how they sit on screen.
- **Hand gate:** it isn't counted in the band and shows "cause unknown". This is open default D1, so I haven't raised it again.

**Smaller findings**
1. `scripts/board.html:750`: the memory reading's time is a raw UTC stamp (`at 2026-12-13T19:58:00Z`), while the header clock is local. An age such as "3m ago" would show at a glance whether the reading is stale.
2. `scripts/board.py:180`: a change with several tickets, such as parallel reviewers, shows only the first. The card can say "waiting for the machine" while another of its steps is running.
3. `plugins/factory/scripts/factory.py:5366`: a ticket has no cause during the first quarter-second grace, so a poll can briefly show "cause unknown" for a step about to start. A step behind others in line also reads "slots full" when some slots are free; only its place number hints at why.
4. `scripts/sdlc.py:6764`: a machine park past its deadline still says "parked past its deadline: free memory" or "free gate slot". That is the host-park wording, next to the new "waited past the limit for the machine".
5. `scripts/board.html:228`: the strip is still labelled only "Gate queue", though it now also shows slot use when the queue is empty.

**Done well:** the card, the band and `status` use the same three cause phrases (slots full, memory pressure, cause unknown). A person can move between the terminal and the board without translating.
