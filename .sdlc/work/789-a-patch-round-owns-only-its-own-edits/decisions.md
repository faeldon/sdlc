# Decisions

- [x] D1 (builder round 1, default): Take in a stopped round's edits only when the stop comes after every round already amended into the commit? Going ahead with that. → settled by the approver: Round 2 removed the take-in floor this default described, after round 1's code review (C1) showed it broke an amend's rerun. A take-in is now held to paths still uncommitted (`notes.md` Build, `build/round-2.md`). The build doesn't rest on the assumption any more, and the spec's R6 covers what replaced it.
  - OPTION: only after the newest amended round — an earlier stop's edits were either amended in already or refused at that amend; a clean path is never listed in a later `.amended`
  - OPTION: every stopped round before the later round — closer to R6 word for word; a later `.amended` can list a path that is already committed and unchanged
  - WHY: the narrower rule never takes in less than the wider one in any case that can still land, and keeps `.amended` to what is staged
  - REASON: spec
  - SHOWN AT LANDING
