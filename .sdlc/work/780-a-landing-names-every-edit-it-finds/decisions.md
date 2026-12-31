# Decisions

- [x] D1 (builder round 1, default): Name the unmade edit under the existing `unreviewed` signal kind rather than adding a new kind? Going ahead with `unreviewed` unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `unreviewed` — no review read it, so autopilot weighs it the same; no new kind for `SIGNAL_KINDS`, its test or the risk weights
  - OPTION: a new `unmade` kind — autopilot could weigh it apart; needs a weight, the every-kind fixture and docs
  - WHY: no review has read the edit, and it never lands unless it is removed, so it needs no weight of its own
- [x] D2 (builder round 1, default): When a patch round's records won't read, say the unmade-edit "unread" line only if `no snapshot of its last review` isn't already shown? Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: only when not already shown — one signal for one cause
  - OPTION: always — two lines for the same unreadable round
  - WHY: the batch already isn't clear for that round, and `land` still refuses
- [x] D3 (builder round 1, finding): A train round's own tracked edits, left uncommitted by a put-back (634), sit in the next round's opening tree, so no later round counts them as its own. The landing now names them before the yes, where before they were refused after it. Either way the person has to remove them, or carry them in a round that changes those files. Whether a later round should take them in is its own change; it's in `notes.md`. → decided: seen at landing
- [x] D4 (builder round 1, finding): An edit made after a patch round opened still counts as that round's, because `_patch_item()` diffs against the worktree as it stands now. It is named as `changed since its last review` and lands on a yes that saw it. This change doesn't affect that; it's also in `notes.md`. → decided: seen at landing
