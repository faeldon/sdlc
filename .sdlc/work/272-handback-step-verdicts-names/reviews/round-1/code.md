VERDICT: PASS

The change is correct and complete against the plan. `loop_state()` now returns `handback` while a decision is in and the change is still at `stage: build`, and `done` once the change is at `stage: test`. I did not re-run the gate or any test myself. I read the round-1 gate record, `build/round-1.gate.md`, and it shows PASS. The diff and the new tests also read correctly.

## Notes
- The new tests cover each reader:
  - `test_a_decision_at_stage_build_is_handed_back_before_done` checks `handback` at `stage: build` and `done` after `cmd_stage`, and that `intent.md` is left at `stage: build`.
  - `test_a_handback_is_finished_as_done_is` checks that autopilot runs `stage test` and lands the change.
  - The board and skill tests cover the other two readers.
- Autopilot's "named twice" guard now exempts `handback`, so a handback that is run and re-read doesn't hold the change.
- I found no other reader of `next: done` that was left out.
- The README row, the `STEPS` entry and the skill's `handback` bullet are all in place. The old "3. Hand it back." item was removed, so the move can't be skipped.
- NIT: plugins/factory/README.md:757: the edited line runs well past the file's wrap width {style S low}
