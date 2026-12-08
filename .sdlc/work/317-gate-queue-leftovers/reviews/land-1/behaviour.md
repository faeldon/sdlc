VERDICT: PASS

## Notes

- **Acceptance checks:** the change folder has no `checks.md`, so there is nothing to predict.
- **End-to-end path:** the intent names no command a person would type. I ran the real `cmd_check` and `cmd_gate` on the rebased code in a scratch repo, with one slot, a live ticket ahead and memory pressure faked.
  - With the slot held, `check` exited 1, still reporting a busy slot: `no gate slot came free in 0.8s`.
  - With the slot free, `check` exited 1 reporting memory: `no memory came free in 0.7s`.
  - With the slot free, the build round's gate returned `BUSY` and parked on `memory`, held by `other processes`.
- **Grace tests:** with `SLOT_GRACE` forced to 0, both new tests fail (`(1, 0.3)` and `(1, 0.4)` against `(1, 0.0)`) and print the slot-wait line. That run's exit 1 is the expected result.
- **POSIX unlock and memory park:** the named tests passed, 43 in all. They cover `closing._unlock()` and `board._release()` with the descriptor still open, and the existing memory-wait and parking tests. I ran nothing on Windows.
- **Hand gate:** I checked `_hand_slot()` only through its named tests, not in my end-to-end script.
- **Whole suite:** I did not run it. The only gate record in the change folder is `build/round-1.gate.md`, from the build round before this rebase.
- **First end-to-end run:** it passed but did not print the slot-held case. I fixed the script's printing, and the run cited below is the later one.

## Evidence

$ S="${TMPDIR}b317land" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" "$S/test_e2e.py"

$ S="${TMPDIR}b317land" && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir "$S" -c pyproject.toml --confcutdir "$PWD" --tb=line "$S/test_nograce.py"

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open tests/test_board.py::test_reading_autopilot_creates_nothing_and_holds_nothing tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_factory_park.py::test_a_gate_waits_while_memory_is_short tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_landing_gate_past_its_memory_wait_names_memory

$ git status --short
