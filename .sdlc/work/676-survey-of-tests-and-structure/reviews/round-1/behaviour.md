VERDICT: PASS

I found nothing to change. The end-to-end path matches the spec's Verification section. The gate record also shows green.

## Notes

- **`survey-skill-says-its-rules`:** I read the section and expect it to pass. I didn't run the check itself (`checks.md` is the landing's to run). To judge it, I ran only its `grep` lines, which are read-only, and all of them matched `skills/survey/SKILL.md`. That file is 5,667 bytes, under the 6,500-byte budget.
- **`pruning-pass-retired`:** I expect it to pass. The skill, docs and scripts no longer say "pruning pass", per the changed files and the diff. I didn't run these lines.
- **Not run:** the person's own run of `/sdlc:survey` with real agent runs, which the spec leaves to them. It would confirm that `Agent(Explore)` spawns without a prompt and that the checkers' verdicts reach the report.
- **Not run:** the suite, which I left to the gate record (`round-1.gate.md`).
- **Not fully checked:** the `survey-report` file is made in the main checkout (the path `.sdlc/reports/survey-2026-12-30-1.md`), so I didn't confirm from the worktree that `.sdlc/reports/` ignores itself. The command itself printed the right path and exited 0.

## Evidence

I ran `scripts/sdlc.py survey` and `survey --unit lines` in the worktree, then `survey-report`. I compared `git status --short` before and after, and the two were identical, so nothing was written.

- **Report:** `survey` printed the report date 2026-12-24, 6 days old, with its path `.sdlc/retros/2026-12-24.md`.
- **Cost and tests:** `cost.tests` said "unmeasured… set retro.test_times to time them", as the spec expects. `tests` listed three drifted test files with their `loads` lists, and `harness` was true.
- **Without `--unit`:**
  - `code` was empty and `ranked_by` was null.
  - `units` listed `commits` and `lines`, 96 rows each.
  - `other` held the non-`path::symbol` rows ("comment density", "narration share").
- **With `--unit lines`:**
  - Three units were ranked: `factory.py::cmd_agent`, `factory.py::_task_prompt` and `run_state.py::loop_state`.
  - Each carried `changes`, `lines_changed`, `lines`, `co_change` and `paid_by`.
- **Question and preview:**
  - The question read "Survey 3 test files (…) and the test harness, 3 code units by lines (…), at most 14 agent runs? (yes / change the scope / no)".
  - 14 is twice 3 clusters + 3 units + 1 harness reader (7).
  - The preview listed the report, its age and the drifted test files.
- **`survey-report`:** it printed `{"report": ".sdlc/reports/survey-2026-12-30-1.md"}` and exited 0.
