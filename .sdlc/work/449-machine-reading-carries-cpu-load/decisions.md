# Decisions

- [x] D1 (builder round 1, default): Record the CPU reading the step already took rather than take a new one, so a step admitted by fixed weight leaves no `cpu` figure? Going ahead with that unless told otherwise. → settled by the approver: The intent says the figure is "read at admission and thrown away". Its constraints leave admission unchanged. 366 R5 and its nine tests hold. `plan.md` records the change, and the round-1 code and behaviour reviews PASS it. The figure is the one the wait decided on, and a step admitted by fixed weight shows no `cpu`.
  - OPTION: keep the reading admission took — 366 R5 and its tests hold, and the figure shown is the one the wait decided on; a reading made by a fixed-weight step shows no `cpu`
  - OPTION: take a new reading in `_read_memory()`, as the Approach says — every reading has a figure; it breaks 366 R5 ("reads no CPU past its entry") and needs its 9 tests changed
  - WHY: the intent says the figure is "read at admission and thrown away", and its constraints leave admission unchanged
  - REASON: spec
- [x] D2 (builder round 1, finding): The intent's Approach (`_read_memory()` reads the CPU with `_read_cpu()`) contradicts 366 R5, which says a step admitted by fixed weight reads no CPU past its entry. Nine existing tests in `tests/test_machine.py` fail if it is built as written. → decided: seen
- [x] D3 (approver round 1, look): `plugins/factory/scripts/factory.py: _read_memory()/machine_slots()` — The writer keeps admission's own CPU reading instead of taking a new one in `_read_memory()` as the intent's Approach says. This is the departure D2 raises. A step admitted by fixed weight leaves no `cpu` figure, and the person should acknowledge that. → decided: seen
