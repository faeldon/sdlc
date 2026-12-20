All the conflicts are resolved and no conflict markers remain. Two things are not fully resolved, because they need edits to `plugins/factory/scripts/machine_pool.py`, which I wasn't allowed to touch.

- **Still failing:** `test_the_machine_pool_docstring_holds_the_rules` fails. In the last run of the train, gate-queue, hand-gate, land and modules tests it was the only failure.
- **Not run since the last edit:** I did not re-run `test_machine.py`, `test_retro.py`, `test_factory_agent.py` or `test_board.py` after the `holding` shim below. When I ran them before it, they passed apart from failures in the train and land tests.
- **Not run at all:** I did not run the full suite or `check`.

## What each file got

**`scripts/factory_records.py`** is deleted by 495 and I kept it deleted. Its 490 and 494 changes had already followed the rename into `scripts/run_records.py`: `NEVER_RAN`, `NEVER_RAN_SHAPES`, `_never_ran()`, and the `name` handling in `read_instructions()` and `instruction_state()`. In the four conflict hunks there I kept 494's `name` text and dropped the "copy of `factory.py`'s, pinned" wording, as 495 requires. I left the code alone. I also dropped the `machine_pool.py` docstring prefix from the hunks that read as 495's single definition.

**`scripts/sdlc.py`** has three docstring hunks. I took 491's `machine_pool.py` references and 494's `rank`, `check` and `name` text, and used `run_records` in the code lines.

**`plugins/factory/scripts/factory.py`** has 16 hunks.
- **Main moved the machine pool into `machine_pool.py`.** There, and wherever 495 deleted a name now in `run_records`, I dropped both sides. That covers the ticket, hold, urgent and busy constants, `machine_of`, `gate_dependents`, `_take_ticket`, `_drop_*`, `_live_tickets`, `gate_queue_at` and the `read_instructions` family.
- **494 kept in `factory.py`.** `INSTRUCTION_NAME_FILE` and its comment stay, with the supervisor-ledger comment worded for 495 (no pinned copies).
- **490 kept in `factory.py`.** The never-ran write in `agent` stays, reading `run_records.NEVER_RAN` and `run_records.MENDED`.
- **`machine_pool` call sites.** I kept main's `machine_pool.step_weight()` and `machine_pool.machine_share()`, with `run_records.AGENT_TIMEOUT`.
- **Two additions in `_load_machine_pool()`** (see the follow-up below):
  - A `_PoolNames` view that falls back to `run_records` for names `machine_pool.py` still reads as `factory.<name>`, such as `TICKET_NAME` and `GATE_SHARE`.
  - A `holding` property that supplies `held` from `run_records` for `gate_dependents()`.

**`docs/REFERENCE.md`** now has 494's wording (`rank`, `check`, `name`, the Focus priorities panel) and 495's pointer to `scripts/run_records.py`, loaded by both scripts, the factory through `sdlc_path()`.

**Tests**
- **`test_gate_queue`, `test_machine`:** I took 495's single-reader form and dropped the `[machine_pool, records]` parametrization, which had no use left. Main's `machine_pool.machine_of`, `machine_slots`, `gate_queue_at` and `processes_of` calls stay.
- **`test_hand_gate`:** main's `machine_pool` calls stay, with `run_records` names for the moved constants and readers.
- **`test_factory_ui`:** main's side.
- **`test_modules`:** 495's side. The pin tests are gone, including 494's instruction pin texts. I changed two 491 mentions of `factory_records.py` to `run_records.py`.
- **490 and 494 tests that main added after 495's base:** I changed the names they read through the moved bindings, in `test_factory_agent`, `test_evidence_record`, `test_supervisor`, `test_train`, `test_land` and `test_retro`, and `scripts/retro.py` too. The `NEVER_RAN` source-scan counts in `test_factory_agent` now count the `run_records` side.

## Follow-up needed in `machine_pool.py`
- It still defines ten names `run_records` also defines: `_whole`, `gate_turns`, `queue_order`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`, `slot_range`, `step_weight` and `take_plan`. Under 495's R5 they should move out.
- It reads 21 moved names as `factory.<name>` and `factory.holding.held`. Change them to `factory.run_records.<name>` and drop the two bridges in `_load_machine_pool()`.
- Its docstrings still say `factory_records.py` in 7 places, which breaks R1 and `test_the_machine_pool_docstring_holds_the_rules`. The test now wants `run_records.py` there.
- `test_no_record_reader_is_defined_twice` does not scan `machine_pool.py` today. It should once the duplicates are removed.

The earlier failures in the train and land tests all came from the `holding.held` read, which the shim fixes.

## Evidence

```
$ uv run --group dev ruff check .
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py
```
