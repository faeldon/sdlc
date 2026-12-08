VERDICT: PASS

## Notes

**Outcome coverage** (Tier 1, so taken from the intent):

| Outcome | Test | Why it would fail without the change |
|---|---|---|
| 1: close's lock releases on POSIX | `test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open` | The old no-op would keep the second descriptor locked out. |
| 1: the board's lock releases on POSIX | `test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open` | The same, through `board._release()`. |
| 2: `gate_slot()`'s grace | `test_gate_queue.py::test_the_grace_keeps_a_gate_ahead_…` | Without the retry the gate prints a waiting line and reports a non-zero wait. |
| 2: `_hand_slot()`'s grace | `test_hand_gate.py::test_the_hand_gates_grace_…` | The same. |
| 3: behind the head, wait on memory | `test_a_gate_behind_the_head_waits_on_memory` and `test_a_hand_gate_behind_the_head_waits_on_memory` | The old code gave up with the busy-slot timeout. |
| 4: everything else as before | The existing suite. The second half of each memory test also shows that with every slot held, no memory line is printed. | |

- The builder reports seeing both grace tests fail with the grace set to 0, and both memory tests fail before the fix. I didn't repeat those runs, since that needs an edit; the table's "would fail" column comes from reading the code.
- `conftest.py`'s autouse `no_memory_reading` fixture keeps the grace tests from reading this machine's memory, so pressure on the machine can't make them flaky.
- There is no `checks.md`, and none is needed: each new test checks behaviour, not just that the change is present.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS`, exit 0, 381 s, tree unchanged. The 80 lines it keeps don't include the pytest count.
- **My run:** `uv run --group dev pytest -q -p no:cacheprovider` on the six new tests, named one by one, in the foreground: 6 passed.

- NIT: tests/test_gate_queue.py:460: both grace tests (also `tests/test_hand_gate.py`) drop the ticket ahead from a thread that polls every 50 ms. If that drop lands before the gate first reads the queue, the test passes even with no grace. Dropping the ticket from a wrapper around the first queue read would make it deterministic. {tests S low}
