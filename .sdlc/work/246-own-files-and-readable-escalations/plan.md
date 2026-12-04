---
id: 246
slug: own-files-and-readable-escalations
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 246 — Ship stages only the change's own files, and an escalation always shows its reasons · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: a new `_own_untracked(tree, path)` beside `_status_entries()`, splitting the
  `??` entries into *own* (under the change's folder, or `.sdlc/<STATE_FILES>`) and *unclaimed*;
  `cmd_ship()` takes `add` and refuses an unclaimed path neither flag names (R2) and a bad `--add`
  (R3), with the `--leave` checks, before `stamp_shipped`; `_stage_change(tree, leave, add)`
  stages tracked entries, *own* and `add`, never an unclaimed path otherwise (R1, R4); `cli_ship`
  gains a repeatable `--add`; `cmd_preflight()` gains the `untracked` part (R5). Reuses
  `_status_entries()`, `work_rel()`-free folder paths via `relative_to(tree)`, `STATE_FILES`,
  `HOST_DIR`.
- `plugins/factory/scripts/landing.py`: a new `_ship_args(root, folder)` giving ship's flags and
  `left` from the `??` entries (its own `_status_entries()`), a copy `STATE_FILES`, and
  `factory.read_snapshot(folder, factory.build_round(folder))`; both `_sdlc(["ship", ...])` calls
  use it, and refuse through `_land_refused()` when unclaimed paths stand and no snapshot does
  (R7, R8); `out["left"]`.
- `plugins/factory/scripts/factory.py`: `WRAPPED_RE` and `unwrapped(line)`, applied before
  `REASON_RE` in `escalation_reasons()` and before `ESCALATED_RE` in `approver_weighing()` (R9,
  R10); the regexes themselves and their group numbers are unchanged. `NO_REASON`, the problem
  text; `PROMPT_PARTS["mend"]` gains `reason`; `_mend` prompt for the approver picks it.
- `scripts/factory_records.py`: copies of `WRAPPED_RE` and `unwrapped()`, used in `reasons()`
  (R11).
- `plugins/factory/scripts/run_state.py`: `unreasoned(folder, ledger, decision)`, called in
  `loop_state()` after `uncarried()`, its problem in `problems` and `mendable["approver"]` (R12).
- `plugins/factory/prompts/mend.md`: a `## reason` part, the approver's mend for `NO_REASON`.
- `skills/ship/SKILL.md`, `skills/ship/behaviour.md`: Step 0 reads `preflight`'s `untracked`, Step
  6 passes `--add`/`--leave`, no sentence says ship stages everything uncommitted (R6).
- Tests: `tests/test_sdlc.py` (R1–R4), `tests/test_preflight.py` (R5), `tests/test_skills.py` (R6),
  `tests/test_land.py` (R7, R8), `tests/test_factory_decisions.py` (R9, R10), `tests/test_metrics.py`
  and `tests/test_modules.py` (R11 pins, `STATE_FILES` copy pin), `tests/test_factory_loop.py`
  (R12). Existing tests that ship with an untracked file outside the folder get `--add` where they
  mean it.
- Docs: `docs/REFERENCE.md` (preflight's `untracked`, ship's `--add`/`--leave`) and
  `plugins/factory/skills/land/SKILL.md` (the landing's `left`, its refusal with no snapshot); the
  factory README says nothing of ship's staging, so it is untouched.
- `tests/test_prompts.py` and `tests/prompts/mend-reason.txt` (new): the golden case for the new
  `mend.md` part, which `test_every_prompt_part_is_rendered` requires.
- Fixtures that shipped a new file unnamed now pass `--add` (`tests/test_adoption.py`,
  `tests/test_archive.py`'s `_ship_all()`, `tests/test_register_lands.py`, `tests/test_train.py`;
  `tests/test_findings.py` tracks its file), and `tests/test_land.py`'s `_resnap()` snapshots a
  build after it writes its files, as a real round does.

## Work order

1. **Readable backticked reasons (R9–R11).** `unwrapped()` + `WRAPPED_RE` in `factory.py` and
   `factory_records.py`; tests for both wrapped forms in `escalation_reasons()`,
   `approver_weighing()`, `decisions` filing the look line, and the pin.
2. **The backstop (R12).** `NO_REASON`, `unreasoned()`, the mend part; the two loop tests.
3. **Ship by hand (R1–R4).** `_own_untracked()`, `--add`, the refusals and staging; the four ship
   tests; fix existing ship tests that relied on untracked files being staged.
4. **Preflight and the skill (R5, R6).** The `untracked` part; the skill's prose; the skill test.
5. **The landing (R7, R8).** `_ship_args()` at both ship calls; the two land tests. On the
   `stage: test` path the flags are read before `_set_impact()`, so the no-snapshot refusal comes
   before the landing's first write. A rerun after a failed commit reads `git status` again: the
   build's file is staged by then (`A `), so ship stages it as a tracked edit with no `--add`,
   and the same strays get `--leave`; the rerun test checks that, and the commit it makes.
   Each path is passed joined to its flag (`--add=PATH`, `--leave=PATH`), so a file named like
   an option never stops the landing (round 1's review).

Each step stands alone: 1–2 touch only the factory's reading, 3–4 only core ship, 5 needs 3.

## Tests

- R1 `test_ship_stages_an_untracked_file_only_when_added`; R2
  `test_ship_refuses_an_untracked_file_nothing_claims_before_any_write`; R3
  `test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses` (5 cases); R4
  `test_ship_adds_named_paths_only` (all `tests/test_sdlc.py`).
- R5 `test_preflight_lists_untracked_paths_outside_the_change` (`tests/test_preflight.py`).
- R6 `test_ship_skill_names_untracked_and_add` and the existing rule tests (`tests/test_skills.py`).
- R7, R8 `test_land_commits_the_builds_new_file_and_leaves_a_stray` (with its rerun case),
  `test_land_without_a_snapshot_refuses_an_untracked_path` (`tests/test_land.py`).
- R9 `test_a_backticked_look_line_is_a_reason`; R10 `test_a_backticked_escalated_default_is_weighed`
  (`tests/test_factory_decisions.py`).
- R11: the backticked lines added to `test_sdlcs_reasons_and_newest_round_are_the_factorys`
  (`tests/test_metrics.py`), and `WRAPPED_RE`/`unwrapped` in `RECORD_NAMES`.
- R12 `test_an_escalate_with_no_reason_it_reads_is_a_stop`,
  `test_an_escalate_with_one_look_reason_is_done` (`tests/test_factory_loop.py`).

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, no record format changes (a
`decision.md` is read more widely, never rewritten), and `--add` is a new flag no stored file
names. A ledger `decisions` filed from a backticked line during the change's life stays filed;
that is the bug's fix, not data to undo.
