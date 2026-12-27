VERDICT: PASS

No `checks.md` exists for this change, so there were no acceptance checks to read.

## Notes
- **Gate:** `build/round-1.gate.md` and `build/land-1.gate.md` both show PASS. The landing gate is `./check.sh --remote` with exit 0. I did not run the gate again.
- **End-to-end path:** The spec names no command. The closest path is the change's own tests, which cover its outcomes:
  - A `decide` after a `mend` gets a non-null track, paused at the mended role's step, with its round taken from `built` when `ROUND:` is empty.
  - A `decide` after a build keeps its position, paused, as before.
  - A live `decided` or `direct` builder shows the builder's step current, labelled `decided Dn` or `directed`, with elapsed time.
  - A session on any other task leaves the card paused, as before.
  - `status` says the builder is acting on the person's answer, and `next` says the same.
- **Spec constraints:**
  - The board writes nothing.
  - `factory.py agent` records the `decided` field in its session record.
  - `run_records.read_answer()` and `sdlc.answer_running()` read it only while the same token's busy lock is held.

## Evidence
I read the diff `e2373f56...HEAD`. It touches `board.py`, `run_records.py`, `sdlc.py`, `factory.py`, the docs and the tests.

I ran `uv run --group dev pytest tests/test_board.py tests/test_factory_agent.py tests/test_factory_stop.py -q -k "mend or answer or decide or direct or stop" -n 2`. That gave 208 passed and 13 skipped, with no failures. The selected tests include the new ones for a decide after a mend, a decide after a build, a pause keeping the mended role, a builder acting on an answer on the card, another task being no answer, `status` wording, and the session record names matching the factory's.

I read `_progress()`, `_role_at()`, `_open_ended()`, `_answer_progress()`, `next_action()`, `answer_running()` and `read_answer()`. They match the Outcome and Approach in the intent.

I spotted no regressions or failures in code this change didn't touch.
