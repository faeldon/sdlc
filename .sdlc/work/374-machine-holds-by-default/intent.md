---
id: 374
slug: machine-holds-by-default
tier: 2
impact: minor
stage: shipped
created: 2026-12-14
opened: 2026-12-14T08:45Z
updated: 2026-12-14
shipped: 2026-12-14
idea: [2026-12-13-22, 2026-12-13-17, 2026-12-14-7, 2026-12-14-8, 2026-12-14-9, 2026-12-14-10, 2026-12-14-11, 2026-12-14-12, 2026-12-14-13]
depends_on:
serves: [O5]
origin: self
fixes: [2026-12-13-22]
---

# 374 — Hold machine slots per command by default, and close the gaps the trial would have found

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

363-agent-command-slots made an agent session's shell commands, not the whole session, hold its
weight of the machine's pool: `factory.py agent` gives the session `CLAUDE_CODE_SHELL_PREFIX`
naming a wrapper (`command_prefix()`), so each Bash call runs through `command-run` and holds the
weight only while it runs. It left that behind a trial switch: `command_slots()` returns None, and
the session holds its weight for its whole life as before, unless the factory's own process is
started with `SDLC_FACTORY_COMMAND_SLOTS=1` (`COMMAND_SLOTS_TRIAL`, D7). No run has set it, so
every factory session still holds its slots while it only thinks, and a gate or a second change
waits on slots nobody is using. The person has decided to turn per-command holds on by default in
this change, without the trial first (2026-12-14-7), so the gaps 363's reviews found, which the
trial would have shown, have to be closed in the same change:

- **Heredoc and stdin-redirect calls run unheld** (2026-12-14-10). `BASH_TOOL_RE`
  (`plugins/factory/scripts/factory.py`, ~6988) requires `< /dev/null && pwd -P >|`, but Claude
  Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect, so
  such a command goes to `_run_unheld()`, holds no slot and isn't logged, and the audit then turns
  per-command holds off for that version.
- **The regex is tested against an assumed shape** (2026-12-14-8): `_tool()` in
  `tests/test_machine.py` builds the script as seen in one scratch session, always with the
  redirect, never one captured from a real `CLAUDE_CODE_SHELL_PREFIX` call.
- **A held command's own timeout counts its slot wait** (2026-12-14-9): the session's
  `BASH_*_TIMEOUT_MS` are raised by `COMMAND_WAIT`, but a per-call `timeout` the model sets can't
  be, so a command that waited for a slot can be cut short.
- **Bash rules in the main checkout's settings are missed** (2026-12-14-11): `settings_sources()`
  (~7036) reads `.claude/settings.json` and `settings.local.json` under the session's worktree
  only, but a linked worktree shares the main checkout's project config, and `settings.local.json`
  is gitignored, so a `Bash` allow or deny rule there doesn't trigger D6's fallback.
- **Most settings sources are untested** (2026-12-14-12): dropping the project's
  `.claude/settings.json`, the user's `settings.local.json`, `managed-settings.json` or the
  `~/.claude` default from `settings_sources()` fails no test (`tests/test_machine.py` ~1780).
- **A settings file's `env` can set the prefix** (2026-12-14-13): only `os.environ` is checked
  for `CLAUDE_CODE_SHELL_PREFIX` (~7078, D11, R1), so a host that sets it in a settings file's
  `env` gets per-command holds, its prefix replaces the factory's, and the command runs unheld
  until the audit turns holds off afterwards.

Two gaps sit beside these in the same pool. A `check` on a change built by hand that waits past
the grace calls `_append_wait()` (~5238), which goes through `_record_write(append=True)` and
creates `runs/`, so the change now reads as a factory run and the hand gate refuses it
(2026-12-13-22, a med bug found by 360's review). And the hand gate (`sdlc.py`'s `_hand_slot()`)
takes slots with no hold and writes no cause into its ticket, so the board's machine strip leaves
its slots out of `used` and shows its wait as `cause unknown` (2026-12-13-17); fixing it means
core copies of the factory's `_take_hold()` and `_note_cause()`, pinned to them.

## Outcome

- An agent session the factory starts holds its weight per shell command by default: no switch,
  and `COMMAND_SLOTS_TRIAL` and its trial-only path are gone; the whole-session hold stays only as
  the fallback `command_slots()` already names (an older `claude`, Windows, a prefix the factory
  doesn't own, a version the audit turned off), and the docs say holds are per command.
- A heredoc or stdin-redirect Bash call holds its slot and is logged, as any other; `command-run`
  tests cover both shapes, and the regex is tested against a script captured from a real
  `CLAUDE_CODE_SHELL_PREFIX` call, kept as a fixture.
- A held command's wait for a slot never counts against a timeout the model set on that call.
- `settings_sources()` reads the main checkout's `.claude/settings.json` and `settings.local.json`
  from a linked worktree, and a test puts a Bash rule in each source it reads, every one, and
  asserts `bash_rules()` names it, with `CLAUDE_CONFIG_DIR` unset and the home default too.
- A `CLAUDE_CODE_SHELL_PREFIX` set in any settings file's `env` takes the fallback before the
  session starts, as one in the process environment does.
- A `check` on a change built by hand that waits for slots creates no `runs/`, so the hand gate
  still takes it as built by hand.
- The hand gate's slots count in the board's `used`, and its wait shows its cause.
- **Moves O5:** a factory session holds the machine only while it runs a command, so gates and
  other changes stop waiting on sessions that are thinking, and the slots the board shows are all
  the slots in use.

## Affected

- **Area:** the factory's machine pool and its agent sessions; the hand gate in core.
- **Files & components:** `plugins/factory/scripts/factory.py` (`command_slots()`,
  `COMMAND_SLOTS_TRIAL`, `BASH_TOOL_RE`, `_tool` shapes, `command-run`, `settings_sources()`,
  `bash_rules()`, the prefix fallback, `_append_wait()`/`_record_write()`); `scripts/sdlc.py`
  (`_hand_slot()`, copies of `_take_hold()`/`_note_cause()`); `scripts/board.py` if its strip
  reads the hand gate apart; `tests/test_machine.py`, `tests/test_modules.py` (the pinned copies);
  the factory README and REFERENCE.md where they describe the trial.
- **Downstream:** every factory agent session on every host with sdlc-factory; the hand gate and
  the board in core; the gate queue other worktrees share.
- **Contracts:** "Every heavy step holds its measured fit weight … in the per-command trial each
  Bash call it runs" (AGENTS.md, *The factory*) changes from a trial to the default; core reads the
  factory's lock and queue files with copies of its parsing, pinned by tests; the two files core
  writes for the factory (the ledger line, the gate ticket) are unchanged in shape.

## Constraints

- The person chose to turn holds on by default without the trial (decided 2026-12-14). Every
  fallback `command_slots()` has must still hold the whole session, so no session ever runs with
  no hold at all.
- A permission rule still matches the model's own command, never the wrapper.
- No new copy of a factory function in core goes unpinned (`tests/test_modules.py`).
- The scripts run on Windows (`tests/test_windows.py`), where per-command holds stay off.

## Open questions

- ~~How is a real `CLAUDE_CODE_SHELL_PREFIX` script captured for 2026-12-14-8's fixture, with no trial run: from a session this change's own build starts with holds on, or from the behaviour check's run? Whatever captures it must record the `claude` version it came from.~~ Resolved: the builder captures them with one small nested `claude -p` call and records the version (spec R6, Design §2).
- ~~How does a held command keep a model-set timeout whole: does `command-run` hold the slot before the harness's clock starts (it can't), or does the wrapper subtract its wait, or is the per-call timeout raised in the prefix?~~ Resolved: a `PreToolUse` hook given only to per-command sessions raises the call's own `timeout` by the wait (spec R7, R8); live behaviour in Verification.
- ~~Does the board's strip need the hand gate's hold in the same file shape as the factory's, or is a cause on its ticket enough for `used`?~~ Resolved: it needs the hold in the factory's shape, since `machine_use()` sums `used` from live holds alone, and the ticket's cause too (spec R14–R16).
