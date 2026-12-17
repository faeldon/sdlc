---
id: 428
slug: output-checks-replace-the-user-only-guard
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 428 — Output checks and a plain-request consent replace the user-only guard · plan

> Written by the factory's builder after reading the code: what changes, in what order, what
> proves each requirement, and what a revert leaves behind.

## Files to change

- `scripts/sdlc.py`: `artifact_gaps()`, `GAP_STEPS`, `gap_step()`, `gap_lines()`,
  `prompt_lines()`; section bodies read with the `_section()` the issue renderer already has
  (fence-aware, heading by name), so `_nit_section()` stays as it is; `entry_problems()` (built from per-entry helpers `_nit_problems()` and
  `_bug_problems()` that `nit_entries()` and `bug_entries()` now call too, with
  `priority_problems()`, `entry_issues()`, the duplicate-id count and a description line);
  `cmd_sync()`, `cmd_ship()`, `_inbox_commit()` and `analyze()` call them; `ASK_RULES`, the
  `readiness` `ask` block and `uninstall_plan()`/`cmd_uninstall()` reading `permissions.ask`.
- `scripts/closing.py`: `_close_refusals()` runs `artifact_gaps(at="ship")` and the held
  entries' `entry_problems()` only for a shipped change not yet landed; close's `measure` sets
  `summary["by_hand"]` from the events.
- `scripts/metrics.py`: `STEP_RUN_RE`, `STEP_STAGES`, `TEXT_COMMAND_RE` and `MESSAGE_RE` moved
  from `guard.py`; a running active-skill state in `read_events()` emitting `step` events;
  `BY_HAND_OPENERS`, `by_hand()`; `trailers()` writes `Sdlc-ByHand`; `parse_trailers()` reads
  `by_hand`; the docstring's contract gains both.
- `scripts/retro.py`: `bugs_retro()`'s window rate gains `by_hand`; `process_views()` gains
  `by_hand`; the Quality section's escapes text gains the by-hand table.
- `scripts/guard.py` (removed), `hooks/hooks.json` (PreToolUse entry gone, description one hook).
- `skills/setup/SKILL.md`, `skills/setup/drafts.md`: the hook sentence goes; the `ask` rule is
  offered as its own question, default no.
- `skills/uninstall/SKILL.md`, if its text names only `allow`.
- Docs: `guide/process.md` (*Confirm before write*), `docs/REFERENCE.md` (*Output checks*, one
  hook), `AGENTS.md` (guard paragraph, *Modules loaded by path* clause, *Updates* says one hook),
  `docs/CONTRIBUTING.md` (guard row), `docs/FEATURES.md` (guard entry out; output checks and
  `Sdlc-ByHand` in), `.sdlc/setup.json` (rerecorded).
- Tests: `tests/test_output_checks.py` (new), `tests/test_guard.py` (removed),
  `tests/test_windows.py` (no `guard.py`), `tests/test_skills.py` (hooks pin: SessionStart
  alone), `tests/test_metrics.py` (step events, `by_hand`, trailer round trip; docstring that
  named `test_guard.py`), `tests/test_retro.py` (splits), `tests/test_sdlc.py` or the readiness
  and uninstall tests (the `ask` block), and every helper that writes an intent then runs `sync`,
  `ship` or `close`, through a shared helper in `tests/`.
- `.sdlc/work/428-…/checks.md` (new): **No guard left**, **Consent and output checks
  documented**.

## Work order

1. **Intent gaps (R1, R9).** `_section()`, `GAP_STEPS`, `artifact_gaps()` for the intent alone;
   tests on a full intent and each field removed; the `GAP_STEPS` test.
2. **Spec and plan gaps (R2).** The Tier 2 part of `artifact_gaps()`, with the factory's
   plan-in-progress exemption; tests.
3. **`sync`, `ship`, `vet` (R3, R4, R7).** Wire each; tests. Then run the suite and move every
   test fixture that now refuses to the shared well-formed intent (R8), and the R8 tests on
   autopilot's and the factory's intents.
4. **Register entries (R6).** `entry_problems()` from the per-entry readers; `_inbox_commit()`
   checks added and changed entries; tests; fix fixtures that file thin entries.
5. **Close (R5).** Before-merge check on a shipped change; tests for refusal, resumed close,
   dropped close.
6. **Metrics (R12, R13).** `step` events with the active skill, `by_hand()`, the trailer, the
   parse; close sets `summary["by_hand"]`; tests.
7. **Retro (R14).** The by-hand splits and the table; tests.
8. **Setup's `ask` rule (R15).** `ASK_RULES`, readiness block, setup's drafts question,
   uninstall; tests.
9. **Remove the guard, update the docs (R10, R11).** Delete files, hooks pin, docs, `checks.md`,
   `sdlc.py record`.

## Tests

- R1: `test_output_checks.py::test_full_intent_has_no_gap`, `test_each_intent_field_is_one_gap`
  (parametrised, words asserted), `test_scaffold_line_left_is_a_gap`; portable.
- R2: `test_tier2_spec_gaps`, `test_tier2_plan_gaps`, `test_factory_plan_in_progress_is_exempt`,
  `test_spec_writer_spec_passes`.
- R3: `test_sync_refuses_without_serves_and_calls_no_tracker` (fake tracker), and with no tracker.
- R4: `test_ship_refuses_without_origin_and_writes_nothing`.
- R5: `test_close_refuses_an_incomplete_change_before_merge`, `test_close_resumed_after_merge`,
  `test_close_of_a_dropped_change_is_not_checked`.
- R6: `test_inbox_commit_refuses_bug_without_severity`, `…_nit_without_raised_by`,
  `…_old_broken_entry_does_not_block`.
- R7: `test_vet_reports_gaps`.
- R8: `tests/test_evals.py` as it stands; `test_autopilot_and_factory_intents_have_no_gap`;
  `tests/test_adoption.py` as it stands, its intent in `/sdlc:intent`'s shape.
- R9: `test_gap_steps_name_real_skill_steps`.
- R10: `test_sdlc_loads_nothing_from_plugins` pins SessionStart alone; `checks.md` **No guard
  left**.
- R11: `checks.md` **Consent and output checks documented**; `tests/test_feature_map.py`;
  `sdlc.py drift` in the gate.
- R12: `test_metrics.py::test_step_inside_skill`, `…_no_skill`, `…_after_other_command`,
  `…_factory_role_has_no_step`.
- R13: `test_by_hand_stages`, `test_by_hand_trailer_round_trip` (both values and absent), coverage
  `none` leaves it out.
- R14: `test_retro.py` split tests and an all-unrecorded window.
- R15: readiness `ask` block present and absent, `complete` unchanged; uninstall removes it.

## Departures from the spec, as built

- `_section()` already existed (the issue renderer's, fence-aware): reused rather than
  generalising `_nit_section()`, which keeps its own reading for its pinned factory copy.
- `BY_HAND_OPENERS` counts `sdlc:drop` as a skill that runs `close`, since `/sdlc:drop` runs
  `sdlc.py close` to record a drop (raised as a default decision).
- `process.by_hand` is `{"stages": {intent, design, ship, close}, "recorded": n, "unrecorded": n}`,
  so the unrecorded count stands beside the per-stage counts.
- R2's spec-writer fixture is a neutral spec in the spec-writer's shape
  (`tests/fixtures/output-checks/spec-writer-spec.md`), not this change's own spec, which names
  the guard and would fail **No guard left**.
- The eval fixtures' four intents gain `origin: self`, the line `/sdlc:intent` writes today.

## Rollback

`git revert` restores the guard and removes the checks. Nothing is written outside the repo by the
change itself. A host whose setup wrote the `ask` rule keeps it in `.claude/settings.json` after a
revert; `/sdlc:uninstall` (or deleting the one `permissions.ask` line) removes it. `Close` commits
already carrying `Sdlc-ByHand` keep it; an older reader ignores the unknown key
(`parse_trailers()` stores any key).
