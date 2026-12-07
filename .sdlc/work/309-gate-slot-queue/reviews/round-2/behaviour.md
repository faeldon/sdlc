VERDICT: PASS

The queue does what the spec says, and all seven changes kept from round 1 are made, so none needs raising again. I reran everything in this session, using copies of the two scripts in a fresh scratch directory.

- **Order:** with `gate_jobs = 1`, change 003, which another change depends on, ranked first. After `factory.py urgent 005`, change 005 moved ahead of it. After the holder, the gates ran 005, 003, 002, then the hand gate on 006, which is the order `status` showed.
- **Place lines:** each waiter printed the waiting line, then its place, level, dependents and wait, with a new line as these changed.
- **`status` and the board:** both listed the same queue in the same order. With nothing waiting, `status` had no `Gate queue` section and `/state.json` gave `[]`.
- **`urgent`:** it worked from the main checkout and from a worktree, refused an id with no change, and `--clear` removed the mark.
- **Unreadable `intent.md` elsewhere:** a factory `check` and a hand gate both exited 0 with a non-UTF-8 file in another worktree.
- **Two free slots:** five pairs of gates started together printed no waiting or place line.
- **Cleanup:** no ticket files were left.

## Notes

- **Round 1 changes:** the README gives the command to type and says how `--clear` removes the mark. It no longer says landings never starve builds. The R13 test covers a change of level alone. The tests for the hand gate and the unreadable intent pass.
- **Memory hold (not reproduced here):** my earlier reply saw a gate held for memory at the head of the line print only `waiting for memory`, with no new place line. This run met no memory pressure, so none of the evidence below shows it. I don't count it against R13, and the verdict doesn't rest on it.
- **Acceptance checks:** the change folder has no `checks.md`, so there are none to predict.
- **Suite:** the gate record `build/round-2.gate.md` is green. I did not rerun the whole suite, only the queue tests and the named tests below (37 passed).
- **Not run end to end:** a real landing gate (`gate --land`) needs a landing round. Its level and place in line rest on the named tests, as do no pre-emption, dead tickets and the autopilot refusal.
- **Board page:** I did not render the strip in a browser; I checked `/state.json`.
- **Scratch tree:** the `?? .sdlc/work/` line in the first script's output comes from the fixture's uncommitted `intent.md` files, not from `urgent`.

## Evidence

$ sh /tmp/behaviour309r2b.LqgBuO/e2e.sh
$ sh /tmp/behaviour309r2b.LqgBuO/extra.sh
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
$ git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting_gate_says_its_place\|def test_.*unreadable\|def test_.*utf\|def test_.*level" tests/test_gate_queue.py; grep -n "dependents\|dead" tests/test_hand_gate.py
