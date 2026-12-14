---
id: 374
slug: machine-holds-by-default
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 374 — Hold machine slots per command by default, and close the gaps the trial would have found · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `command_slots()` loses the trial clause and
  `COMMAND_SLOTS_TRIAL`; `BASH_TOOL_RE` makes ` < /dev/null` optional; `_claude()` writes a
  second wrapper, `COMMAND_TIMEOUT_HOOK`, and passes `--settings` with a `PreToolUse` hook on it,
  removed in the same `finally` as the prefix; new `command_timeout_hook()` (the wrapper's text),
  `timeout_input()` (pure) and the `command-timeout` `@command`; `settings_sources()` adds the
  main checkout's pair, deduplicated; new `_settings_files()` shared by `bash_rules()` and new
  `prefix_settings()`; `bash_rules()` names a non-list `allow`/`deny`/`ask`; `_append_wait()`
  writes only into an existing `runs/`. Reuses `main_checkout()`, `bash_timeouts()`,
  `_record_write()`, `FACTORY_SCRIPT`.
- `scripts/sdlc.py`: new `_take_hold()` and `_note_cause()` beside `_take_ticket()`, copies of the
  factory's; `_hand_slot()` notes its cause as it changes and keeps a hold while it holds its
  slots, dropped in its own `finally` (reusing `_drop_ticket()`'s shape for the pair, as a new
  `_drop_hold()`), its `cores` `machine_share()`.
- `tests/conftest.py`: `no_command_slots` stands in `_claude_version` as `lambda: None` in every
  loaded `factory.py` copy (those with `COMMAND_SLOTS_FROM`), and still unsets the prefix.
- `tests/test_machine.py`: `slots_on` stops setting the switch; the `"no trial"` fallback goes;
  `test_a_gate_never_waits_behind_a_thinking_session` and `test_a_fallback_session_has_no_prefix`
  fall back another way; `_tool()` gains `redirect=True`; new tests for R1, R3, R5–R13.
- `tests/fixtures/shell-prefix/` (new): `plain.txt`, `heredoc.txt`, `redirect.txt`,
  `captured.json`, captured with one nested `claude -p` (what ran goes in `notes.md`).
- `tests/test_hand_gate.py`: R14–R16's tests.
- `.sdlc/work/374-machine-holds-by-default/checks.md` (new): *The trial switch is gone*, *The docs
  say per command by default*, *command-timeout has its map entry*.
- `tests/test_gate_queue.py`, and `tests/test_machine.py`'s `_agent_change()`: a folder that waits
  is given a `runs/`, as a factory run's has, since R13 writes a wait row only into one.
- Docs: `plugins/factory/README.md` (*One machine budget*, *Per-command slots*),
  `docs/REFERENCE.md` (*The machine's share*), `docs/FEATURES.md` (`command-run`, new
  `command-timeout`), `docs/CONTRIBUTING.md` (the conftest paragraph),
  `plugins/factory/skills/build/SKILL.md`, `AGENTS.md` (*The factory*).

## Work order

1. **Default on (R1–R3).** Conftest's version stand-in first, then drop the trial from
   `command_slots()`, then the tests that named the switch. Tests: R1–R3's by name.
2. **The regex (R5).** `_tool(redirect=False)`, the two red tests, then the pattern.
3. **The captured scripts (R6).** Capture with a nested `claude -p` and a capture prefix, swap the
   paths for placeholders, the parametrized test.
4. **Settings (R9–R12).** `_settings_files()`, `bash_rules()` on it with R12's check, the main
   checkout's pair, `prefix_settings()` into `command_slots()`. Tests red first.
5. **The timeout hook (R7, R8).** `command-timeout` (pure first, its tests), then the wrapper and
   `--settings` in `_claude()`.
6. **The wait row (R13).** The red test, then `_append_wait()`'s guard.
7. **The hand gate's hold and cause (R14–R16).** Core's copies, `_hand_slot()`, pinning tests.
8. **Docs and checks (R4, R17).** `checks.md` sections, the doc edits, `command-timeout`'s
   FEATURES.md entry.

## Tests

- R1: `test_command_slots_are_on_at_their_version_and_modes` (no switch set).
- R2: `test_command_slots_fall_back_to_the_whole_session_hold` (no `"no trial"`; adds the
  settings-env prefix and the main checkout's rule cases).
- R3: `test_the_suite_never_reads_claudes_version`.
- R4: `checks.md`, *The trial switch is gone*.
- R5: `test_a_heredoc_command_holds_its_slot`, `test_a_redirected_command_holds_its_slot`;
  `test_a_script_that_is_no_bash_call_runs_unheld` still passes.
- R6: `test_the_captured_prefix_scripts_are_held[plain|heredoc|redirect]`.
- R7: `test_a_per_command_session_raises_its_calls_timeouts`,
  `test_a_fallback_session_has_no_timeout_hook`.
- R8: `test_command_timeout_*`.
- R9: `test_a_rule_in_the_main_checkouts_settings_falls_back`.
- R10: `test_every_settings_source_is_read_for_bash_rules`.
- R11: `test_a_settings_env_prefix_falls_back`.
- R12: `test_a_settings_file_is_read_for_bash_rules` (two new cases).
- R13: `test_a_check_on_a_hand_built_change_that_waits_makes_no_runs`.
- R14: `test_the_hand_gates_slots_count_as_used`.
- R15: `test_the_hand_gates_wait_shows_its_cause`.
- R16: `test_the_hold_copies_are_the_factorys`.
- R17: `checks.md`, *The docs say per command by default* and *command-timeout has its map
  entry*. The spec named `tests/test_feature_map.py` for the entry, but that test reads no
  factory `@command`, so a test there would only pin a line: it is an acceptance check instead.

## Rollback

`git revert` undoes it all. Outside the repo: a session's hook wrapper
(`sdlc-factory-command-timeout-<key>.sh`) and a hand gate's hold live in the git common dir only
while their session or gate runs, and are removed on the way out; a killed one's leftover is
harmless (a dead hold is cleared by the factory's `_clear_dead_holds()`, a stray wrapper is
inert) and can be removed with `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-command-timeout-*.sh`.
A `COMMAND_SLOTS_OFF` marker the audit writes under the new default stays after a revert and only
keeps holds whole, as the revert would anyway.
