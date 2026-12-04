# Decisions

- [x] D1 (builder round 1, default): Watch only the builder and resolver sessions, not reviewers who have Bash. Going ahead unless told otherwise. → settled by the approver: the intent's Constraints say the guard covers the builder and the resolver, the roles that edit. `EDITS_ROLES` and `test_a_reviewer_is_not_watched` implement that, and the plan's Tests list gives the same reason.
  - OPTION: builder and resolver only — matches the intent's constraint; a reviewer could still write through Bash unseen
  - OPTION: every agent — catches a reviewer's Bash write; but the supervisor's `decisions` run while parallel reviewers are still going would trip a false stop
  - WHY: reviewers run in parallel and `decisions` runs after each step, so watching them would stop runs that did nothing wrong
- [x] D2 (builder round 1, default): Settle the open question by timing: anything written between sessions (the script's commands and the supervisor's `Edit` of an answer) belongs to the run, so no answer needs to go through a script command first. Going ahead unless told otherwise. → settled by the approver: the plan's design reads the files before and after each session, so the script's own writes between sessions never trip a stop. `test_the_script_s_own_writes_never_trip_the_next_session` and `test_move_never_trips_the_builder_s_next_session` pin it, and the intent's open question about the supervisor's `Edit` is answered by the timing.
  - OPTION: hash before and after each session — no stored hash to keep in step; it relies on the change's own sessions never overlapping a write to its folder
  - OPTION: a stored hash every script write updates — survives a crash mid-session; but every writer, the supervisor's `Edit` included, must update it, or it trips
  - WHY: the supervisor only edits `decisions.md` at a `decide` step, when no session of that change is running
- [x] D3 (builder round 1, default): On a detected edit, file the agent's reply and keep `runs/<name>.before`, rather than restoring the file automatically. Going ahead unless told otherwise. → settled by the approver: the intent says an agent's edit is a stop that names the file. The code writes a vouched `runs/edited.md` plus a per-session `.before` copy and restores nothing itself. Round 2 hardened the copy, so it is cited only while its digest matches the record's `WAS:`.
  - OPTION: stop, keep the copy, and let the person restore — nothing is undone without the person seeing it; it needs a manual restore
  - OPTION: restore automatically — no manual step; but it silently discards whatever the agent wrote, which the person might want to read
  - WHY: the folder is untracked during a build, so the copy is the only record of the file as it was
