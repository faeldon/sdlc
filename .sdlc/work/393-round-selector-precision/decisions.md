# Decisions

- [ ] D1 (builder round 1, default): Land 393 as specified and put the next narrowing (place an in-process `X.main` by the module `X` is loaded from) in a new change. Going ahead unless told otherwise.
  - OPTION: land as specified — every requirement holds, and each fallback is pinned; the saving measured today is small
  - OPTION: widen this change to place `X.main` by module — on 392 that is most of what's left (37 of 52); it's new scope with no numbered requirement, needs `spec.md` amended, and touches the name-level rule the spec says stays
  - WHY: the spec's Design keeps the name-level selection unchanged, and narrowing it goes beyond R1–R14
- [ ] D2 (builder round 1, finding): The replay over the last 20 closed changes saves 45 s of 69,671 summed seconds (0.1%). The rules this change narrows are rarely what makes a round wide. What does is the name graph's `main`, which every script defines and tests read in process as `sdlc.main(...)`, and `tests/test_train.py`, 35% of the suite's time, which nearly every change picks. On 392's diff the result is 52 files, against the spec's "well under 56".
