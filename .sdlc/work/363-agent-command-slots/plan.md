---
id: 363
slug: agent-command-slots
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 363 — Charge machine slots for an agent's commands, not its whole session · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

Round 2 rebuilt the mechanism on D6 and D7: `CLAUDE_CODE_SHELL_PREFIX` in place of a `PreToolUse`
hook, so permission rules still match the agent's own command, behind a trial switch until a real
run confirms it, and with D6's fallback on top.

- `plugins/factory/scripts/factory.py`:
  - `machine_slots()` gains `wait` (default `SLOT_WAIT`), the clock its wait gives up on (R7).
  - Constants beside `AGENT_HOLD`: `COMMAND_SLOTS_FROM` (2.1.346, the version the prefix was seen
    working on), `COMMAND_SLOTS_TRIAL` (`SDLC_FACTORY_COMMAND_SLOTS`, the person's trial switch,
    D7), `COMMAND_SLOTS_OFF`, `COMMAND_LOG`, `COMMAND_PREFIX` (the per-session wrapper),
    `SHELL_PREFIX_ENV`, `BASH_TOOL_RE` (the Bash tool's script shape), `COMMAND_WAIT` (300 s),
    `COMMAND_BUSY_EXIT` (75), `BASH_TIMEOUTS`, `COMMAND_SLOTS_MODES` and `MANAGED_SETTINGS`
    (D6), `BASH_RULE_RE`.
  - New `_claude_version()`, `_windows()`, `settings_sources()` and `bash_rules()` (D6),
    `command_slots()` (R1), `command_prefix()` (R3, the wrapper's text), `bash_timeouts()`
    (R7), `ran_shell_calls()` and `command_audit()` (R11), `_agent_shell()` (the Bash tool's
    shell, bash or zsh), `command_hold()` (R5), `_run_unheld()` (a hook's or an MCP server's
    script through the prefix).
  - `agent_hold()`: with a plan, it enters `machine_slots(..., held=weight)`, so it takes nothing
    and waits for nothing, but still writes the session's use row, at weight 0.
  - `_claude()`: with a plan, it writes the session's wrapper in the git common dir and starts
    `claude` with `CLAUDE_CODE_SHELL_PREFIX` naming it and the Bash timeouts raised; the argv is
    unchanged. It audits the stream, keeps the note in `AGENT_HOLD["note"]`, and removes the
    wrapper and the log.
  - `child_env()` leaves a session's own wrapper out of every child's environment, a host's own
    prefix kept.
  - `cmd_agent()`: the UI path holds `ui-agent` around `shots()` alone when the plan is on
    (R10), and its output carries the audit's `note` (R11), as `cmd_autopilot_agent()`'s and
    `cmd_seed_spec()`'s do.
  - New `@command` `command-run`; `command-hook` is gone.
- `scripts/sdlc.py`, `scripts/factory_records.py`: no change (R12).
- `tests/conftest.py`: an autouse fixture unsets the trial switch and `CLAUDE_CODE_SHELL_PREFIX`.
- `tests/test_machine.py`: R1–R11 tests, in a section of their own at the end.
- `tests/test_gate_queue.py`: `test_the_board_counts_a_commands_hold` (R12).
- `tests/test_modules.py`: `cmd_command_run` joins `SHARED_CHILDREN`.
- Docs (R13): `AGENTS.md`, `plugins/factory/README.md` (*One machine budget*, a new
  *Per-command slots*, the queue, the use rows, `check`, `child_env()`), `docs/REFERENCE.md`,
  `docs/FEATURES.md` (`command-run`), `docs/CONTRIBUTING.md`, the build skill's `SKILL.md`, and
  the docstrings of `step_weight()`, `agent_hold()`, `_claude()` and `child_env()`.
- `.sdlc/work/363-agent-command-slots/checks.md`: the FEATURES entry.

## Work order

1. **`machine_slots(wait=)` and `command-run`** (R5, R6, R7, R9). Test first: a hold with step
   `command` exists while the command runs, and is gone after. Exit codes pass through. The
   command is told its share. Its output is the bare command's. A command past its wait
   never runs. A check inside a held command counts the command's hold.
2. **The wrapper** (R3, R4 as D7 redesigns them): `command_prefix()`; `command-run` holds a
   slot for the Bash tool's script alone, and runs anything else unheld.
3. **The switch** (R1, R2, R3, D6, D7): `_claude_version()`, `bash_rules()`, `command_slots()`,
   `agent_hold()` with a plan, `_claude()`'s wrapper and env. Tests: each fallback reason; a
   session that waits for nothing; the wrapper in the env, run through the real script; none on
   the fallback's env; the raised Bash timeouts.
4. **R8 and R10**: a gate never waits behind a thinking session. The UI reviewer's 2 slots
   cover only `shots()`.
5. **The audit** (R11): `ran_shell_calls()`, `command_audit()`, the marker, the note.
6. **R12**: the board's and the queue's readers.
7. **Docs** (R13), `checks.md`, the docstrings.

## Tests

- R1 `test_command_slots_fall_back_to_the_whole_session_hold`, parametrized: no pool, Windows,
  no version, an old version, a marker for this version. Plus a marker for another version,
  which leaves per-command holds on.
- R2 `test_a_session_with_command_slots_waits_for_nothing`.
- R3 `test_a_session_is_given_its_command_hook_on_its_argv`, `test_a_fallback_session_has_no_hook`.
- R4 `test_the_command_hook_rewrites_only_a_bash_call` (parametrized),
  `test_the_command_hook_never_decides_a_permission`.
- R5 `test_a_command_holds_its_slot_while_it_runs`, `test_a_command_run_passes_its_exit_through`,
  `test_a_command_is_told_its_share`.
- R6 `test_a_held_command_prints_what_the_bare_command_prints`.
- R7 `test_a_command_past_its_wait_never_runs`.
- R8 `test_a_gate_never_waits_behind_a_thinking_session`.
- R9 `test_a_check_inside_a_held_command_counts_its_hold`. The check runs in-process through a
  stand-in for the agent's shell, so a check that didn't count the hold fails at the short
  `SLOT_WAIT` and doesn't hang.
- R10 `test_a_ui_reviews_hold_covers_only_its_screenshots`.
- R11 `test_an_unheld_command_turns_command_slots_off` (from
  `tests/fixtures/stream-bash-calls.jsonl`, one id left out of the log), and
  `test_a_session_whose_commands_were_all_held_leaves_no_marker`.
- R12 `test_the_board_counts_a_commands_hold` in `tests/test_gate_queue.py`.
- R13: `checks.md`'s check that FEATURES lists both commands, plus the docs pass.
- R14: `tests/test_windows.py`, unchanged.
- Existing tests in `tests/test_machine.py`, `tests/test_factory_agent.py`,
  `tests/test_gate_queue.py`, `tests/test_registry.py` and `tests/test_windows.py` still pass,
  under the fallback.

## Rollback

`git revert` undoes the code. What it doesn't undo is all in the git common dir, which the code
writes outside the repo:

- `sdlc-factory-command-slots-off.json`, left by R11's audit. Inert once the code is reverted;
  `rm "$(git rev-parse --git-common-dir)/sdlc-factory-command-slots-off.json"`.
- `sdlc-factory-command-log-*.txt`, left only by a session killed mid-run.
  `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-command-log-*.txt`.
- `runs/machine-use.jsonl` rows with step `command`, in change folders built meanwhile. They read
  as kind `agent` and need no undo.

## Departures from the spec

- **The audit runs inside `_claude()`.** The spec put it in the three callers, but only
  `_claude()` holds the stream. It leaves its note in `AGENT_HOLD["note"]` for the caller to
  report.
- **D7's prefix in place of R3's hook and R4's rewrite.** Claude Code runs the prefix as one
  path, so the session's arguments live in a wrapper script of its own in the git common dir.
  The prefix also wraps a host's hooks and MCP servers, so `command-run` holds a slot only for
  the Bash tool's script (`BASH_TOOL_RE`) and runs the rest unheld. With no rewrite there's no
  per-call timeout to raise, so the session's `BASH_*_TIMEOUT_MS` are raised instead. The audit
  counts the calls that ran against the log's lines, since `command-run` never sees a call's id.
- **The wrapper passes `--root`**, the session's checkout. `command-run` then loads the config
  from there, whatever directory an earlier `cd` left the agent's shell in.
- **The session keeps a use row, at weight 0.** `agent_hold()` with a plan enters
  `machine_slots(held=weight)`, a need of 0, which takes and waits for nothing. 360's
  per-session `agent` row stays, and each command adds its own `command` row (`[default]` D1).
- **The trial switch** (D7's "until a real run confirms it"): `SDLC_FACTORY_COMMAND_SLOTS=1` in
  the factory's own environment turns per-command holds on; unset, every session holds its slot
  whole. It supersedes the test-only `NO_COMMAND_SLOTS` (D3).
- **D6's fallback on top of D7.** With the prefix, rules match the agent's own command, but D6
  holds as decided: a Bash rule in any settings file, or a mode neither `bypassPermissions` nor
  `auto`, keeps the whole-session hold. So does a host's own `CLAUDE_CODE_SHELL_PREFIX`, which
  the wrapper would otherwise replace.
- **No new test file.** The tests first went into a new `tests/test_command_slots.py`. That file
  calls `queue_order()`, `evidence_problems()` and `_resolve_trunk()`'s neighbours, so it pushed
  three of `test_round_tests.py`'s measured selection caps (D1's) up by one each. In
  `tests/test_machine.py`, which each selection already picks, the caps stand unchanged.
- **R13's FEATURES entries are proved by an acceptance check.** `test_feature_map.py` doesn't
  read the factory's commands (`[default]`).
