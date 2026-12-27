# Decisions

- [x] D1 (builder round 1, default): Should `moved_undo` appear on every `train --eject`, not only the new checks fault? Going ahead with every eject, unless told otherwise. → settled by the approver: Spec R7 asks for one `_moved_undo()` helper shared by `train --stop` and `train --eject`, with the eject's JSON carrying `moved_undo` by the same rule `--stop` uses. The build does that for every eject. It only affects what the eject prints, and the person already approved the spec (Design, "The `moved_undo` rule in `_train_stop()` becomes a helper…").
  - OPTION: every eject — it's exactly the `--stop` rule R7 asks for. A gate-faulted change `--begin` brought up now also shows the undo that `--stop` would have shown.
  - OPTION: only the checks fault — a narrower change to the output, but the two put-back paths would answer differently for the same change.
  - WHY: R7 asks for a single helper shared by `--stop` and `--eject` with the same rule, and that rule only offers the undo when it is safe.
  - REASON: spec
