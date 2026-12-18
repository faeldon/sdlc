`status` and the board now show the CPU load beside the memory reading, for example `cpu 11.7/10`. One change from the intent's Approach: the factory doesn't take a new CPU reading for this. It records the reading the step already took. The new tests, the factory's existing machine tests and ruff all pass. I left the full suite to the gate.

**Why I changed the Approach.** The Approach had `_read_memory()` read the CPU itself. Built that way, 9 existing tests in `tests/test_machine.py` failed: they pin 366 R5, which says a step admitted by fixed weight reads no CPU, and they count each CPU read. The intent also says the figure is "read at admission and thrown away". So `machine_slots()` keeps the last CPU reading the step took, when it entered or at its last check for free cores, and hands it to `_read_memory()`. The one result: a step admitted by fixed weight reads no CPU, so its reading carries no `cpu` figure. The `cores busy` cause only comes up for steps admitted by measured fit, and those always have a figure. This is raised as a default below.

**Slices built:**
1. **Writer** (`factory.py`): with a CPU reading, the reading file gets `load`, `cores` and `stalled` beside `pressure` and `at`. With none, it holds only those two, as today. It is still written through `_record_write()` with `OSError` dropped, and admission is unchanged. Tests:
   - A step admitted by measured fit keeps the reading it entered on. The test checks there are exactly two CPU reads (entry and start), so recording adds none.
   - A step that waited for cores shows the 11.7 it waited on.
   - With no figure (fixed weight, none given, a reading that raises, NaN), only `pressure` and `at` are written, and a fixed-weight step reads no CPU.
   - All three failed first with no `load` key, and failed again with the reading's hand-off briefly taken out.
2. **Reader** (`factory_records.read_reading()`): returns the three figures, each None unless well-formed, checked the way `read_hold()` checks `cores`. A file from an older factory still reads. 11 cases (good, missing, a bool, negative, a string, too large, NaN, zero or float cores, a non-bool stall); all failed first.
3. **Status:** the Machine line ends ` · cpu 11.7/10` (`, stalled` when PSI said so), only when the reading has both numbers. The test reads back through `machine_use()` and `status`; the two cases with figures failed first.
4. **Board:** only `machineLine()` changed, with the same words, built by `h()`. The test runs the page's `machineLine()` under node on `board.state()`'s reading; the two cases with figures failed first.
5. **Docs:** `docs/REFERENCE.md` and `plugins/factory/README.md`. I also updated `plugins/factory/MACHINE.md`, which the intent didn't list; it explains the strip's words one at a time.

**Named runs:**
- The four touched test files (`test_machine.py`, `test_gate_queue.py`, `test_modules.py`, `test_feature_map.py`) all passed: 652 tests.
- In `tests/test_board.py`, the 25 machine, strip, band and cpu tests passed.
- The final named run of the new and nearby tests passed: 31.

**plan.md:** written first. It now records the writer's change of design and adds `MACHINE.md` to its files. Nothing is left in `notes.md`.

- DECISION: [default: spec] Record the CPU reading the step already took rather than take a new one, so a step admitted by fixed weight leaves no `cpu` figure? Going ahead with that unless told otherwise.
  - OPTION: keep the reading admission took — 366 R5 and its tests hold, and the figure shown is the one the wait decided on; a reading made by a fixed-weight step shows no `cpu`
  - OPTION: take a new reading in `_read_memory()`, as the Approach says — every reading has a figure; it breaks 366 R5 ("reads no CPU past its entry") and needs its 9 tests changed
  - WHY: the intent says the figure is "read at admission and thrown away", and its constraints leave admission unchanged
- FINDING: The intent's Approach (`_read_memory()` reads the CPU with `_read_cpu()`) contradicts 366 R5, which says a step admitted by fixed weight reads no CPU past its entry. Nine existing tests in `tests/test_machine.py` fail if it is built as written.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_board.py -k "machine or strip or band or cpu"
$ uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_board.py -k "carries_the_cpu_reading or holds_no_cpu_figures or cpu_figures_when_well_formed or cpu_reading_beside_the_slots or cpu_reading_beside_memory or admits_by_fixed_weight or machine_doc_quotes"
```
