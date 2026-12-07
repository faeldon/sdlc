VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:1747: `gate_slot()` now calls `gate_dependents()`, so every gate and `check` reads every other change worktree's `intent.md` through `_change_trees()`. That read is an unguarded `intent.read_text(encoding="utf-8")`. One non-UTF-8 `intent.md` in an unrelated worktree, or a worktree removed by a close between `is_file()` and the read, makes this change's gate die with a traceback, only to compute an ordering hint. The hand gate's `_hand_dependents()` already skips such a file. Make the factory side skip that one tree too (`except (OSError, UnicodeDecodeError): continue`), and add a test where another worktree's `intent.md` is not UTF-8 and `gate_dependents()` still counts the rest.

## Notes

- NIT: plugins/factory/scripts/factory.py:4799: `_take_place()` (and its copy in `sdlc.py`) still locks every free slot when `place >= len(fds)`, although it can never keep one. A waiter far back can briefly hold the slot the head is trying, so return None early. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:4846: under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free. The README says a build round's gate parks on `memory`. {robustness M med}
- NIT: plugins/factory/scripts/factory.py:4844: `next(...)` for the gate's own place has no default. If its own ticket can't be read, or is removed by the plan's by-hand `rm`, the gate dies with a `RuntimeError` raised from `StopIteration`. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5436: on Windows, `os.replace()` onto the urgent file can raise `PermissionError` while a waiting gate has it open for its poll, so `urgent` would show a traceback. I haven't confirmed this on Windows. {robustness S low}
- NIT: scripts/sdlc.py:3654: the hand gate's place line is a second copy of `_place_line()`'s format, and no test reads the hand gate's line, so the two can drift. {tests S low}

**Done well**
- `queue_order()` is pure, and core's copy is pinned on a shared table.
- Liveness comes from an OS lock rather than a pid.
- The builder found that `_unlock()` did nothing on POSIX and fixed it. I checked its other callers: each closes the descriptor right after, so none changes behaviour.

**What I ran**
- `uv run --group dev pytest -q tests/test_gate_queue.py -k "dependents or place or preempts or memory"`: 13 passed.
- I did not run the gate. Its record for round 1 (`build/round-1.gate.md`) is PASS.
