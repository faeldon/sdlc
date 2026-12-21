# Decisions

- [x] D1 (builder round 1, default): Move all five of the ask record's patterns to `run_records.py`, not just the three R12 names? Going ahead with five unless told otherwise. → settled by the approver: Spec R12 says the ask record's patterns are defined once in `run_records.py`. `patch_ask_builds()` needs all five patterns to judge "won't read" as the factory's `read_patch_ask()` does. Moving all five matches R12 and the "one reader of a run's records" rule in the spec's constraints.
  - OPTION: five — `patch_ask_builds()` can only judge "won't read" as `read_patch_ask()` does if it knows `BASE-TREE:` and `UNTRACKED:` too; each pattern is still defined once
  - OPTION: three, with copies of the other two — follows R12's list literally, but copies two patterns, which R12 exists to stop
  - OPTION: three, ignoring unknown lines — no copies, but `builds` would differ from the factory's on a record the factory refuses
  - WHY: R12's own rule is that the ask record's patterns are defined once, and the "won't read" pin needs all five
  - REASON: spec
- [x] D2 (builder round 1, default): Show the `P<k> builds:` line only while the newest patch round runs? Going ahead with that unless told otherwise. → settled by the approver: The intent's Outcome puts the `P<k> builds:` line beside the live `→ now:` line (spec R14–R15). The `P` rows already show finished rounds. Showing the line only while the round runs is a display detail and changes no contract.
  - OPTION: while it runs — it says what is happening now, and the P rows already show finished rounds
  - OPTION: for the newest round in any state — a closer reading of R15's words, but "builds" on a round that ended long ago reads oddly
  - WHY: the intent's Outcome puts the line beside the `→ now:` line, as part of what a running round shows
  - REASON: spec
