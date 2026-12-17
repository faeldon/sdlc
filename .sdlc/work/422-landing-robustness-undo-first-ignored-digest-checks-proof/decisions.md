# Decisions

- [x] D1 (builder round 1, default): When a far-behind change had no landing commit before its move (the usual case: fast-forwarded with its work uncommitted), an ejection or stop puts it back at its landing commit on the base it was moved to, and `--stop` shows the move's undo as `moved_undo`; only a change whose commit before the move was its own landing commit goes back to that commit. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep the change at its landing commit and show the move's undo — no work is put at risk; the branch stays on the newer base
  - OPTION: always reset to the commit from before the move — matches the intent's wording, but a `reset --keep` back to the old commit would take the landing commit's work out of the tree
  - WHY: before its move, such a change had no commit holding its work, so the reset the intent describes would drop that work from the tree
