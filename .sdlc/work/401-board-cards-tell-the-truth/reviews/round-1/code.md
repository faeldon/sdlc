VERDICT: PASS

I found no Critical or Required findings. Each of the three outcomes has code and a test that would fail without it.

## Notes
- **Idle loop (outcome 1):**
  - `sdlc.train_run_held()` reuses `_ticket_alive()`. It opens the lock read-only and never creates it.
  - `needs_of()` reads `loop_idle`, so `column()` has no new rule.
  - `status` and the board both go through `in_train()` (in `sdlc.py`) or `_mark_loops()` (in `board.py`). The lock is tried once a reading, and only when a train card exists.
  - A recorded stop reads as it did before, because `landing()` returns not-in-flight for a stop.
  - `test_a_train_with_no_loop_running_needs_you` covers both `test` and `shipped`, the lock held, and a recorded stop. It checks the board and `status --json` agree.
- **Upgraded run (outcome 2):** `next_action()` names `/sdlc-factory:build NNN` for an upgraded Tier 2 at `plan`. A `PRECEDENCE` row pins it, and the parametrized test covers a run with a step file and one without.
- **Cost decode (outcome 3):**
  - Both `cost()` and `run_cost()` read bytes, so an undecodable line raises `UnicodeDecodeError`, a `ValueError`, and counts as unknown.
  - The test compares the two readers on a file with a `\xff` byte.
- **Contract:**
  - `TRAIN_RUN_LOCK` moved to `factory_records.py`, and the pin test now reads it there.
  - `tests/test_modules.py` lists it.
  - The board writes nothing new.
  - `landing.py` is untouched.
  - The AGENTS.md and REFERENCE.md edits match the change.
- Well done: the existing three-card train test now holds the run lock, as the loop it pictures would. That is honest rather than loosening the assertion.
- Read, not run: the round-1 gate record shows PASS (`./check.sh`, exit 0). I ran no tests myself.
