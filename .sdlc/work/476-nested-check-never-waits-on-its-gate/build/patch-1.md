Patch round 1 is done. The code already did what D5 confirms, so the only change is a test that pins it; no production code changed and I ran no git command.

**What I did:** the rule in `take_plan()` (both `factory.py` and the pinned copy in `scripts/factory_records.py`) already skips any ticket waiting on cores under `strict`, whatever its kind. A fit gate was the only case the tests covered, so I added an agent command to `test_a_nested_check_passes_a_gate_waiting_on_cores` in `tests/test_machine.py`, run on both copies:
- The nested check takes `[0, 1, 2, 3, 4, 9]`, including slot 9, which the agent waiting on cores would otherwise claim.
- A check that isn't nested still waits behind that agent.
- An agent ahead that isn't waiting on cores still claims slot 9, so the nested check waits.

The new assertions passed on first run, so they were never red. The test passes (2 runs, one per copy), and ruff check and format are clean on the file.

- BUILT: D5: under `strict`, any ticket ahead waiting on cores claims nothing (a fit gate or an agent command), in both `take_plan()` copies; now pinned for an agent command in `test_a_nested_check_passes_a_gate_waiting_on_cores`

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores
$ uv run --group dev ruff check tests/test_machine.py
$ uv run --group dev ruff format --check tests/test_machine.py
```
