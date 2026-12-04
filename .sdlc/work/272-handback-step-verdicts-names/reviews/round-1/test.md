Those are the train's own steps, not `verdicts`. Fine.

VERDICT: PASS

## Notes
- Requirement-to-test map (Tier 1 outcomes):
  - Outcome 1: `tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done` reads `handback` at `stage: build`. It checks that `verdicts` leaves `stage: build` in `intent.md`. After `cmd_stage(..., "test")` it reads `done`. This test fails without the `elif decision and stage == "build"` branch.
  - Outcome 2: `test_the_build_skill_handles_every_step_verdicts_names` in `tests/test_skills.py` needs a `handback` bullet. A new assertion requires `stage <NNN> test` under it and rejects the old "3. **Hand it back.**" line. The `stop` split in `test_what_runs_the_change_shows_its_evidence_and_never_runs_checks` now anchors on `## Step 4`, and that anchor exists.
  - Readers: `tests/test_autopilot.py::test_a_handback_is_finished_as_done_is` asserts that a `handback` reading runs `stage ... test` and lands the change. `tests/test_board.py::test_a_handback_step_fills_the_track` asserts the track is all done.
  - `STEPS` and the README table: `tests/test_factory_park.py` holds them together. The README has the `handback` row.
- Gate record `build/round-1.gate.md`: `GATE: PASS` (`./check.sh`, exit 0, attempt 1).
- I ran the three new named tests (loop, board, autopilot) in the foreground: 3 passed. I did not run the `test_skills.py` tests or the rest of the suite.
- The board test passes `"handback"` as the step record, but its assertion depends on `decision.md` being present. A decision already makes every step done on the board, so it could pass without the `step in ("handback", "done")` change in `board.py`. This is a weak spot but not a requirement gap. The record-only case, with no decision file, isn't pinned.
- No `checks.md` in this change, and I saw no need for one.
- NIT: tests/test_board.py:885: `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted. Drop the decision file so only the step record drives the result. {tests S med}
- NIT: plugins/factory/README.md:756: the reflowed line is now over the file's wrap width. {docs S low}
