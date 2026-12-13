# Decisions

- [x] D1 (builder round 1, default): Leave the hand gate (`_hand_slot()`) without a hold or a cause, as the spec's Design says. The strip's slot count leaves its slots out, and its wait reads `cause unknown`. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: leave it — no new copies in core; the strip undercounts while a hand gate runs
  - OPTION: give it a hold and a cause — the strip counts every slot; adds two pinned copies to `sdlc.py`
  - WHY: the spec's Design leaves `_hand_slot()` as it is
- [x] D2 (builder round 1, default): Close writes `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory` on every split from now on, as 0 when the branch has no rows. Older `Close` lines have no such fields, and the retro shares each new cause over the lines that carry it. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: always write them — a change that never waited counts as 0 in the shares, not as unknown
  - OPTION: write them only when the rows file exists — a no-wait change and an older change look alike, which biases the shares upward
  - WHY: "Close writes all of them or none"; it also keeps the shares honest
- [x] D3 (builder round 1, default): The machine park's line keeps `; ` before `retry`, not the spec's `, `, so `status` still splits it into two lines. Going ahead unless told otherwise. → settled by the approver: `status` splits every park line at `; ` (`scripts/sdlc.py:12166`), so R9's literal `, retry` would break that two-line layout. `plan.md` explains the departure, and the words naming the machine and the cause are unchanged.
  - OPTION: `; ` — status prints it as it does any park
  - OPTION: `, ` — matches the spec's wording exactly; `status` prints it as one line plus an empty one
  - WHY: `status` splits every park line at `; `
