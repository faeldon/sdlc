VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/landing.py:633: `_decision_notes(folder, read)` leaves `read` untyped, while the functions around it are annotated. Use `read: Callable[[list[str]], list[str]]`. {style S low}
- NIT: plugins/factory/scripts/train.py:4191: `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it. Other helpers at this level are private (`_run_end`, `_wait_stop`), so `_unseen_notes()` would match them. {style S low}
- Optional, for the person: R8 puts `notes` in the train loop's exit JSON, and the land skill's Step 4 reports it. Autopilot also lands through `train --run` (autopilot.py:172), but its own report doesn't surface those `notes`. So a change autopilot lands with plain notes has them only on its commit. Autopilot didn't list its notes before this change either, and the spec limits R8 to the train, so nothing here regresses. The intent's "one that doesn't lists them in its report" holds for `/sdlc-factory:land`, not for autopilot.

**What is done well**
- There is one reader, `_note_items()`, that stops a note at a line of either kind. So the trap of a new rule that doesn't know about an existing kind is closed in one place. `test_both_kinds_of_note_read_apart` checks nesting both ways, backticks, wrapping and repeats, through both loaded copies of `run_records`.
- The train entry saves the notes at the moment the commit is made (`_train_notes()` in `_land_step`). It reads the same `decision.md` that `land_message()` read, so the report of a landing nobody saw can't differ from the commit. The R8 test compares the two directly. The marshal test covers a change that joined a `by=person` train.
- `shown` stays the only signal kind, so the `signals=` trailers, `LANDED_SIGNALS` and autopilot's risk weights don't change (R10). The autopilot test, parametrized over plain, unchecked and both, pins which notes count.

**How I checked each requirement**
- R1, R9 and R12 are prose and docs. `checks.md` proves them, and I read those checks but didn't run them, as the rules say. I checked that no `Shown at landing` or `notes to see at landing` is left in plugins, docs or scripts. `notes on what went unchecked` appears once in the land skill, at Step 0.
- The tests I read for the rest:
  - R2: `test_both_kinds_of_note_read_apart`.
  - R3 and R4: the two new `test_land_question` tests.
  - R5: the parametrized escalate test, which now also checks `escalation_reasons`, `unreasoned` and the ledger.
  - R6: the renamed heads and their order.
  - R7: parametrized over who landed.
  - R8: `test_train` and `test_train_marshal`.
  - R10 and R11: the autopilot tests.

**What I ran**
- I read the artifacts, `git diff`, `git status`, the gate record and the build report's evidence. The gate record says PASS, `Scope: round`, exit 0.
- I grepped for the old heading and signal wording and for autopilot's report path.
- I ran no tests. The green gate covers the suite, and no finding needed a test run to back it.
