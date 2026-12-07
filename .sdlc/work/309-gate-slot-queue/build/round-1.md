The gate queue is built and its tests pass. Nothing is committed: the work is in the worktree for `/sdlc:ship`. The one full-suite run I made (`factory.py check 309`) came back red on two problems in my new test file: a fixture a test never used, and a test write with no `encoding=`. I fixed both and reran those files green, but did not rerun the whole suite; the script's gate will.

**What the gate does now.** A waiting gate leaves a ticket in the git common dir, and a freed slot goes to the best ticket:
- landings first, then urgent, then build rounds;
- within a level, the change more open changes wait on;
- then whoever has waited longest.

A build gate that has waited 30 minutes counts as urgent, so landings can't starve builds. `factory.py urgent <id>` marks a change urgent and `--clear` removes the mark. It writes only the git common dir and is refused under autopilot. `status` and the board show the queue, and the hand gate waits its turn in the same queue.

**One fix beyond the spec.** On macOS and Linux, the factory's `_unlock()` did nothing; the lock was only freed when the file was closed. A waiting gate that tried a slot and "let it go" kept holding it, and my first queue test deadlocked on it. It now really unlocks. Every other caller closes the file straight after, so nothing else changes. The hand gate has its own copy in `sdlc.py`, and `closing.py` is untouched; `notes.md` has a follow-up about its matching no-op.

**Slices built** (`plan.md` lists them; it now also records the `_unlock()` fix):
1. The ordering and its copy in `factory_records.py`: R2, R3, and R14's copies.
2. Tickets and the factory's wait, with `gate --land` asking for the landing level and build rounds and `check` asking for normal: R1, R4, R5, R6, R9 (waiter), R10, R11, R12, R13.
3. The `urgent` command: R7, R8.
4. The hand gate in the queue: R14.
5. `status`'s `Gate queue` section and the board's `gate_queue` strip: R15, R16, R9 (`status` leaves dead tickets alone).
6. Docs: the factory paragraph in `AGENTS.md`, `plugins/factory/README.md` (*The gate queue*) and `docs/REFERENCE.md`.

**Tests added:**
- `tests/test_gate_queue.py`: R1–R13, R15, and the R14 copies check; the R2, R3, R7, R8, R9 and copies tests are marked `portable`.
- `tests/test_hand_gate.py`: `test_the_hand_gate_waits_its_turn` and `test_the_hand_gate_counts_its_dependents`.
- `tests/test_board.py`: `test_the_board_shows_the_gate_queue`.

Each new test was seen to fail first for the expected reason. One expectation changed while building: R13's test first wanted a third place line, but after the landing's ticket leaves, the waiter takes the free slot on that same poll, so there is no wait left to report.

**Test runs:**
- The eight touched files together (the new queue tests, the existing gate, park, hand-gate and board tests, and the module, suite-shape and Windows checks): 840 passed, 29 skipped. The existing tests needed no change, including their exact `waiting for a gate slot (…)` lines (R12).
- `ruff check` and `ruff format --check` are clean.

- DECISION: [default] I edited `AGENTS.md` to say the hand gate writes a gate ticket in the git common dir, next to the records-ledger line, as the spec's design says. Going ahead with it unless told otherwise.
  - OPTION: edit AGENTS.md — the map matches the code; core writes two files for the factory to read, not one
  - OPTION: no ticket for the hand gate — the policy sentence stays as it was; the hand gate jumps the queue or starves behind a busy train
  - WHY: the spec's Contracts section named this edit and R14 needs the ticket

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_board.py tests/test_modules.py tests/test_suite_shape.py tests/test_windows.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
