VERDICT: PASS

No Critical or Required findings. The gate record (`build/round-1.gate.md`) is green, so I didn't run it.

## Notes

- NIT: scripts/sdlc.py:3851: `cmd_upgrade` loops over `(*UPGRADE_SCAFFOLDS, "plan.md")` and then skips `plan.md` with a second `continue`. Reporting `kept` for an existing plan is correct. A plain `if (folder / "plan.md").exists(): report["kept"].append("plan.md")` after the scaffold loop would say it more directly. {refactor S low}
- NIT: scripts/run_records.py:200: the comment above `STEP` was cut down. Check `STEP_RE`, `STEP` and `AGENT_TIMEOUT` for uses left over now that `first_build()` is gone. This is a check I didn't make; ruff and the gate would catch an unused import, not an unused constant. {robustness S low}

What I checked against the requirements:
- **R1/R2:** `built_by()` and `plan_owed()` are the one rule, held in `STAGE_LIFECYCLE["owes_plan_by"]`. `artifact_gaps()` and `analyze()`/`vet` both call `plan_owed()`. Both `first_build()` and `upgraded_build()` are gone. The grep for them across `scripts` and `plugins` is empty, which is `checks.md`'s R7 check.
- **R3/R4/R5/R6:** the diff adds tests for each of these, in `test_output_checks`, `test_land`, `test_board` and `test_sdlc`. The factory and hand paths are both covered.
- **R8:** `upgrade` scaffolds the spec alone, and an existing `plan.md` is reported `kept`.
- **R9:** `shown_artifacts()` is shared by `analyze()` and the board.
- **R10/R11:** the builder prompt's plan section is shorter, and the departs-from-plan rule is gone. The approver, arbiter and reviewers read `plan.md` "when there is one". The approver's rollback has a fallback. `checks.md` has a grep for each.
- **R12:** the docs and `.sdlc/setup.json` are updated.
- **R13:** `unfilled_text()` is factored out of `is_unfilled()`, so close and retro share one rule. `spec_line()` writes `plan=` only when it's told, so an old trailer without it reads as unrecorded.

I ran no tests myself.
