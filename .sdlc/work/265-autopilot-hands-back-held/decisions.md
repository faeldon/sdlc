# Decisions

- [x] D1 (builder round 1, default): Hand back a held ESCALATE at `stage: test` as well as a held READY, as the supervisor's step 3 does for any finished run. Going ahead unless told otherwise. → settled by the approver: The intent's open question was whether a held ESCALATE moves to `test` like a held READY. The build moves both, as the supervisor's step 3 does and as `finish()` already does for an ESCALATE that isn't held. `land-check` still reports an ESCALATE as one, and the round 2 reviewers found no problem with it. It moves a stage and lands nothing, so the hold and its causes are unchanged.
  - OPTION: both READY and ESCALATE — matches the supervisor and the run that isn't held (`finish()` already moves an ESCALATE it doesn't hold to `test`); `land-check` still reports an ESCALATE as one
  - OPTION: READY only — a held ESCALATE stays at `build`, so the person moves it by hand, the step this change removes
  - WHY: the intent's open question; one rule for both decisions matches what the supervisor does
- [x] R1 (person, fix): Make the stand-in Steps.sdlc() in tests/test_autopilot.py accept the pinned keyword that autopilot now passes, so test_a_held_ready_change_is_handed_back_at_stage_test runs against today's main.
