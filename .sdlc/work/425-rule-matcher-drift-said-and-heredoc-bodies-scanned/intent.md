---
id: 425
slug: rule-matcher-drift-said-and-heredoc-bodies-scanned
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T11:30Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-14-27, 2026-12-15-20]
depends_on:
serves: [O3]
origin: self
---

# 425 — A newer claude's rule matching is flagged before it's trusted, and the guard scans a quoted heredoc line by line

## Problem

Two gaps in how the plugin relies on Claude Code's handling of shell commands, each left by the
change that found it:

- **Bash rule matching is trusted on versions nobody checked (2026-12-14-27).** 376 found that on
  Claude Code 2.1.346 a Bash permission rule matches the agent's own command, not the factory's
  `CLAUDE_CODE_SHELL_PREFIX` wrapper (`RULES_MATCH`, `RULES_MATCH_FROM` in
  `plugins/factory/scripts/factory.py`, around line 8013), and `command_slots()` (around line 8250)
  now trusts that for every later `claude`. Since D1, `deny` and `ask` rules always fall back, so
  drift can't unbind one; but a later release that matched the wrapper instead could make a host's
  narrow `allow` rule stop matching under `auto`, sending each call to the classifier, with nothing
  saying so. The check that found it is a recipe a person reran once.
- **A quoted heredoc fed to a shell isn't scanned as commands (2026-12-15-20).** The user-only
  guard (`scripts/guard.py`) can't split `bash <<'EOF'` whose body holds an unmatched apostrophe
  (`don't`) into commands, so the whole call falls back to `RUN_RE` (line ~96): a plain-form
  `sdlc.py` run in a command position is still refused, but one `RUN_RE` doesn't cover (behind
  `sudo`, say) passes.

## Outcome

- The factory records the newest `claude` version whose Bash rule matching was confirmed (2.1.346
  today), and when an agent session's `claude` is newer, `start` and `agent` say so once, in one
  line, with the recipe to recheck it as a person's step; `status` names it beside the machine line.
  The per-command holds behave exactly as today; nothing new is refused. A test covers an older,
  equal and newer version.
- The guard reads a quoted heredoc body (`<<'EOF'`, `<<"EOF"`, `<<-'EOF'`) fed to a shell
  (`bash`, `sh`, `zsh`) line by line, as the shell would, and checks each line as a command, so a
  guarded `sdlc.py` step in the body is refused whatever precedes it (`sudo`, `env`, a path), and an
  apostrophe in prose no longer forces the coarse fallback; an unquoted heredoc and a heredoc fed to
  a non-shell are read as today. Tests cover each, and `tests/test_guard.py` otherwise passes
  unchanged.
- `./check.sh` passes.
- **Moves O3:** a silent permission change after a `claude` update is said before it costs a run,
  and the guard refuses what it means to whatever wraps it.

## Affected

- **Area:** the factory's per-command holds and the user-only guard.
- **Files & components:** `plugins/factory/scripts/factory.py` (`command_slots()` and its version
  constants), `scripts/sdlc.py` (`status`'s machine line, if it shows the note),
  `scripts/guard.py`, the factory README's per-command-slots passage, and tests.
- **Downstream:** every factory session; every guarded `sdlc.py` call.
- **Contracts:** the guard has no dependencies and loads `metrics.py` by path, never `sdlc.py`; it
  prints nothing but a deny or an ask, never `allow`; `factory.py` never imports `sdlc.py`.

## Constraints

- No `claude` call beyond the one `_claude_version()` already makes.
- The guard never allows what it refuses today; it may only refuse more precisely.

## Open questions

- None.

## Approach

Add a `RULES_MATCH_CONFIRMED` version beside `RULES_MATCH_FROM`; when `_claude_version()` reads a
newer one, add a one-line note to `start`'s and `agent`'s output naming the recheck recipe (the
factory README gets the recipe), and let `status` show it. In `guard.py`, detect a quoted heredoc
fed to a shell and scan its body line by line through the same command check, with tests for the
apostrophe case and a `sudo`-wrapped run.
