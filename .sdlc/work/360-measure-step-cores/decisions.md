# Decisions

- [x] D1 (builder round 1, default): Write a use row only into a `runs/` folder the change already has, never creating one, so a `factory.py check` on a change built by hand writes nothing. Going ahead with this unless told otherwise. → settled by the approver: the spec and the tests answer it. Core reads `runs/` as the mark of a factory run, and 155 R5's test in `tests/test_factory_gate.py` pins that a green `check` leaves such a folder as it was. The spec also says the hand path is not one of the factory's measured steps. `_use_end()` implements the default, `test_a_use_row_never_makes_a_runs_folder` covers it, and `plan.md` records the departure. The one exception, a hand-built `check` that had to wait, is stated in `docs/REFERENCE.md` and the factory README.
  - OPTION: only into an existing `runs/` — keeps 155 R5 and 222 R14 and core's factory mark; a `check` on a hand change goes unmeasured
  - OPTION: always create `runs/` — every `check` is measured; a hand change then reads as a factory run, and the hand gate refuses it
  - OPTION: change core to mark a factory run by `decision.md` instead — measures everything; touches the hand gate, the board and `status`, which is out of this change's scope
  - WHY: R1 measures the factory's steps, and every factory step already has `runs/` by then; creating it would break the hand path that 155 R5 pins
