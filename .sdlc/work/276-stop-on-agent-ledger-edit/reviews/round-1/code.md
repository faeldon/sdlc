VERDICT: PASS

I judged the change against `intent.md`'s Outcome, since a Tier 1 change has no `spec.md`. The gate record `build/round-1.gate.md` is green, and I did not run any tests myself.

## Notes
- Outcome 1, hash before and check after, is covered. `cmd_agent` snapshots `WATCHED` for the builder and resolver, and `session_edits()` compares the files the moment the session ends. A change to `decisions.md` or `spec.md` files the reply and writes a vouched `runs/edited.md`. `verdicts` and `land-verdicts` both read it, through `edit_problems()` in `run_state.loop_state` and `landing.land_verdict`. Nothing mends it.
- Outcome 2, the script's own writes never tripping the check, holds by timing: they happen between sessions, so no recorded hash is needed. `test_the_script_s_own_writes_never_trip_the_next_session` and `test_move_never_trips_the_builder_s_next_session` pin it for `write-spec`, the supervisor's answer and `move`. This answers the open question about the supervisor's `Edit`: it counts as the run's.
- Watching `runs/edited.md` itself, together with the ledger vouching and the `forged_records` coverage through `RECORD_GLOBS`, closes the loophole where a later session removes the record to clear the stop.
- Outcome 3, the tests, is met: the builder editing the ledger and writing a spec both stop, and a reviewer is not watched.
- The restore copy `runs/<name>.before` is kept from the first edit only. A missing record or a failed vouch is said in the stop, never passed.
- NIT: tests/test_factory_edits.py:1: no test runs a resolver session, although `EDITS_ROLES` names it and the intent says the guard covers it {tests S low}
- NIT: plugins/factory/scripts/factory.py:4189: the `text += ...` separator expression is a nested conditional that is hard to read; a small helper or an if/elif would be clearer {style S low}

Done well: the failure paths are handled (a record the ledger can't take, a missing file, a forged record), and the doc updates to AGENTS.md, the README and the docstrings follow the change.

I ran no tests or commands beyond reading the diff and the gate record.
