# Decisions

- [x] D1 (builder round 1, default): An agent park meets a step chosen as a `stop` and is left in place, neither applied nor called stale. Going ahead with that unless told otherwise. → settled by the approver: R8 calls an agent park stale only in front of a step that starts no session, and a `mend` stop starts one, so leaving the park in place at a stop is what the spec says.
  - OPTION: leave it at a stop — a mend stop starts a session, so removing the park there could lose a live one
  - OPTION: call it stale at every stop — fewer leftover files; could drop a park in front of a mend
  - WHY: R8 calls a park stale only in front of a step that starts no session, and a `mend` stop starts one
- [x] D2 (builder round 1, default): R12's case "a 75 with no line" is a session whose only call exits 75 with no room line, which is never unrun, so it gets no reason and no mark. Going ahead with that unless told otherwise. → settled by the approver: R12 gives the outside mark only when every refused call carries the outside line, and a bare 75 with no room line is never unrun; the round 2 `tests/test_unrun.py` cases pin this.
  - OPTION: a bare-75 session alone — matches today's rule that a 75 without the line is the command's own exit
  - OPTION: outside plus a bare 75 with an `UNRUN:` reply — that would be marked, since every refused call says outside
  - WHY: R12 says only the all-outside case gets the mark, and the second reading would give it to another case
- [x] D3 (builder round 2, default): Keep naming the culprit on a stale reading, as R14 and R15 say: muted on the board, and in `status` the heading above it gives the reading's age. Going ahead with that unless told otherwise. → settled by the approver: R14 and R15 say the culprit shows "fresh or stale", and the board mutes it and `status` dates it; the ux, ui, test and code reviewers all accepted this in round 2.
  - OPTION: keep it, marked as old — what the spec asks; the person still sees who held the memory last, with its age beside it
  - OPTION: drop it past `MACHINE_STALE_SECONDS` — the board never names a process from an old reading, but it would need R14 and R15 changed
  - WHY: R15 explicitly says "fresh or stale", and the ux reviewer's worry is covered by showing the age and muting the line
- [x] D4 (behaviour round 2, finding): The kept ux change said `culpritLine` and `culprit_line()` should return null when the reading is stale. The rework didn't do that. The board's culprit now sits on its own wrapping line (`.m-culprit`, `white-space: normal`), which settles the overflow point. A stale culprit stays visible, muted and italic, beside `mem stale · <age> ago`. `status` also still prints it, dated by the `· <age> ago` on its Machine line. I read this as the point answered another way, so it isn't raised again. If you want it hidden once stale, the `culprit` and `culpritSpan` lines in `machineLine` (`scripts/board.html`) and `culprit_line()` in `scripts/sdlc.py` are where to do it. → decided: seen
- [x] D5 (approver round 2, look): scripts/board.html `machineLine` and scripts/sdlc.py `culprit_line()` — whether a stale reading should still name a process or hide it. R14 and R15 as written allow showing it, and hiding it needs a spec change. → decided: accepted as built
  - RISK: low: a process name is shown muted beside its age rather than hidden.
