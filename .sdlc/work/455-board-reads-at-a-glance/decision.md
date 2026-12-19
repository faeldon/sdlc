DECISION: READY

**Why:** All seven round-1 reviews (code, test, docs, security, behaviour, ui, ux) say `VERDICT: PASS`, and the round gate passed. The spec's requirements R1–R31 have named tests or `checks.md` sections. The person's direction R1 is built as R32, which D3 added, and its node test covers all three kinds of row. Neither of the builder's two person-only checks stands in for a test the repo could run: comparing the board with the design canvas, and ship's UI passes.

**Open items:** None. The reviewers' two nits are minor and don't stop a later run:
- code: a `created`-based wait for a change created today reads `0d`.
- docs: the `FEATURES.md` Landing wording wasn't checked against `column()`.
- test: spec.md has two items numbered 31.

**Decisions to confirm:**
- D1 is the one open default. D2 is an unticked finding, not a default, and D3 is ticked as decided.
- SETTLED: D1: R19 asks `land_rounds` only for the rounds' verdicts and adds no card problems (`spec.md`). The landing already reports its own stop, and the build rounds' problems are unchanged (round-1 build report).
- D2 is a spec Verification slip, not a build defect. `status --json` has no `themes`, and the builder checked `startable` against `next_up()`'s own themes instead (2 of 4). Whoever runs that step should know.

**For the person at ship:**
- **Check by eye:** `scripts/board.html` against the design canvas "Board redesign from the review", in light and dark, with a run in flight, a held change and an open register. Also run `sdlc:ui` and `sdlc:ux`.
- **Look at `scripts/closing.py` and `scripts/sdlc.py`:** `opened_at()` moved from `closing.py` into `sdlc.py`. `closing.py` is a sensitive path, so the deep review applies. The `checks.md` section *opened_at lives beside OPENED_FORMAT* checks the move.
- **Look at the Waiting on others rows:** the wording in `waitingRows()` is your own, as R32.
- **Published interfaces:** `status --json` gains `next_up.startable`, which is an addition only. The approved spec's Contracts touched names it, so it is no look.

- IMPACT: minor — someone holding the previous release can newly read `next_up.startable` in `status --json`. The board header, cards and register drawer read differently, with no action needed.

- UNDONE: The page's `dur()` has no unit above hours, so a long wait reads `751h 12m` where `age()` would say `31d`. A Waiting on others row counting from a hold or an `opened:` stamp can be days old: it could read through `age()` past a day, the way the `created:` case already does. Left as it is: `dur()` is shared with the gate queue and the cards, and changing it is beyond what R7 asks. → nit: scripts/board.html: dur() has no unit above hours, so long waits read 751h 12m {board S low}
