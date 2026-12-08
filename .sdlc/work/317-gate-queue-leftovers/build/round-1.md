I've rerun each test command without a pipe, and all of them pass again. The code is unchanged from my first report: all three leftovers are fixed, and each fix has a test I saw fail before the fix and pass after. The whole suite still hasn't run: my one full run (`factory.py check 317`) was stopped at the tool's time limit after about 20 minutes, with no result. I didn't start it again, because the factory runs the gate on this build before any reviewer reads it.

**Plan.** I wrote `plan.md` even though this is Tier 1, because the change touches more than a couple of files. Since then the only change to it is adding `docs/REFERENCE.md` to the files to change.

**What I built**
1. **Close's lock is released on POSIX.** `closing._flock_unlock()` now calls `fcntl.flock(fd, LOCK_UN)` instead of doing nothing. Its callers (`_main_lock()`'s `finally`, `sdlc.py`'s `_vouch()`) already call it just before they close the file, so no lock is released any earlier than before. I also removed the comment on `_main_lock()`'s `os.close` that said the close released the lock.
2. **The board's lock check is released on POSIX.** `board._release()` gets the same `LOCK_UN` branch, with `fcntl` imported inside the function. Its one caller, `_lock_held()`, closes the file right after.
3. **The `SLOT_GRACE` retry now has tests.** There is one for `gate_slot()` and one for `_hand_slot()`. Setup: two slots with slot 0 held, a live `land` ticket ahead that a thread drops as soon as the waiter's own ticket appears, and the grace set to 5 s. Each test checks that the gate gets slot 1 with a wait of 0.0, prints nothing and leaves no ticket. With the grace set to 0, both failed with `(1, 0.3) != (1, 0.0)`; I then put 5 s back.
4. **A gate behind the head now waits on memory.**
   - `_take_place()` (the factory's and the hand gate's copy) now also returns how many slots it found free. That way the gate knows a slot was free without trying the locks a second time.
   - In `gate_slot()` and `_hand_slot()`, the grace retry now comes before the memory reading. Memory is read whenever the gate holds a slot or found one free. Under pressure, a gate behind the head prints the memory line and gives up with `MemoryWaitExpired` (`MemoryTimeout` for the hand gate), not a busy-slot timeout; a build round's gate then parks on `memory` through the existing handling.
   - With every slot held, memory is not read, as before.
   - Both new tests failed first with `SlotWaitExpired` / `SlotTimeout`. Each also checks that with every slot held the gate still waits on a slot and prints no memory line.
5. **Docs.** The factory README's gate-queue paragraph and REFERENCE.md's *The machine's share* now say that a gate behind the head that finds a slot free waits on memory.

**Tests run, all unpiped:**

| Run | Result |
|---|---|
| The two unlock tests | 2 passed |
| The two memory tests | 2 passed |
| `test_gate_queue.py`, `test_hand_gate.py`, `test_windows.py` and `test_modules.py` together (the two grace tests are in this run) | 356 passed |
| The board's lock and autopilot tests | 22 passed, 405 deselected |
| Ruff check and format check | clean |

**notes.md:** one item left unticked. `sdlc.py`'s `_slot_unlock()` could now just call `closing._unlock()` on both platforms; I left that refactor out because this change didn't need it.

I used `sed -i ''` once to add `import os` to `tests/test_gate_queue.py`. It applied cleanly and left no stray file. Every other edit went through the Edit tool.

- DECISION: [default] Should a gate behind the head read memory itself, or take the head's last reading? Going ahead with: each gate reads memory itself, and only on a poll where it found a slot free.
  - OPTION: its own reading, only when a slot is free — no new shared state, and no reading while every slot is held, as today; the cost is an extra reading per poll while a slot is free behind a head that hasn't taken it yet
  - OPTION: the head's last reading, shared through a file in the git common dir — one reading for the whole machine; but it adds a file to write and a stale-reading rule to define
  - OPTION: its own reading on every poll — simplest; but it reads memory even while every slot is held, which changes how a busy-slot wait behaves
  - WHY: the intent's Approach says a gate behind the head reads memory "on its poll", and limiting it to polls with a free slot keeps "every other gate behaves as today"

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open
$ uv run --group dev pytest -q tests/test_gate_queue.py::test_a_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory
$ uv run --group dev pytest -q -n auto tests/test_gate_queue.py tests/test_hand_gate.py tests/test_windows.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_board.py -k "release or autopilot or run_lock or unattended or train_run"
$ uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
