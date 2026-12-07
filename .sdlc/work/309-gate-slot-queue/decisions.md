# Decisions

- [x] D1 (builder round 1, default): I edited `AGENTS.md` to say the hand gate writes a gate ticket in the git common dir, next to the records-ledger line, as the spec's design says. Going ahead with it unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: edit AGENTS.md — the map matches the code; core writes two files for the factory to read, not one
  - OPTION: no ticket for the hand gate — the policy sentence stays as it was; the hand gate jumps the queue or starves behind a busy train
  - WHY: the spec's Contracts section named this edit and R14 needs the ticket
- [x] D2 (builder round 2, default): I added a quarter-second grace before a gate counts as waiting, so a gate with a slot to spare never reports a wait behind one that has just taken its slot. Going ahead with it unless told otherwise. → settled by the approver: R12 requires `waited == 0.0` and no waiting line when a slot is spare, and the 0.25s grace is what keeps that while the gate ahead is still removing its ticket. The round 2 code review found that it only delays the first waiting line and still reaches both timeouts. The behaviour check ran five pairs of gates on two free slots with no waiting or place line, and `plan.md` records the grace.
  - OPTION: grace of 0.25s at 10ms — R12's "starts as before" holds; a real wait is reported 0.25s later than before
  - OPTION: no grace — simpler; a gate with a slot to spare sometimes says it waits and records a wait of one poll
  - WHY: R12 and the existing two-gates test require no wait line and `waited 0.0` when a slot is spare
- [x] D3 (approver round 2, look): reconsider the approach — The approach does not need to change: the one thing left is a missing test for the `SLOT_GRACE` retry, so add the two tests the test reviewer described and leave the spec and plan as they are. → decided: seen
