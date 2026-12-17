---
id: 431
slug: harness-snapshot-and-built-ins-evaluated-before-adopted
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 431 — The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `_reports_dir(home)` factored out of `_case_run_dir()` (same `.gitignore`);
  `_plugin_rows(home)` factored out of `plugin_installs()`, which filters it unchanged; the
  `harness` command (`--probe`) registered beside `hosts`, calling `retro.cmd_harness()`.
- `scripts/retro.py`: a new section beside *the hosts*: `cmd_harness()` and its readers
  (`_harness_version()`, `_help_blocks()`, `_harness_plugins()`, `_probe_session()`,
  `_session_parts()`, `_user_names()`), `HARNESS_PROBE_TIMEOUT`, `HARNESS_KINDS`;
  `harness_figures(home)` (pure but for file reads), `overlap_markers(text)`, `_harness_text()`;
  `report_figures()` gains `harness`, `retro()` returns it, its problems join `problems`;
  `_coverage_lines()` takes `harness` and appends its line after *What changed underneath*,
  both callers passing `figures["harness"]`.
- `tests/fixtures/harness-init.jsonl` (new): the init event the person recorded (R1 direction,
  the main checkout's `.sdlc/reports/captures/claude-init-2.1.351.jsonl`), neutralised: `cwd`,
  `session_id`, `uuid`, socket and memory paths, MCP server names, plugin rows and every
  plugin-prefixed command or skill replaced by neutral values; built-in names kept as recorded.
- `tests/fixtures/harness-help.txt` (new): a `claude --help` in Commander's layout.
- `tests/test_harness.py` (new): R1–R7, R10, R19's portable readers.
- `tests/test_retro.py`: R9, R11, R13, R14 (the figure and the report line).
- `tests/test_feature_map.py`: R12 `test_every_overlap_marker_parses`.
- `tests/test_skills.py`: R8 `test_no_skill_or_gate_runs_harness`.
- `docs/FEATURES.md`: the marker in the intro, `harness snapshot` and `overlap marker` entries,
  the R18 markers.
- `docs/REFERENCE.md` *Retrospectives*: `harness`, `--probe`, the snapshot, the figure, the
  marker grammar; the guard's list of commands no skill runs gains `harness`.
- `guide/process.md` *The retro loop*: the **What Claude Code adds** paragraph; then
  `sdlc.py record` rewrites `.sdlc/setup.json`.
- `skills/retro/SKILL.md`: Step 0's `harness` part, the direction pass's evaluate seeds with
  `Evaluates:`, Step 7's nudge. No new rule.
- `AGENTS.md` *Retrospectives*: one clause on `harness`, like `hosts`.
- `.sdlc/work/431-…/checks.md` (new): the four acceptance checks R15–R18 name.

### Where the build departs from the spec's design

- `BODY_KEYS` in `sdlc.py` gains `Evaluates`: the spec's assumption that `parse_entries()` keeps
  any `Key: value` doesn't hold (the keys are a closed list), so without it the line would land
  in `text` and never match (raised as a default).
- `harness_figures(home)` takes no `cfg` and returns `(figures, problems)`; `report_figures()`
  adds the problems to its own. The figure also carries `probed` (`newest`, `before`: the dates
  of the two snapshots with a session), so the session kinds' pair is visible.
- The probe is one `subprocess.run` with `HARNESS_PROBE_TIMEOUT`, its stdout then read line by
  line for the first init event, rather than a stream read live: the same call and timeout,
  and portable without a reader thread.
- The readers are named `help_parts()` and `session_parts()` (public, tested directly).
- R9's and R13–R14's tests in `tests/test_retro.py` are not marked `portable`: that file's
  `_git`/`_repo` helpers name no encoding (`test_windows.py` refuses them). The pure reader's
  portable test is `tests/test_harness.py::test_the_snapshot_diff_reads_files_alone`, and R12's
  parse test sits in the portable `tests/test_feature_map.py`.
- `sdlc.py record` is refused to the builder by the user-only guard (a step of `/sdlc:setup`), so
  `.sdlc/setup.json` is not re-recorded here (raised as a blocking decision).

## Work order

1. **Snapshot, bare.** Red: `test_harness_records_version_commands_flags_and_plugins`,
   `test_harness_without_claude_writes_nothing`, `test_a_part_harness_cant_read_is_null_with_its_reason`,
   `test_harness_runs_no_session_without_probe`, `test_the_snapshot_leaves_the_checkout_clean`
   against a stand-in `claude` script on `PATH`. Green: `_reports_dir`, `_plugin_rows`,
   `cmd_harness` without the probe, the command's registration.
2. **The probe.** Red: `test_the_probe_keeps_only_built_ins`, `test_the_snapshot_holds_no_path_or_account_detail`,
   `test_a_bare_rerun_keeps_the_days_probe`. Green: `_probe_session`, `_session_parts`,
   `_user_names`, the day's carry-over.
3. **The diff.** Red: R9's four tests and R10's. Green: `harness_figures()` without overlaps,
   wired into `report_figures()`/`retro()`.
4. **Overlaps and wraps.** Red: R12's parse tests in `test_harness.py` (portable), R13 and R14's
   tests. Green: `overlap_markers()`, the overlaps and wraps in `harness_figures()`.
5. **The report line.** Red: `test_the_report_names_built_ins_and_no_plugin`. Green:
   `_harness_text()`, `_coverage_lines()`.
6. **Gate test.** `test_no_skill_or_gate_runs_harness` (R8).
7. **Docs.** FEATURES (markers, entries; `test_every_overlap_marker_parses`), REFERENCE, guide
   (then `record`), retro skill, AGENTS.md, `checks.md`.

## Tests

- R1: `test_harness_records_version_commands_flags_and_plugins`
- R2: `test_a_part_harness_cant_read_is_null_with_its_reason`, `test_harness_without_claude_writes_nothing`
- R3: `test_harness_runs_no_session_without_probe`
- R4: `test_the_probe_keeps_only_built_ins` (the fixture), plus the probe's argv and cwd checked there
- R5: `test_the_snapshot_holds_no_path_or_account_detail`
- R6: `test_a_bare_rerun_keeps_the_days_probe`
- R7: `test_the_snapshot_leaves_the_checkout_clean`
- R8: `tests/test_skills.py::test_no_skill_or_gate_runs_harness`
- R9: `tests/test_retro.py::test_retro_diffs_the_two_newest_snapshots`, `test_no_snapshot_is_unmeasured`,
  `test_a_kind_missing_on_one_side_is_unmeasured_not_appeared`, `test_an_unreadable_snapshot_is_a_problem`
- R10: `test_the_retro_reads_snapshots_and_runs_no_claude`
- R11: `test_the_report_names_built_ins_and_no_plugin`
- R12: `tests/test_feature_map.py::test_every_overlap_marker_parses`
- R13: `test_an_overlap_present_proposes_one_evaluate_seed`, `test_a_built_in_no_feature_marks_proposes_nothing`,
  `test_an_absent_or_unmeasured_overlap_proposes_nothing`, `test_an_overlap_already_seeded_is_not_proposed_again`,
  `test_overlaps_are_unmeasured_in_a_host`
- R14: `test_each_wrap_is_listed_with_its_presence`
- R15–R18: `checks.md` sections; R16/R17 also `./check.sh` (drift, the feature map)
- R19: `tests/test_windows.py` as it stands; the pure readers' tests marked `portable`

## Rollback

`git revert` undoes all of it. What it doesn't: the snapshots `harness` wrote under
`.sdlc/reports/` in a main checkout, which are ignored and never committed (`rm
.sdlc/reports/harness-*.json`), and any evaluate seed a retrospective filed in the register
(retired through `/sdlc:idea` or the register as any seed is). A probe's cost is spent.
