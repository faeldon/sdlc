VERDICT: PASS

I read the code and tests but ran no tests myself; the gate record shows a green `./check.sh` for this build.

## Notes

This is a Tier 1 change, so I mapped the intent's Outcome bullets to tests, as there is no `spec.md`.
- **Outcome 1** (an agent's change to `decisions.md` or `spec.md` is a stop that names the file): `test_a_builder_session_that_edits_the_ledger_stops_the_run` fails without the change. It checks:
  - the problem names `decisions.md` and not `spec.md`;
  - the reply is still filed;
  - the record is vouched, with its `.before` copy;
  - `verdicts` returns `stop` with way `rerun`.
- **`spec.md`, written where none was**: `test_a_builder_session_that_writes_the_spec_stops_the_run` covers it, including `WAS: missing` and no `.before` copy.
- **Outcome 2** (the script's own writes never trip it): three tests cover it, and each leaves no `runs/edited.md`. They exercise `write-spec`, `move` and a recorded answer.
  - `test_the_script_s_own_writes_never_trip_the_next_session`
  - `test_move_never_trips_the_builder_s_next_session`
  - the answer path in `test_the_script_s_own_writes_never_trip_the_next_session`
- **Constraint** (only roles that edit are watched): `test_a_reviewer_is_not_watched` would fail if reviewers were watched.
- **Beyond the intent**: `test_a_session_cannot_clear_the_stop` and `test_a_landing_stops_on_an_agent_s_edit` cover removing or forging the record and `land-verdicts`.
- **`checks.md`**: none exists, and none is needed.

Gaps, none a reason for CHANGES:
- NIT: tests/test_factory_edits.py: nothing exercises `EDITS_ROLES`' `resolver`, or the path where `_claude` returns a `problem` and an edit together; both go through the same code as the builder path {tests S low}
- The open question in the intent (does the supervisor's own `Edit` of `decisions.md` count as the run's) is answered in practice. The supervisor's `decisions` write happens between sessions, and the reviewer test shows it doesn't trip anything.

Tests run: none by me. The gate record shows `./check.sh` with `Verdict: PASS` and `Exit: 0` at build `784f7e3061a9c856`.
