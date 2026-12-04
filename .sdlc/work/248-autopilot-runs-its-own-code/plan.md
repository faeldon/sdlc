---
id: 248
slug: autopilot-runs-its-own-code
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 248 — Autopilot runs the code it began with · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/autopilot.py`: new `SDLC_OWN`, `FACTORY_OWN` (the R1 directories),
  `own_paths()`, `code_digests()`, `code_changed()`; `hold_causes()` gains the running-code cause
  (reusing `factory.risk_paths()` and the `_changed_paths()` call it already makes); `--begin`
  stores `code` in the state; `run_loop()` checks it beside the cancel file, ending as a cancel
  does through the existing `TRAIN_COMMANDS["cancel"]`; `end_reason()` gives its reason first;
  `preview()`'s `shown` gains one *Budgets* line; `_default_guards()`'s docstring.
- `tests/test_autopilot.py`: the new tests R1–R9 name; the docstring of
  `test_default_guards_hold_the_sensitive_paths` (R7).
- `plugins/factory/README.md`: *What it holds* and the `guards` parenthesis (R9).
- `plugins/factory/skills/autopilot/SKILL.md`: the hold list (R9). The WAIT's question is untouched.
- `AGENTS.md`: the autopilot sentence on `hold_causes()` (R9).

Reused, not re-derived: `factory.risk_paths()` (a trailing `/` means everything under it),
`factory._changed_paths()`, `factory.sdlc_path()` (the sdlc root wherever it is read from),
`factory.FACTORY_ROOT`, `hold()`/`note()` for the record, `TRAIN_COMMANDS["cancel"]`.

## Work order

1. **own_paths (R1).** The two pure tests, then `own_paths()`.
2. **The hold (R2, R3).** `hold_causes()` unit tests, then the in-process loop test with
   `FACTORY_ROOT` patched inside the scratch main and `guards = []`; then the cause in
   `hold_causes()`.
3. **The digests (R4, R6).** `--begin` test, then `code_digests()` and the state's `code`; the
   no-digests test for `code_changed()`.
4. **The end (R5).** The loop test whose hook edits a file under the patched root; then the check
   in `run_loop()` and `end_reason()`.
5. **Preview (R8).** Test, then the `shown` line.
6. **Docs (R9, R7).** Test, then README, SKILL.md, AGENTS.md, the docstrings.

## Tests

- R1: `test_own_paths_are_the_running_plugins_dirs_inside_main`,
  `test_own_paths_are_none_for_a_plugin_read_from_outside` (portable).
- R2: `test_a_change_to_the_running_code_is_held_whatever_the_guards`,
  `test_a_change_outside_the_running_code_is_not_held_for_it`.
- R3: `test_a_run_never_lands_the_code_it_runs`.
- R4: `test_begin_fixes_the_running_codes_digests`.
- R5: `test_a_run_ends_when_its_code_changes_under_it`.
- R6: `test_a_run_begun_without_digests_runs_as_before`.
- R7: the existing `tests/test_autopilot.py`, unchanged but for one docstring.
- R8: `test_preview_names_the_code_the_run_never_lands`, `test_the_skill_quotes_the_preview_question`.
- R9: `test_the_docs_hold_the_running_code_whatever_the_guards`.

Departure from the spec's letter: `code_digests()` skips `__pycache__/` and `*.pyc`, which Python
writes beside `scripts/` whenever a step loads a module; hashing them would end every run at its
first step. They are bytecode of the sources already hashed, and gitignored.

As built: `run_loop()` reads the digests on every pass of the loop (each follows a finished step,
the first pass or a park's slice), a superset of R5's two points, at the cost of hashing a few
hundred files per pass. It clears `code_changed` as `--run` starts and reads it again, so a
resumed run on changed code ends at once. The preview's line is a helper, `own_line()`. A change's
cause reads `touches the code this run runs: <paths> (held whatever guards says: a run never lands
the code it runs)`.

## Rollback

`git revert` covers everything. The only data written outside the tree is the `code` key in a run's
`AUTOPILOT_STATE`, which the old code ignores (it reads named keys only), so a reverted loop
resumes such a run as today.
