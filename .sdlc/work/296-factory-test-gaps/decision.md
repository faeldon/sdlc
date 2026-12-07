DECISION: READY

**Why**

All five gaps named in the intent have a test, only four files under `tests/` changed, and round 1's code, docs and behaviour reviews all pass. The behaviour reviewer broke each guarded rule in a scratch copy and saw the matching test fail. The gate's second attempt passed after the first failed on a duplicate test helper name, which the builder renamed.

**Open items**

None. No reviewer raised a CHANGE. The one code nit (`_failed()` could reuse `_train_entry()`) is recorded as `minor` in `findings.md`.

**Decisions to confirm**

None. The change has no `decisions.md`, so there are no blocking lines or open defaults. It also has no `notes.md`, so there are no undone items.

**For the person at ship**

- Look first at `test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry` in `tests/test_train.py`. It marks the change ejected by editing the train's state by hand, because the real commands can't reach that path. `plan.md` slice 5 explains why, and `test_an_ejected_change_stays_ejected_after_resolve_continue` covers the real `train --eject` path.
- `test_a_handback_step_fills_the_track` in `tests/test_board.py` no longer writes `decision.md`, so only the step record fills the track.
- The intent says `depends_on: [293]`, so check that 293 has landed first.
- The change touches no published interface.

**Release impact**

- IMPACT: none — only tests changed, so nothing anyone receives behaves differently.
