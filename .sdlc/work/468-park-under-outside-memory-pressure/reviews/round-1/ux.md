VERDICT: CHANGES

- CHANGE: scripts/board.html:1409: the culprit text sits in the Machine headline, which is `nowrap` (line 188-189) and about 300px wide. `mem 2.1× · memory held by fseventsd, 8.1 GB; the factory's own steps hold 0.2 GB` is far wider than the strip, in the same row as "Machine". It will overflow or clip, on the 1280px layout as much as the 390px one, and that is the one place the person sees the cause. Put it on its own wrapping line under the headline, or allow the headline to wrap.
- CHANGE: scripts/board.html:1359: `culpritLine` doesn't check staleness. `machineLine` marks a reading older than `MACHINE_STALE_SECONDS` as `mem stale`, with no ratio. The culprit still prints beside it as if current, so the board could keep naming `fseventsd` long after the pressure ended. Return null when `stale`, matching the rest of the strip. In `sdlc.py`, `culprit_line()` (13867) has no age check either, so `status` has the same fault. Please check it.

## Notes
- **Read:** both screenshots, the intent, `park_line()`, `culprit_line()` and the board's `machineLine`/`culpritLine`. I did not read the spec, `decisions.md` or the gate record.
- **Screenshots:** they show the fixture board with no memory pressure: `mem –`, no parked card, no culprit. The culprit text, the outside-pressure parked card and the status output are therefore unseen. I judged them from code.
- **Parked card:** the card line reads "memory held outside the factory; retry …, deadline …". The need text is the generic "free what it waits on and rerun". That is acceptable, because the culprit appears in the Machine strip, but the card never names the process. A person looking only at the card has to find the strip to learn what to restart. Worth considering, but not blocking.
- **CSS:** `m-culprit` has no CSS rule, which is fine only once the wrapping fix above is in.
- **Done well:** the culprit wording is identical in `status` and on the board, and process names stay local. `park_line` also gives an outside-pressure park its own plain wording instead of a gate's "waited past the limit".
