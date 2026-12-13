VERDICT: PASS

## Notes

**What I read**
- **Screenshots:** round 2's `index-1280x800.png` and `index-390x844.png`.
- **Change docs:** `intent.md`, `spec.md`, `decisions.md` and my round-1 review.
- **Code:** the wait lines in `scripts/board.html` and the wait loop in `machine_slots()` in `factory.py`. I searched `board.py`, `docs/REFERENCE.md` and the tests. I didn't read the reworked part of `landing.py`.

**Kept changes from last round**
- **Docs:** all three are made. `docs/REFERENCE.md` now says "as fields" for both splits, lists `runs/machine-waits.jsonl`, describes `machine` and names the machine waits in the *Speed* sentence.
- **Close wiring:** `test_close_splits_the_machines_waits_from_the_branch` now exists. Its assertions expect non-zero pool and memory fields, and its docstring says `idle_slot` is 0.
- **Other tests:** tests for a second wait, a switch of cause and opening no slot lock are there by name. I didn't read their bodies.

**States I couldn't see**

Neither screenshot has a waiting step, a slot hold or a gate parked on the machine, so I judged these from the code, as in round 1.
- **Waiting card:** one line gives the place, kind of step, time waited and cause, in words rather than colour.
- **Idle machine:** the strip is hidden, so no blank region is left.
- **Missing data:** the page says "no memory reading yet" or "cause unknown".
- **Phone width:** the new lines are plain wrapping text. The person's look in the spec's Verification is still the only check of how they sit on screen.

**Smaller findings** (none needs a change)
1. `scripts/board.html:750`: the memory reading shows a raw UTC stamp while the header clock is local. An age such as "3m ago" would show at once whether it is stale.
2. `scripts/board.html:760`: with no slot in use and nothing waiting, the last memory reading is hidden along with the strip.
3. `scripts/board.py:180`: a change with several waiting steps, such as parallel reviewers, shows only the first on its card.
4. `scripts/board.html:228`: the strip is still labelled only "Gate queue", though it now also shows slot use.

**Done well:** the card and the gate-queue strip share one set of cause words ("slots full", "memory pressure", "cause unknown"), so a wait reads the same in both places.
