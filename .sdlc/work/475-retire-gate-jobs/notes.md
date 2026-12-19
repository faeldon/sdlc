# 475 — notes

- [x] Once bug 2026-12-19-31 has landed, take the `gate_jobs` parameter out of `step_weight()`, → seed: 2026-12-20-5
  `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()` and `_use_text()` (and
  `factory_records.py`'s copies, and the `machine` dict's fixed key), with the pure tests that
  still pass a turn count (`test_gate_jobs_still_bounds_the_gates_at_once`,
  `test_gate_jobs_gates_fit_and_one_more_waits`, `HAND_TWO` in `tests/test_hand_gate.py`). It is
  always 1 now (spec, *Alternatives rejected*).
