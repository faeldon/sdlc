DECISION: READY

**Why:** The change does what the intent asks. A `cd <own checkout> && <rest>` citation counts as run when `<rest>` matches a recorded call whole and the call started at home, whatever `cd` the call makes later. The code, docs and behaviour reviews are all PASS, with no Critical or Required findings. The refusals the intent keeps (a part match, a call after a move with no reset line, a `cd` elsewhere) still hold, and the old 305, 322 and 337 tests pass unchanged. I read the reviews and `notes.md` and ran nothing myself.

**Open items:**
- None. There are only two minor NITs:
  - `evidence.py:596`: `_expected_run` runs once per started call (code reviewer).
  - `evidence.py:538`: `_home_calls()` is now a one-line wrapper (docs reviewer).

**Decisions to confirm:** None. There is no `decisions.md` in the change folder, so there are no open defaults or blocking decisions.

**For the person at ship:**
- Look first at `plugins/factory/scripts/evidence.py`, at `_home_walk()` and `_home_run()`, and at the new tests beside `test_a_cd_home_after_a_trip_elsewhere` in `tests/test_evidence_record.py`.
- The change also edits `tests/test_factory_loop.py` and `tests/test_modules.py`. The first narrows `"later" not in prompt`, because the worktree's own name ends in `-moves-later`. The second adds the two new names to `EVIDENCE_NAMES`.
- No published interface is touched.

- IMPACT: patch — a behaviour or builder check that cites a leading `cd` home before a call that moved later is now read as run, where it used to stop the run. Nothing else changes for anyone.

- UNDONE: Tests that assert a short word is absent from a builder prompt can fail on the worktree's own name, because the prompt carries the script's path (`check_line()`). In round 1, `test_rework_hands_the_builder_its_cheap_nits` matched `later` in `…-moves-later`. Other `not in prompt` assertions could be swept for the same fragility. → seed: Sweep `not in prompt` test assertions for worktree-name fragility. Any later change whose slug contains the asserted word would fail the gate, so it is kept as a seed and not a nit.
