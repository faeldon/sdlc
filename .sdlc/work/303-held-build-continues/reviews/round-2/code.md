VERDICT: PASS

## Notes

All the changes kept last round were made, and so was the `timeout: 7200000` nit.

- **Mixed wait:** the approving `hold` now records `SEEN:`, and a mixed wait releases once the holding change closes. A change opened after the hold is recorded still blocks.
- **`hold --wait`:** it now returns `released: null` when the change's folder is gone.
- **Tests and skill:** the eight test gaps are filled, and both UX lines are in the build skill.

- NIT: plugins/factory/scripts/factory.py:5726: `SEEN:` is read from `waits_on()` when `hold` runs, not when the question was asked. A same-code change that appears while the dialog is open is recorded as seen and never blocks the release, although the question couldn't have named it as the train's to absorb. Record only waits whose `hold` is false {robustness S med}
- NIT: plugins/factory/scripts/factory.py:2280: once a dropped change is also closed, its worktree is gone and `dep_states()` reads `unknown`, so `why` says "names no open or closed change" rather than "was dropped, not landed". It still stops {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5700: `HELD:` takes every `depends_on:` id, including a dropped or unknown one that `start` only warned about at the yes. `release_state()` then refuses that hold for good {robustness S low}
- NIT: scripts/sdlc.py:5937: with nothing left open, `held_step()` says the run starts "with no question" even when a wait was dropped or the base config changed, where the build will in fact ask. R9 words it this way {docs S low}

**D4 is still open and not built.** The approving answer is still offered when the checkout's run fields differ from the base branch's, and no builder report has a `- BUILT: D4` line. I haven't raised it as a change because it is the person's to answer. Confirming D4 as worded would send the change back for another build.

**Done well:** the new wait tests use a pause stand-in that fails after three calls, so a wait that never returns fails the test instead of hanging it. A failure in `released_by()` can't fail a close that has already landed.

**Ran:** `pytest tests/test_factory.py -k "mixed_wait or hold_wait or run_fields_are or past_where_it_stands or approving_hold_records or hold_refuses or waits_out_a_hold"` (26 passed). I didn't run the gate; its round 2 record shows attempt 2 PASS. The new `SEEN:` nit comes from reading the code, and I wrote no test to reproduce it.
