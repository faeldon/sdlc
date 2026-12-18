# Decisions

- [x] R1 (person, revise): drop R15 and nit 2026-12-18-2; 434 takes it in
- [x] D1 (builder round 1, default): Print `■ Stalled` in `/sdlc:status` only when it holds a change, just above Needs you. Going ahead with that unless told otherwise. → settled by the approver: Spec R11 says `status` prints a Stalled section, and the code reviewer confirmed the layout. Other sections that are sometimes empty are already left out when empty, as the Gate queue section is.
  - OPTION: only when non-empty — status reads as it does today most of the time, as the Gate queue section does; the section can't be counted on to appear
  - OPTION: always, like Planned to Landing — always in the same place; every status output grows a line
  - WHY: a stall is rare, and the sections that only sometimes have content are already left out when empty
- [x] D2 (builder round 1, default): The land skill reports a stalled build and names `/sdlc-factory:build NNN` rather than reading `verdicts` itself. Going ahead with that unless told otherwise. → settled by the approver: Spec R13 asks the land skill only to "say the same" as the build skill and to carry a `Bash(...)` rule for `sweep`. Naming `/sdlc-factory:build NNN` fits that. `test_land_runs_the_train_unattended` keeps land to the commands it runs itself, and the skills tests passed.
  - OPTION: name the build command — the land skill keeps its short rule list; the person or the build session takes the step
  - OPTION: add `decisions` and `verdicts` rules to land — it could take the step itself, but land would grow into running builds
  - WHY: R13's other half is the build skill's, and `test_land_runs_the_train_unattended` keeps land to the commands it runs itself
- [x] D3 (builder round 1, default): The lock and the record are written in `main()`'s dispatch (`run_command()`), not inside each `cmd_*` function. Going ahead with that unless told otherwise. → settled by the approver: The spec's Design says each writing command records its owed state as it ends. The code does this in `run_command()`, which `main()` calls. The code reviewer called out that the record is written before the lock is released. `test_a_running_step_holds_its_busy_lock` and `test_each_writer_leaves_the_owed_record` pass.
  - OPTION: in the dispatch — every real process does it, including the train's and autopilot's children; tests that call a `cmd_*` directly don't, so existing tests stay unchanged
  - OPTION: inside each `cmd_*` — in-process callers do it too; many existing tests would find a new file in `runs/`
  - WHY: the stall comes from real processes whose exit was missed, and a process always goes through `main()`
- [x] D4 (code round 1, default): The `■ Stalled` section in `/sdlc:status` shows only when it holds a change. This matches the builder's default, so nothing changes. → settled by the approver: It repeats D1's default: the section appears only when it holds a change. Spec R11 and the code reviewer both agree.
  - OPTION: only when non-empty — status reads as it does today most of the time
  - OPTION: always — the layout is fixed, but every status output grows a line
  - WHY: other conditional sections are already left out when empty, and a stall is rare
