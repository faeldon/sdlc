DECISION: READY

**Why:** Every Outcome is built and tested. Round 2 is all `VERDICT: PASS`: the one kept security finding (an agent-placed restore copy) is fixed and covered by a test, and the round-2 gate is green. The remaining notes are low-severity nits. Nothing in the reviews suggests the spec was wrong.

**Open items:**
- NIT (tests reviewer, code reviewer): no test runs a resolver session, although `EDITS_ROLES` names it. The path is the same as the builder's.
- NIT (code reviewer): the nested conditional on the `text +=` separator line in `factory.py` is still there.
- NIT (docs reviewer): the README's `runs/edited.md` entry says "decisions.md or spec.md", but the record can also name `runs/edited.md` itself.

**Decisions to confirm:**
- SETTLED: D1: the intent's Constraints say the guard covers the builder and the resolver, the roles that edit. `EDITS_ROLES` and `test_a_reviewer_is_not_watched` implement that, and the plan's Tests list gives the same reason.
- SETTLED: D2: the plan's design reads the files before and after each session, so the script's own writes between sessions never trip a stop. `test_the_script_s_own_writes_never_trip_the_next_session` and `test_move_never_trips_the_builder_s_next_session` pin it, and the intent's open question about the supervisor's `Edit` is answered by the timing.
- SETTLED: D3: the intent says an agent's edit is a stop that names the file. The code writes a vouched `runs/edited.md` plus a per-session `.before` copy and restores nothing itself. Round 2 hardened the copy, so it is cited only while its digest matches the record's `WAS:`.

**For the person at ship:**
- Look first at `session_edits()` and `edit_problems()` in `plugins/factory/scripts/factory.py`, then at `land_verdict()` in `plugins/factory/scripts/landing.py`, a sensitive path that now stops a landing on an agent's edit.
- The change touches no published interface.

- IMPACT: patch — a factory run now also stops when a builder or resolver edits `decisions.md` or `spec.md`. Nothing a host configures or calls changes.

There is no `notes.md`, so there are no undone items.
