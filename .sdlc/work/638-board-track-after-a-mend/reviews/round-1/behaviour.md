VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read or predict.
- The spec names no command a person would run. The closest end-to-end path is the board and `status` reading real run files, so I ran the change's own tests for it.
- I did not run the gate or the whole suite. `build/round-1.gate.md` shows `GATE: PASS` (attempt 1 and the later remote attempt), and that is the suite's evidence for this round.
- I did not run a live `factory.py agent` session: it starts a paid `claude` run.
- The unreadable-record constraint is met. `read_answer()` returns `None` for any other role or task, or for a row that won't parse, so the card gets no track and no wrong one.
- One thing I could not confirm from the diff alone is that a decision still open during a `decided` run doesn't win in `next_action()`. The `ids and stage == "build"` branch comes before the new `answering` branch. The test `test_a_builder_acting_on_an_answer_is_current_on_the_card` has the run in the `decide`-after-`build` state and asserts `needs == []` and the `acting on` text for `next`. So the test shows the answering text wins in that fixture.

## Evidence
- **Diff read.** I read `git diff HEAD` for `scripts/board.py`, `scripts/run_records.py`, `scripts/sdlc.py` and `factory.py`. These changes are in place:
  - `_progress()` places a pause whose `after` is `mend` at the mended role's step. It uses the new shared `_role_at()`, which `_mend_progress()` also uses through `_open_ended()`. The round falls back to `built` when `ROUND:` is empty.
  - `_record_step()` keeps `ROLE:` across a pause that follows a `mend`.
  - `factory.py agent` now writes `decided` into its existing session record. The spec allowed reusing an existing record, and the README and docs say so.
  - `sdlc.answer_running()` counts a session record only while its same-token busy lock is held.
  - The card, `next_action()` and `status` read that record. `status` adds an `answering,` mark and an arrow line saying the builder is acting on the answer.
- **Tests run.** I ran `pytest tests/test_board.py tests/test_factory_agent.py -k "answer or mend or decide or session"`. The result was 120 passed, 8 skipped.
- **What those tests cover.**
  - A decide after a mend is paused at the mended role's step, with its round set (parametrized over roles).
  - A decide after a build shows as before.
  - A pause after a mend keeps the mended role.
  - A live `decided D12` or `direct` builder shows `decided D12` or `directed` as the current step. Its elapsed time is at least 90 seconds, its column is `building` and its `next` says the builder is acting on the answer. With the lock released, the card goes back to paused.
  - A session on another task is not an answer.
  - `status` prints the answering line.
  - The session record names match the factory's.
  - The `decided` session record carries its decision.
