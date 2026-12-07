VERDICT: PASS

The gate queue did what the spec says in a fresh scratch repo with `gate_jobs = 1`. One check held the slot while three factory checks and a hand gate queued behind it.

- **Order:** the change another one depends on ranked first. After `factory.py urgent 005`, change 005 moved ahead of it. The gates then ran in that order: 005, 003, 002, then the hand gate on 006.
- **Place lines:** each waiter printed its `waiting for a gate slot` line, then its place, level, dependents and wait. A new line appeared when its place or level changed.
- **Uncontested gate:** the first gate left no ticket and printed no waiting or place line.
- **`status` and the board:** both listed the same queue in the same order. With nothing waiting, `status` had no `Gate queue` section and `/state.json` gave `[]`.
- **`urgent`:** it wrote its mark in the git common dir, refused an id with no change, and `--clear` removed the mark.
- **Cleanup:** no ticket files were left, and the scratch board was stopped.

## Notes

- The change folder has no `checks.md`, so there are no acceptance checks to predict.
- The suite's result for this round is the gate record `build/round-1.gate.md`, which is green. I did not rerun the suite.
- I did not run a real landing gate (`gate --land`) end to end, because it needs a landing round. The named tests for each gate's level, and for a freed slot going to the landing first, passed.
- Memory pressure, dead tickets, no pre-emption and the autopilot refusal also rest on the named tests, not the scratch run.
- I did not render the board's strip in a browser. I checked `/state.json`, and the page's source keeps the strip hidden when there is no queue.
- The one `?? .sdlc/work/` line in the scratch run is the fixture's uncommitted `intent.md` files, not something `urgent` wrote.
- The end-to-end script is a copy of the one in `/tmp/behaviour309.wvdwIF`, which I read first, pointed at a new scratch directory, `/tmp/behaviour309.jaYtuu`.

## Evidence

$ sh /tmp/behaviour309.jaYtuu/e2e.sh
$ cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue && uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_gate_queue.py::test_a_dead_ticket_is_ignored_and_cleared tests/test_gate_queue.py::test_urgent_is_the_persons_alone tests/test_gate_queue.py::test_nothing_preempts_a_running_gate tests/test_gate_queue.py::test_urgent_is_set_in_the_common_dir_alone
$ grep -n "hidden\|gate_queue\|gatequeue\|gate-queue" <path-to-clone>/.claude/worktrees/309-gate-slot-queue/scripts/board.html
