
**Resolved from the code**

- **Which causes split `rest`?** `depends` and `handed`. `held` can't occur in the window, because holds stand only before a builder starts (`holding.py`). `behind` is already `train`, because every factory landing is a train, a train of one included. `away` can't be read reliably (see *Alternatives rejected*).
- **Is there a record of when the person was told?** No. `cmd_stage()` writes only `stage:` and `updated:` (a date). The handback (`stage <NNN> test`, autopilot's `finish` included) is when the change is first listed as ready. So the factory starts writing a mark there (R4). The end of the window, the first landing step, is already recorded (`land-times.jsonl`'s `since`).
- **Does the board show a ready card's wait?** No. `board.py` reads none of the split, so nothing there changes.
- **Nits:** the prompt offered none and the intent names none, so the Requirements section has no `Nits taken in:` line.
- **Design notes:** the prompt named none, so none were read.

**Left for you**

- **Whether `away` belongs in the figures.** I left it out as unreliable, not as out of scope. If you want the person's part split further ("chose not to" against "wasn't there"), that needs a presence record that can tell the person's sessions from the factory's. That would be its own change.
- **Splitting `handed` by who lands.** `handed` is the lander's wait: yours, or autopilot's during an autopilot run. The retrospective could split its share by `Sdlc-Landed` `by=` with no new record. I didn't add that because the intent doesn't ask for it.
- **"The rest" in the next retrospective will mix two meanings.** On older lines it includes what newer lines split off, as happened with `pool` and `memory` in 359. The per-cause `(of n)` counts are the only signal of this. A note in the report is possible, but it would be new surface.
- **Whether a failed read should also be recorded on the commit.** As drafted, a failure only goes into close's `errors` and drops the two fields. Matching `idle_split=failed`, it could also add a word to `Sdlc-Coverage`, which would be one more coverage word in the contract.
- **The report's labels**, "a change it depends on" and "handed back, no landing started", are your call.
