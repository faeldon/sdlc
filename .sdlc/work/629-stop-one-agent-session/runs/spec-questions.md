
Open questions resolved:
- **How the stop reaches the session:** through a request file that `factory.py agent` checks while its session runs, keyed by the busy lock's token. It isn't a signal, and no child pid is written. This follows `train --cancel`'s `TRAIN_CANCEL`. It is the only one of the three options that never reads a pid from a file and behaves the same on Windows.
- **Does a stopped step count against `factory.max_runs` and the round limits:** No. `max_runs()` (`factory.py`) is a bound shown before the yes and is never enforced. Rounds are counted from filed replies (`newest_round()`, `read_rounds()`), and a stopped session files none.
- **Should `sweep` and the board offer the stop:** No, the command alone. The board writes nothing and starts nothing, and `sweep` is read-only. Both already show the resulting stop through `runs/stopped.md`.

Left for you:
- **Resume or start fresh after a stop.** The spec keeps each task's existing rule: `build` starts fresh, and `rework`/`fix`/`decided`/`mend` resume the builder's newest session, which is the stopped one. Always starting fresh after a stop would drop the context of a builder that went wrong, but it would also lose what it had learned, and it needs a new rule in `cmd_agent()`'s `resumed`. Your call. Until you decide, a `tell` direction before the rerun is the way to steer it.
- **Landing and patch sessions.** The spec refuses to stop them (R8), because `land-verdicts`, `patch-verdicts` and the train would need their own reading of the record. Including them would widen the change into `landing.py` and `train.py`, which are `[review] sensitive`. Leaving them out means a runaway resolver or landing reviewer still waits for `train --cancel` or the timeout.
- **`STOP_GRACE` of 10 s and `STOP_WAIT` of 30 s** are my choices. A shorter grace ends a session faster, but gives `claude` less time to end its own tools and write a `result` (which is the cost).
- **Unverified:** whether `claude -p` writes a `result` event on `SIGINT`. That decides whether a stopped session's row carries a cost or only tokens (R3). Only the paid check in Verification can show it.

Nits: the prompt offered none and the intent names none, so the spec takes none in. There were no design notes for this change.
