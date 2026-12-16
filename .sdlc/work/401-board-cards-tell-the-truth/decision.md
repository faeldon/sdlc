DECISION: READY

**Why:** All three outcomes are built, and each has a test that would fail without it. These are the idle train loop, the upgraded run's next step and the undecodable cost byte. The round-1 reviews (code, behaviour, ui, ux, docs) are all `VERDICT: PASS`, and the gate record is `GATE: PASS`. The one departure from the Approach is reading the cost file as bytes rather than with `errors="replace"`. The builder explains it, and the behaviour reviewer found it meets the Outcome.

**Open items:** None. The docs reviewer's NIT is a bare `While` line in `docs/REFERENCE.md:1033`. It is cosmetic and not in `notes.md`.

**Decisions to confirm:** None. The change has no `decisions.md`, so there are no open defaults or blocking decisions.

**For the person at ship:**
- Look first at `scripts/sdlc.py`: `train_run_held()` and `needs_of()`'s new `loop_idle` branch. Then look at `scripts/board.py`: `_mark_loops()` and `next_action()`.
- A train card that is mid-step with no loop holding the lock now sits under Needs you. This includes the short gap between `train --begin` and `train --run`, which the intent accepted.
- `TRAIN_RUN_LOCK` moved to `factory_records.py`, and the pin test now reads it there. `landing.py` is untouched.
- The round-1 reviews found no published interface touched beyond the board and `status` wording. The intent's *Contracts* section names the board's read-only rule, `column()`, and the pinned copies, and the build keeps all three.
- The work is uncommitted in the worktree.

- IMPACT: patch — the board and `/sdlc:status` now show a stopped landing loop, an upgraded run's next step and a cost file with a bad byte correctly. Nothing a holder of the previous release must do changes.

**Undone items:** `notes.md` does not exist and the builder's report says nothing is left in it, so there are no unticked items to dispose of.
