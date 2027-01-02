# Decisions

- [x] R1 (person, revise): yes, send it back: a change whose landing is under way stays under Landing, even while the train patches it, with a test for it. (What they were shown: a change in the middle of a healthy train reads `put_back` true with a patch round running or done and not yet amended, so R3 and R5 as drafted would move it to Building, then to Ready saying to land it. `land_fix()` answers nothing while `run_records.landing()` says a landing is in flight, for the board and for `status`'s ready list alike, and R6's table gains that case.)
- [x] D1 (builder round 1, default): For a put-back change with a landing in flight, `status` keeps today's `→ /sdlc-factory:land NNN` line under Landing. The `status` test checks its section, and the board test checks that its next step isn't the bare landing command. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: keep today's line — no wording change beyond the spec; the line still reads like a step to run while the train has it
  - OPTION: give `status` the board's "the factory is landing it, at <step>: wait for it" wording — matches the card; `status` would have to read the landing track, and it changes words the spec doesn't name
  - WHY: R6 says this cell is Landing "as today", and R7 names no other line
- [x] D2 (builder round 1, default): The `fixed` row has no icon. Going ahead unless told otherwise. → settled by the approver: The spec's R8 names exactly one new state, `fixed`, with a words-only row. `board.html`'s icon set has no label that says "fixed", and the reviewers (ui, ux) passed round 2 with it as built. Nothing is mislabelled, and no scope, policy or cost is decided.
  - OPTION: no icon — nothing mislabelled, like the "Ready · ship it" row; one fewer cue at a glance
  - OPTION: reuse `check`, whose spoken label is "approved" — a visual cue; screen readers hear the wrong word
  - WHY: the page gives each icon one fixed label, and none says "fixed"
  - SHOWN AT LANDING
- [x] D3 (builder round 1, default): A seed folder `open-seed` has opened (its `opened` marker written) keeps today's rule in `_other_folders()`, even with `drafts` given. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: keep today's rule for an opened folder — a group caught between its marker and its change still refuses; one more branch
  - OPTION: apply the `drafts` rule to every folder — simpler; `drafts` leaves opened folders out, so one would stand in nobody's way
  - WHY: an opened folder is no draft, so `drafts` says nothing about it
- [x] D4 (builder round 1, finding): R2 speaks of two copies of `read_land_step()`, but `factory.py` has none of its own any more: it, `landing.py` and `train.py` all call `run_records.read_land_step()`. The existing pin (`test_the_board_fixture_lands_as_the_factory_writes`) round-trips `land_step_text()` through that one reader, so it covers the new field. → decided: seen at landing
