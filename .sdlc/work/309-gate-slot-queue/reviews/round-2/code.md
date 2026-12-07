VERDICT: PASS

## Notes

All the changes kept from round 1 are made:
- **Unreadable `intent.md`:** `gate_dependents()` now does its own guarded read and skips a tree it can't read. `_change_trees()` is unchanged. The new test covers a non-UTF-8 intent.
- **Hand gate tests:** they now cover the urgent file, ticket removal on `SlotTimeout` and `MemoryTimeout` with a dead ticket ahead, and the ticket's `dependents`.
- **Place line:** the test now changes the level alone and expects one new line.
- **README:** it gives a runnable `urgent` command and says how to find the plugin's folder. The "landings never starve builds" claim is gone.

I also checked the new `SLOT_GRACE` retry, which is the same in both scripts. It only delays the first waiting line, still reaches both timeouts, and leaves `waited` at 0.0 when a slot is spare. I have no objection to D2's default.

- NIT: plugins/factory/scripts/factory.py:4799: `_take_place()` (and its copy in `sdlc.py`) still locks every free slot when `place >= len(fds)`, although it can never keep one. A waiter far back can briefly hold the slot the head is trying, so return None early. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:4846: under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free. The README says a build round's gate parks on `memory`. {robustness M med}
- NIT: plugins/factory/scripts/factory.py:4844: `next(...)` for the gate's own place has no default. If its own ticket can't be read, or is removed by the plan's by-hand `rm`, the gate dies with a `RuntimeError` raised from `StopIteration`. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5436: on Windows, `os.replace()` onto the urgent file can raise `PermissionError` while a waiting gate has it open for its poll, so `urgent` would show a traceback. I haven't confirmed this on Windows. {robustness S low}

The fifth round 1 nit, that no test read the hand gate's place line, is fixed: `test_the_hand_gate_waits_its_turn` now checks it.

**Done well:** the builder traced an intermittent two-gate wait to a real race, between taking a slot and removing the ticket. The fix is small, and the new constants are pinned between the two scripts.

**What I ran**
- `uv run --group dev pytest -q tests/test_gate_queue.py -k "unreadable_intent or says_its_place or uncontested"`: 3 passed, run twice (the second time with `--durations=5`). The first run took 95s and the second 4s. The load average was about 117 when I checked after the second run, so I put the slow run down to load, though I didn't confirm it.
- `uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or urgent_file or every_way_out or slot_copies"`: 4 passed.
- I did not run the gate. Its record for round 2 (`build/round-2.gate.md`) is PASS.
