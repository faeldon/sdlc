VERDICT: PASS

## Notes

- **Acceptance checks:** the change folder has no `checks.md`, so there is nothing to predict.
- **Path run:** the intent names no command a person would type. I drove the real `cmd_gate` and `cmd_check` in a scratch repo, with one slot, a live ticket ahead and memory pressure faked.
  - With the slot free, the build round's gate returned `BUSY` and parked on `memory`, held by `other processes`.
  - With the slot free, `check` exited 1 with `no memory came free in 0.7s`.
  - With the slot held, `check` still reported a busy gate slot.
- **Grace tests:** with `SLOT_GRACE` forced to 0, both new tests fail with `(1, 0.3) == (1, 0.0)` and print the slot-wait line. That run's exit 1 is the expected result.
- **POSIX unlock:** the new tests for `closing._unlock()` and `board._release()` pass with the descriptor still open. I ran nothing on Windows.
- **Hand gate:** I checked it only through its named tests of `_hand_slot()` and the gate that uses it, not in the end-to-end script.
- **Whole suite:** its result for this round is the gate record, `build/round-1.gate.md`, which is a PASS.
- **Not a change:** a gate behind the head that is waiting on memory prints the memory line but no place line. A head under pressure already behaved this way.
- **Earlier citations:** the commands the script rejected edited or wrote my scratch scripts and ran them in one go. I did not repeat those edits. I read the two finished scripts and ran each with a single-line command, cited below.

## Evidence

$ S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e_behind.py"

$ S="${TMPDIR}tmp.pp1zHH3i3a" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_waits_while_memory_is_short tests/test_hand_gate.py::test_a_hand_gate_past_its_memory_wait_refuses tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open tests/test_board.py::test_reading_autopilot_creates_nothing_and_holds_nothing tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_landing_gate_past_its_memory_wait_names_memory

$ git status --short
