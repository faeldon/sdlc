All three card fixes are built and their tests pass. The full gate run (`factory.py check 401`) failed on 3 tests: I fixed one, and the other two fail only because of a setting in my own session, not because of this change. Nothing is committed.

One behaviour change you'll see: any train landing that is mid-step with no loop running now shows under Needs you, including the short gap between `train --begin` and `train --run`. The intent accepted that.

**Slices built**
1. **Bad byte in a cost file.** The board's cost reader (`factory_records.cost()`) and the factory's copy (`run_cost()`) now read `costs.jsonl` as bytes and parse it line by line. A line with a byte that won't decode is counted as unknown, the same way a line that won't parse already is. This departs from the Approach's `errors="replace"`: that option can turn a bad byte inside a string into a line that still parses, so it wouldn't always count as unknown.
2. **Upgraded run's next step.** A Tier 2 factory run at `plan` that has a `build/round-<P>.upgraded.md` file now reads "its factory run drafts the spec: follow it in the session running /sdlc-factory:build NNN (rerun it if that session ended)". It no longer says `/sdlc:spec`.
3. **Train with no loop running.**
   - The lock check moved into `sdlc.py` as `train_run_held()`, so the board and `/sdlc:status` share one copy. It still only opens the lock read-only and never creates it.
   - A train landing that is mid-step with the lock free now goes under Needs you, on the board and in status. It reads "landing loop not running: rerun /sdlc-factory:land NNN", and the board's next step says `/sdlc-factory:land` picks it up from its last step.
   - With the lock held, the card stays under Landing marked unattended, as before. A stop the loop recorded reads as before.
   - Status tries the lock at most once per reading, and only when it meets such a change. I followed the Approach's answer to the intent's open question.
4. **Docs.** The `_spec_progress()` docstring now says a recheck reads `waiting on you: spec draft` while it runs (nit 2026-12-08-34). I checked against `factory.py` first: a recheck resumes the spec-writer but adds no session id. I also updated AGENTS.md and the board paragraph in `docs/REFERENCE.md`.

**Tests added** (in `tests/test_board.py`)
- `test_a_cost_file_with_a_byte_that_wont_decode_reads`: both cost readers agree, the bad line counts as unknown, and the card reads. I saw it fail first with `UnicodeDecodeError`.
- `test_an_upgraded_run_at_plan_names_the_factory_build`, with and without a step record: it shows `/sdlc:spec` before the upgrade file exists and the factory build after.
- `test_a_train_with_no_loop_running_needs_you`, at `test` and at `shipped`: Needs you on the board and in status with no lock; Landing and unattended with the lock held; a recorded stop unchanged.
- Two new rows in the next-step order table: "landing loop idle" and "upgraded". These failed until `next_action()` was changed.
- Existing test `test_a_train_of_three_shows_its_step_place_and_wait` now holds the run lock, since it pictures a running loop. Without the lock its cards now rightly show under Needs you.
- The lock-name pin test now checks the copy in `factory_records`, where it moved.

**Test runs**
- The new tests plus the next-step pairs: 238 passed, 68 skipped.
- The full gate's 3 failures:
  - `test_agents_md_fits_100_columns`: two AGENTS.md lines I'd made too long. Rewrapped; `test_feature_map.py` now passes 11/11.
  - Two cases of `test_a_sessions_bash_timeouts_make_room_for_the_wait`: they read the `BASH_DEFAULT_TIMEOUT_MS` / `BASH_MAX_TIMEOUT_MS` set in my session. With those unset they pass 3/3.
- Ruff check and format are clean.

**plan.md** was written first, then updated where the build moved from it: the lock name now lives in `factory_records`, the REFERENCE.md edit was added, and the train-of-three test changed. Nothing left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_board.py::test_a_train_of_three_shows_its_step_place_and_wait tests/test_board.py::test_a_train_with_no_loop_running_needs_you tests/test_board.py::test_an_upgraded_run_at_plan_names_the_factory_build tests/test_board.py::test_a_cost_file_with_a_byte_that_wont_decode_reads tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step
$ uv run --group dev pytest -q tests/test_feature_map.py
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
