- KEPT: docs: C1: docs/REFERENCE.md:1668-1672: say that a train loop's or autopilot's attempt recorded before it had a `By:` line can't be told from a person's, and is counted

## Notes

- I read `git diff` (tests excluded), `intent.md`, `plan.md`, the builder's report, the `accept_stops` and `pipeline` text in `docs/REFERENCE.md`, and `landing_accepts()` and its caller. I ran no tests and not the gate.
- **Why it's kept:** `landing_accepts()` skips an attempt only when it carries one of the three `By:` lines. Before this change, `cmd_accept()` passed no `By:` line for loop runs, so older train and autopilot attempts are still counted. The new text says the train loop's and autopilot's attempts aren't counted, with no exception.
- The same section already says how records from before a line existed are read (`Waited:`, `DEPTH:`, `unreviewed=`), and the intent asks REFERENCE.md to say which attempts count. The fix is one clause and needs no code change.
- The clause should cover only the train loop's and autopilot's attempts. `precheck` attempts already have their own line, so the sentence shouldn't suggest older ones are miscounted.
- `build/round-1.gate.md` opens with `GATE: PASS`. Its first attempt failed, which the builder's report puts down to `test_each_command_sits_beside_its_handler[factory]` and says it fixed. I only read the start of that file, so I haven't taken a test count from it.
