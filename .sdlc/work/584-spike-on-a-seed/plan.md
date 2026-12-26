---
id: 584
slug: spike-on-a-seed
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 584 — A spike on a seed, run just before its spec · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/metrics.py`: new pure `branch_figures(dirs, branch, since)` beside `read_events()`,
  reusing `_lines()`, `_ts()`, `_usage()`, `_minutes()` and the `<session>/subagents/agent-*.jsonl`
  + `.meta.json` shape `_subagent()` reads; `spike()` gains `seeded=` (the `seed*` keys).
- `scripts/run_records.py`: `SPIKES` (`.sdlc/reports/spikes`), `SPIKE_ROWS`
  (`runs/spike.jsonl`), `SPIKE_ROW_KEYS`, and `spike_rows(text)`, the one reader of a row file.
- `scripts/closing.py`: `measure_change()`'s `finish()` reads the branch's `runs/spike.jsonl`
  through `spike_rows()` and passes it to `metrics.spike(..., seeded=rows)`.
- `scripts/sdlc.py`: `branch-figures <branch> --since <stamp>`, read-only, behind
  `metrics.transcripts`, over `_project_dirs()`; not in `READ_ONLY` (the factory runs it).
- `plugins/factory/scripts/factory.py`: `spike` command (`cmd_spike()` and its helpers), in
  `HELP_ORDER` after `open-seed`; reuses `main_checkout()`, `_location_refusals()`,
  `_seed_items()`, `entry_text()`, `seed_ids()`, `filed_notes()`, `register_on_issues()`,
  `autopilot_running()`, `AGENT_SESSION_ENV`, `_base_check()`, `_run_check()`,
  `machine_pool.machine_slots()`, `_reports()`, `_sdlc()`, `worktrees()`,
  `run_records.joined_notes()`. `cmd_seed()` refuses an id with a spike (R14); `cmd_open_seed()`
  carries the rows (R15). Module docstring names `spike`'s writes.
- `plugins/factory/skills/spike/SKILL.md` (new): the skill, one WAIT.
- `tests/test_factory_spike.py` (new): R2–R12.
- `tests/test_metrics.py`: R13 (`branch_figures`, the `branch-figures` command), R16
  (`spike(seeded=)`, close's reading of the branch's rows).
- `tests/test_factory_seed.py`: R14, R15 (beside the open-seed helpers they reuse, rather than in
  the spike's file as first planned); `NOTES_CODE` gains `_spike_brief`, `_spike_question` and
  `_spike_append`, the spike's readers and writer of the notes.
- `tests/test_skills.py`: `GATED`, `READS_CONFIG`, `PREVIEW_NAMES`, `test_skills_were_found`, and
  `test_only_close_and_drop_leave_the_worktree` lets the spike leave its own throwaway checkout
  (R1 has it exit its worktree).
- `docs/FEATURES.md`, `docs/PROCESS.md`: the skill and the `Sdlc-Spike` seed keys (R17).
- `plugins/factory/README.md`, `docs/REFERENCE.md`, `guide/process.md` (+ `sdlc.py record`, which
  rewrites `.sdlc/setup.json`), `AGENTS.md`: R17's prose; `.sdlc/work/584-spike-on-a-seed/checks.md`
  (new): *The spike is documented*.

## Work order

1. **The figures, pure.** `metrics.branch_figures()` with its three transcript tests (R13), then
   `spike(seeded=)` and its key tests (R16 metrics half), `run_records.spike_rows()`.
2. **Close reads the rows.** `closing.measure_change()` passes the rows; a test that a branch with
   `runs/spike.jsonl` gets the seed keys from history, and one with none gets what it got before.
3. **`sdlc.py branch-figures`.** The command over (1), its null-with-why cases.
4. **`factory.py spike`: state, begin, refusals.** `spike <id>` (R3), `--begin` (R4, R5), the
   readers that pass it by (R6).
5. **`--question` and `--end`/`--discard`** (R8–R12), the row through `branch-figures`.
6. **`--check`** (R7) through the pool.
7. **Seed and open-seed** (R14, R15).
8. **The skill** (R1, R2) and the skills tests' lists.
9. **Docs** (R17): feature map, process map, README, REFERENCE, guide (+ record), AGENTS.md,
   `checks.md`.

## Tests

- R1: `tests/test_skills.py` (`GATED`, `PREVIEW_NAMES`, `READS_CONFIG`, found set) over the new
  skill; the narrow-`allowed-tools` tests cover its rules.
- R2: `test_the_spike_starts_no_session` (skill text, rules) and
  `test_spike_runs_only_git_and_sdlc` (every subprocess argv through begin, question, end, check).
- R3: `test_spike_state_reads_none_open_and_ending`.
- R4: `test_spike_begin_refuses_each_case_writing_nothing` (parametrised).
- R5: `test_spike_begin_makes_the_worktree_on_the_base_tip_and_resumes`.
- R6: `test_a_standing_spike_is_never_a_change`, `test_status_shows_a_spikes_ticket`.
- R7: `test_spike_check_holds_the_pool_and_writes_no_record`,
  `test_spike_check_refuses_without_a_spike_or_a_check`.
- R8: `test_spike_question_previews_the_section_as_appended`,
  `test_spike_question_with_empty_findings_offers_only_an_end`,
  `test_spike_question_refuses_a_heading_outside_a_fence`,
  `test_spike_question_refuses_with_no_open_spike`.
- R9: `test_spike_end_appends_the_section_and_cleans_up`,
  `test_spike_end_finishes_once_however_it_stopped` (stopped after each step in turn), and
  `test_spike_end_refuses_findings_changed_since_the_question`.
- R10: `test_spike_discard_leaves_the_notes`.
- R11: `test_spike_end_keeps_a_branch_with_a_commit`, `test_spike_end_on_a_seed_no_longer_open`.
- R12: `test_a_spike_row_holds_only_names_and_numbers`.
- R13: `tests/test_metrics.py::test_branch_figures_*` (mid-session move, sub-agent, earlier spike,
  and the command over this repo's transcripts).
- R14: `tests/test_factory_seed.py::test_seed_refuses_a_seed_with_a_spike`.
- R15: `tests/test_factory_seed.py::test_open_seed_carries_a_seeds_spike_rows_once`.
- R16: `tests/test_metrics.py::test_a_seeds_spikes_*`, `test_no_seed_rows_change_nothing`,
  `test_close_reports_a_seeds_spikes_from_the_branch`; `test_a_change_without_a_spike_reports_none`
  kept.
- R17: `tests/test_feature_map.py`; `checks.md` *The spike is documented*.
- The CLI: `test_spike_runs_through_the_cli` (the exclusive modes, `--discard` only with `--end`).

## Rollback

`git revert` undoes the code and docs. Not covered: a spike's worktree, branch and
`.sdlc/reports/spikes/<id>/` left standing on a host when the revert lands (remove with
`git worktree remove --force .claude/worktrees/spike-<id>`, `git branch -d sdlc-spike/<id>` and
`rm -r .sdlc/reports/spikes/<id>`); `From a spike` sections already appended to a seed's filed
notes stay (they are prose a person may delete by hand); `Sdlc-Spike` `seed*` keys already on
`Close` commits stay in history, read by nothing after the revert.
