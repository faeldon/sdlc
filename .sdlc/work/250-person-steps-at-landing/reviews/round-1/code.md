VERDICT: PASS

I checked R1–R12 against the diff and found no gaps.

- **Round files:** the gate record `round-1.gate.md` is PASS. I did not run the suite or any single test.
- **Requirement coverage:** each requirement has code and a named test. All eleven tests the spec names exist. The approver's prompt part has its golden case, `approve-person`.
- **Loop:** `early_stop()` and the rework rule are untouched, so a person's step never makes a run exhausted. `loop_state()` sets `person` before any early return, so `cmd_agent`'s approve task always has it.
- **Landing:** `SIGNAL_KINDS` places `person` right after `checks`, and `land_signals()` adds the signal at the same position, so `clear` is false. The `person` list is separate from `checks`. `land_shown()` and `land_question()` put the person's steps and the clause right after the checks'. The four answers are unchanged.
- **Autopilot:** `land_batch()` holds a change with a `person` signal and never begins it. A change that carries both `cases` and `person` is held with the `cases` reason, which is acceptable.

## Notes
- **Done well:** `person_steps()` finds the run's first round the same way `_rounds_at_depth()` does, with no new state file. Its tests cover a restart boundary and the dedupe of a step repeated across rounds. The autopilot test also proves the rest of the batch still lands.
- **Ran:** I read the diff, `plan.md`, `spec.md` and the gate record, and confirmed the test names exist by grep.
- **Doc wording:** a few doc lines are long or awkwardly wrapped, for example the land skill's "Under each change…" line. That is style only, and I am not filing it as a nit.
