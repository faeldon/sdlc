DECISION: READY

**Why:** R1–R18 are each covered by a suite test or a `checks.md` section, and round 2 is `VERDICT: PASS` from code, test, docs and behaviour. Both round-1 changes were made. The round 2 gate is green at round scope, and the builder's last `accept` run passed all seven checks after its edits. There is no `notes.md` or `decisions.md`, so nothing is undone or waiting on a decision.

**Open items:** no unresolved CHANGE. Four nits, two from test and two from docs, are recorded in `findings.md` as `minor`. None would stop a later run.

**Decisions to confirm:** none.

**What the person should see at the landing:**
- SHOWN: a factory change at `build` with no owed record, idle for more than 10 minutes, now shows under Stalled in `status`, `--json` and the board — an old or interrupted run that sat under Building will move there.
- SHOWN: the rework lets every pick 2 landing give its step however recently the change was touched, `/sdlc:close` in a host without the factory included — this is slightly wider than the factory Ready case the review raised.

**For the person at ship:**
- **Look first:** read Step 3 of `skills/status/SKILL.md` and the new `skills/status/factory.md`. No test reads how a model follows them, so your three `/sdlc:status` sessions are what show it.
- **Then:** look at `stalled_of()` and `_stall_reading()` for the no-record stall, and `train_of()` for the Train section.
- **Published interfaces:** `status` gains the `■ Factory: enabled` line and the `■ Train` section, and `status --json` gains `train`. The approved spec names these in R1, R5 and R6.
- **Also changed:** `status` now runs its `git status` without the optional lock, so a reading never rewrites the index. The plan explains this.

- IMPACT: minor — `/sdlc:status` now gives ranked instructions, grouped standing and numbered next steps, and `status` shows the factory line, a train under way and runs that stalled before their first record.
