---
id: 308
slug: ready-wait-cleared
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 308 — A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/metrics.py`: `READY_CAUSES`, `ready_split()` (new, pure); `lead_trailer(lead, source,
  split=None)` writes `wait_*` after `ready_wait=`. `parse_trailers()` already reads every
  `k=v` of `Sdlc-Lead` into `lead`, so it needs no change. Docstring's `Sdlc-Lead` paragraph.
- `scripts/factory_records.py`: `READY_WAITS` (`runs/ready-waits.jsonl`) and `TRAIN_LOG`
  (`sdlc-factory-trains.jsonl`), each under `factory.py`'s name; `ready_waits(text)` and
  `train_spans(text, closed)` readers, reusing `_json_rows()` and `_run_time()`.
- `scripts/closing.py`: `_lead_marks()` unchanged; new `_ready_split()` gathers the four causes
  (branch's `ready-waits.jsonl` via `_git show`, `answer` events, the train log in the git
  common dir from core's `sdlc._ledger_dir(main)`, `read_gate_attempts()` of the branch's
  `build/gate.md`), and
  `_lead_line()` passes it to `lead_trailer()` for a factory change with a ready mark and events.
- `scripts/retro.py`: `lead_view()` adds `ready_causes`; `_lead_text()` one sentence.
- `plugins/factory/scripts/factory.py`: `TRAIN_LOG`, `READY_WAITS`; `accept_build()` hashes at
  `stage: build` too, and at `stage: shipped` while the landing's commit failed (round 6); `cmd_accept()`'s run-and-record body moved into `_accept_attempt()` and
  `_write_accept()` (which also writes a held attempt, `Held: <why>`, and `precheck`'s
  `PRECHECK_BY` line, so `factory_records.landing_accepts()` leaves its attempts out of the
  retrospective's accept stops), shared with `precheck`;
  the `precheck` CLI entry, calling `landing.cmd_precheck()`; `STEPS` and `HELP_ORDER` gain
  `precheck`; `run_clauses()` gains the precheck clause.
- `plugins/factory/scripts/landing.py` also holds `cmd_precheck()` itself: it calls
  `_checks_now()` and `read_only_command()`, which `tests/test_modules.py` keeps in the landing's
  module, so it sits beside `_accept_state()` and joins `LANDING_NAMES`.
- `plugins/factory/scripts/landing.py`: `_log_train()`; `_train_begin()` logs its `began`;
  `write_train(root, None)` logs the end of the train it removes (covers `done` and `--stop`);
  `land_parts()` marks each check `passed`, `land_shown()` says so, `land_question()` words
  the passed clause.
- `plugins/factory/scripts/run_state.py`: `prechecked()` (git and files only) and
  `loop_state()` naming `precheck` before `handback`; docstring's "reads no state file but…".
- `plugins/factory/scripts/autopilot.py`: `AUTOPILOT_STEPS["precheck"]`; `land_batch()` skips
  `accept` on a current `PASS`.
- `plugins/factory/skills/build/SKILL.md`: the `precheck` rule, step, refusal, Step 4 words, the
  quoted question.
- `plugins/factory/skills/land/SKILL.md`: Step 3 runs `accept` only for checks not `passed`;
  the quoted question's passed clause.
- `plugins/factory/README.md`: the loop's states table row for `precheck`; *Mechanism*'s step
  list and its checks sentence.
- `docs/FEATURES.md`, `docs/REFERENCE.md` (*Metrics*), `AGENTS.md` (verdicts' reads, the factory
  files core reads, the build's unattended checks).
- Tests: `tests/test_metrics.py`, `tests/test_archive.py`, `tests/test_retro.py`,
  `tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`,
  `tests/test_factory_loop.py`, `tests/test_modules.py`, `tests/test_factory_depth.py` and
  `tests/test_skills.py` (the question they quote).

## Work order

1. **Split the wait (R1, R2).** `ready_split()` and the trailer's fields, with their tests.
2. **The train log (R4).** Constants in both scripts, the log writes in landing, the reader in
   `factory_records`; the train test and the pin.
3. **Close writes the split (R3).** `_ready_split()` in closing, wired into `_lead_line()`; the
   two archive tests.
4. **The retrospective's shares (R5).**
5. **A build-time record stays current (R6).** `accept_build()`.
6. **`precheck` (R7).** The shared attempt writer, the command, the three tests.
7. **`verdicts` names it (R8),** `STEPS`, README table row.
8. **The build skill and its question (R9).**
9. **Autopilot (R10).**
10. **The landing reads a passed record (R11, R12)** and the land skill's Step 3.
    Round 3 (D3 decided: drop it when the checks passed): `land_signals()` counts only the checks
    `land_parts()` didn't mark `passed`, so a batch whose checks all passed on the build as it
    stands carries no `checks` signal and may approve itself; the land skill's signal list,
    REFERENCE.md, the factory README and AGENTS.md say so. Round 4: `land_parts()` marks a
    check `passed` only on a vouched accept record, and also for a change shipped whose landing
    commit failed (`_shipped_uncommitted()`), whose checks passed before ship stamped it, so an
    `auto` landing's rerun commits. Round 5: that shipped case holds only while the latest
    attempt is still `PASS` (`_accept_state(..., settled=True)`), so a failed `accept` after the
    refused commit leaves the checks unpassed (R12). Round 6 (decision-2, a new approach):
    that branch and `_shipped_uncommitted()` are gone. Instead `accept_build()` keeps giving the
    uncommitted digest while ship has stamped the change and `_commit_failed()` holds (moved
    from `landing.py` into `factory.py`, since both now call it: `tests/test_modules.py`),
    so a refused commit's `PASS` is matched on the build and `checks.md` as they stand, like any
    other: ship writes only inside the change's folder, which the digest leaves out, so an
    unedited rerun still matches and commits `by=auto`, and an edit since leaves the checks
    unpassed with no `accept` run.
11. **Docs (R13)**, then the gate through `factory.py check 308`.

## Tests

- R1: `test_ready_split_parts_sum_to_ready_wait` (`tests/test_metrics.py`).
- R2: `test_lead_trailer_writes_the_split_after_ready_wait`; existing `Sdlc-Lead` tests unchanged.
- R3: `test_close_splits_a_factory_changes_ready_wait`, `test_no_split_without_events_or_by_hand`
  (`tests/test_archive.py`), calling `closing._lead_line()` with events.
- R4: `test_train_begin_and_end_are_logged` (`tests/test_train.py`); `TRAIN_LOG` and
  `READY_WAITS` pinned as shared names (`tests/test_modules.py`).
- R5: `test_ready_causes_share_only_changes_with_the_split` (`tests/test_retro.py`).
- R6: `test_a_pass_recorded_at_build_is_current_at_test` (`tests/test_land.py`); round 6:
  `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed`, and
  `test_an_auto_landing_with_passed_checks_commits_on_rerun` still green.
- R7: `test_precheck_runs_read_only_checks_and_marks_no_landing`,
  `test_precheck_holds_a_check_off_the_list`, `test_precheck_refuses_outside_stage_build`.
- R8: `test_verdicts_names_precheck_before_handback` (`tests/test_factory_loop.py`), and the
  existing STEPS/README pin.
- R9: `test_build_question_names_the_precheck`; `tests/test_skills.py`'s rule checks.
- R10: `test_autopilot_takes_precheck`, `test_land_batch_skips_a_current_pass`.
- R11: `test_land_question_says_checks_passed`.
- R12: `test_a_failed_held_or_stale_precheck_lands_as_today`.
- D3: `test_checks_passed_on_the_build_as_it_stands_are_no_signal`,
  `test_an_auto_landing_with_passed_checks_commits_on_rerun`, `test_an_unvouched_pass_is_not_passed`,
  `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed`
  (`tests/test_land.py`).
- R13: `tests/test_feature_map.py`, `tests/test_factory_docs.py`.

## Rollback

`git revert` covers the code and docs. Not covered: rows already appended to
`sdlc-factory-trains.jsonl` in a host's git common dir (inert once reverted; remove with
`rm "$(git rev-parse --git-common-dir)/sdlc-factory-trains.jsonl"`), `runs/ready-waits.jsonl` and
held/passed attempts in changes' `build/land-accept.md` (read as today's accept records; a held
attempt reads as no verdict), and `wait_*` fields on `Close` commits already made, which history
keeps and readers without this change ignore.
