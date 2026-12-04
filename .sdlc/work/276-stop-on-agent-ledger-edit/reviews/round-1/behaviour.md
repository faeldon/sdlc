VERDICT: PASS

The intent (Tier 1) says what the change should do. A builder or resolver session that edits `decisions.md` or `spec.md` stops the run, naming the file. The script's own writes between sessions never trip it. I read the diff and ran the new tests. The change adds no command a person runs, so the closest end-to-end path is the change's own tests.

## Notes
- **Gate:** the record `build/round-1.gate.md` is `GATE: PASS`, exit 0. I did not rerun the gate or the whole suite.
- **Stop on an agent edit:**
  - `cmd_agent` hashes the watched files before and after a builder or resolver session (`session_edits()`).
  - A change files the reply, writes the vouched `runs/edited.md` and keeps a `runs/<name>.before` copy.
  - The stop is returned as `problem`.
  - `verdicts` (`run_state.loop_state`) and the landing verdict (`land_verdict`) both read it through `edit_problems()`, and it is never mended.
- **Script writes:** because the check compares each file before and after a session, the script's own writes (`decisions`, `move`, `write-spec`, the supervisor's `Edit` of an answer) happen between sessions and never trip it. The test `test_the_script_s_own_writes_never_trip_the_next_session` covers this. It settles the open question by timing, as D2 says.
- **Tests:** `tests/test_factory_edits.py` passes, 6 tests. They cover a ledger edit stopping the run, a spec write stopping it, reviewers not being watched, script writes not tripping, a stop that can't be cleared by removing the record, and the landing stopping on an edit.
- **Open defaults D1–D3:** these are the builder's own calls, still unticked. They are reasonable and match the intent's constraint that agents that judge have no Write. No decision is raised from my side.
- **checks.md:** none exists in the change folder, so there is nothing to read.

## Evidence
$ cat .sdlc/work/276-stop-on-agent-ledger-edit/build/round-1.gate.md
$ uv run --group dev pytest tests/test_factory_edits.py -q -p no:cacheprovider
$ git diff plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py plugins/factory/scripts/landing.py
$ grep -n "^def test" tests/test_factory_edits.py
