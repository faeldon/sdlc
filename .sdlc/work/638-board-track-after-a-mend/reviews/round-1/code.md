VERDICT: PASS

I read the diff and the tests, and I read the gate record (round-1.gate.md: GATE: PASS). I ran no tests myself.

Every requirement has code and a test that would fail without it:
- **Decide after a mend:** `_progress()` now places the pause with `_role_at()`, the same helper `_mend_progress()` uses. `tests/test_board.py` has five parametrized roles, each asserting a non-null progress, a paused step and the round taken from `built`. `_record_step()` carries the mend's `ROLE:` onto the pause, and a test covers that.
- **Builder acting on an answer:** `factory.py agent` now writes `decided` into its session record. `read_answer()` and `answer_running()` read it, and only while the same token's busy lock is held. Tests cover:
  - the board card (a current step labelled `decided D12` or `directed`, with elapsed time and `next`);
  - the lock-free case, where the card reads as before;
  - a session on another task, which changes nothing;
  - `status`.
- **Other cards:** a test checks that a decide after a build shows as before.
- **Reader of agent-written text:** `read_answer()` reads a JSON row the factory itself writes and returns None on anything that doesn't fit. The test feeds it the row the factory writes (`test_a_decided_session_record_names_its_decision`), not an invented one. The existing `ROLE:` reader is reused, and nothing new refuses a reply.
- **Contract:** the board still writes nothing, and the session glob moved into `run_records.py`, the shared reader. `test_the_session_record_names_are_the_factorys` pins that the factory no longer has its own glob and that its session names still match the shared one.

## Notes
- NIT: tests/test_board.py (end of `test_the_session_record_names_are_the_factorys`): the `ANSWERING_TASKS <= RESUMES` assert appears twice, so one copy can go. {tests S low}
- Done well: `_open_ended()` is shared by `_mend_progress()` and `_answer_progress()`, so the two tracks can't drift. The answer is read from the session record the factory already keeps, not a new `step.md` record.
- Ran: nothing. I relied on the gate record.
