I've folded the ten functions `machine_pool.py` copied from `run_records.py` into `run_records.py` alone, as R2 asked. The full suite passes: 7563 passed, 69 skipped, ruff clean, both plugins pass `claude plugin validate --strict`. The work is uncommitted, and I ran no git commands.

**What changed**
- **`machine_pool.py`:** the ten definitions (`_whole`, `gate_turns`, `queue_order`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`, `slot_range`, `step_weight`, `take_plan`) are deleted. I first checked they matched `run_records.py`'s line for line, apart from how they reach constants. Its ten calls to them now go through `factory.run_records.<name>`.
- **The module docstring:** these rules and readers are now `run_records.py`'s alone, and no function in `machine_pool.py` may be one `run_records.py` defines. The file already named `run_records.py`, not `factory_records.py`, when this round began, so R1's docstring test passes.
- **`run_records.py`:** the ten keep their code. Their docstrings are now machine_pool's fuller ones, without "pinned by a test".
- **`factory.py`:** its three calls to `machine_pool.step_weight` are now `run_records.step_weight`.
- **`scripts/sdlc.py`:** the hand gate's comment no longer calls these `run_records`' copies.
- **`tests/test_modules.py`:** `machine_pool.py` is in `FACTORY_SIDE`, so the R5 test scans it, and the ten are out of `MACHINE_NAMES`.
- **`tests/test_machine.py` and `tests/test_gate_queue.py`:** the 15 tests parametrized over both copies now run on `run_records.py` alone.
  - `test_the_weight_copies_are_the_factorys` is gone: it now compared the module with itself.
  - `test_the_queue_copies_are_the_factorys` became `test_a_ticket_reads_only_when_every_field_holds`, a table of which tickets read, with fixed answers for the urgent marks and the queue order.
  - The two loops over both copies are now single checks.
- **Test docstrings** in `test_gate_queue.py`, `test_machine.py` and `test_hand_gate.py` no longer call these copies.
- **`plan.md`** has a new entry under "Where the build went past this plan" for patch rounds 1 and 2.

AGENTS.md and the factory README name `step_weight()`, `queue_order()` and `take_plan()` but never call them copies, so they needed no edit. My search found nothing else left to fix.

**Tests shown to fail**
- **R5:** with only `machine_pool.py` added to `FACTORY_SIDE`, `test_no_record_reader_is_defined_twice` failed, naming exactly the ten pairs `('machine_pool.py', <name>)`. It passed after the fold.
- **The new table test:** I let `read_ticket` accept a level of `urgent`. `test_a_ticket_reads_only_when_every_field_holds` went red on its assertion for the `"level": "urgent"` row. I put the line back with Edit, and it reran green with the R5 and R6 tests: 19 passed.
- **The touched test files** (`test_modules`, `test_gate_queue`, `test_machine`, `test_hand_gate`, `test_factory_ui`): 786 passed.

The `checks.md` searches use `git grep`, so I ran plain `grep` equivalents instead. The old module name is gone, the copy pins are gone (including the two removed this round), and no factory script says `run_records` keeps copies.

`decisions.md` gives this round's answer no `D<n>` number, only `R2`, so the line below uses that id.

- BUILT: R2: `machine_pool.py`'s ten copies are folded into `run_records.py` and read as `factory.run_records.<name>` (`run_records.step_weight` in `factory.py`). `machine_pool.py` is in `FACTORY_SIDE`. The two-copy tests in `tests/test_gate_queue.py` and `tests/test_machine.py` run on the one module. The docstrings that called these pinned copies are fixed.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_factory_ui.py
$ uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py -k "reads_only_when_every_field_holds or defined_twice or bound_record_name"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ ! grep -rnE "run_records[^\n]*(keeps a copy|keeps copies|copies)" plugins/factory/scripts --include='*.py'
$ ! grep -rn factory_records scripts plugins tests docs AGENTS.md README.md --include='*.py' --include='*.md' --exclude-dir=fixtures --exclude-dir=__pycache__
$ ! grep -rnE "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned|test_the_weight_copies_are_the_factorys|test_the_queue_copies_are_the_factorys" tests
```
