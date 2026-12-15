---
id: 392
slug: guard-command-position
tier: 2
impact: patch
stage: shipped
created: 2026-12-15
opened: 2026-12-15T09:51Z
updated: 2026-12-15
shipped: 2026-12-15
idea: 2026-12-15-17
depends_on:
serves: [O3]
origin: self
closes: [391]
fixes: [2026-12-15-17]
---

# 392 — The user-only guard refuses only a step it would run, not one a command mentions

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`scripts/guard.py`, the plugin's `PreToolUse` hook on Bash and PowerShell, finds the `sdlc.py`
steps a command runs with `STEP_RE = sdlc\.py['"]?\s+([a-z][a-z-]*)` over the command's whole
text (`subcommands()`, `guard.py:61`). It can't tell running a step from mentioning one, so any
command that writes *about* sdlc and names a step is refused as if it ran it:

- a quoted heredoc written to a file, such as an issue body (#391's case: `cat > issue.md
  <<'EOF' … sdlc.py retro … EOF`);
- a commit message, `git commit -m "… sdlc.py retro …"`;
- an `echo` into notes, a `grep` for a step's name in the plugin's own code, an issue's title.

It happened again on 2026-12-15 while triaging #391 itself: appending the register entries in a
heredoc was refused because the entry quoted `sdlc.py retro`, and the entries had to be written
with the Edit tool instead. The refusal says "Ask the person to start /sdlc:retro themselves",
which points to the wrong fix: nobody was going to run retro. The workaround (write the text with
a file tool, pass a path) works only once you know the cause. A real step run outside its skill
(`sdlc.py inbox-commit` by hand) is still refused correctly, and that is what the guard is for.

## Outcome

- A command that only mentions a guarded step passes the guard with nothing printed: a quoted
  heredoc fed to `cat`, `tee` or `gh`, a quoted argument to another program (`-m "…"`, `--body
  "…"`, `grep '…'`), an `echo`. #391's heredoc is pinned as an allowed case in
  `tests/test_guard.py`, beside the refused ones.
- A command that runs a guarded step is still refused outside its skill, wherever it runs it: as
  the command, in a chain (`&&`, `||`, `;`, `|`), in `$(…)` or backticks, and in a heredoc or
  string fed to a shell (`bash <<EOF`, `sh -c "…"`, `eval`).
- A line the guard can't parse still refuses the plain run form (`uv run --script …/sdlc.py
  <step>` in a command position); anything else it can't place is let through as text.
- `./check.sh` passes, and every existing guard test still holds.
- **Moves O3:** a session writing an issue, a commit message or notes about the plugin no longer
  stops on a refusal that asks the person to start a skill nobody meant to run.

## Affected

- **Area:** the user-only guard, `scripts/guard.py` (`STEP_RE`, `subcommands()`, `decide()`), and
  `guarded()`, which reads the skills' `Bash(...)` rules with the same matcher.
- **Files & components:** `scripts/guard.py`, `tests/test_guard.py`; possibly
  `docs/REFERENCE.md`'s *The user-only guard* and AGENTS.md's paragraph on it, if what they say it
  matches changes.
- **Downstream:** every session in a host where `sdlc` is enabled: every Bash and PowerShell call
  passes the guard. A false refusal costs a detour; a missed refusal lets a model run a write step
  of a user-only skill without its WAIT.
- **Contracts:** the guard keeps a skill's write steps the person's (377). It guards against a
  helpful model, not an adversarial one, as its docstring says, and that bar doesn't change.

## Constraints

- No step a skill grants may run outside its skill where it runs today's: the plain form, a chain,
  a subshell, a heredoc or string fed to a shell, PowerShell's forms.
- The guard stays a script with no dependencies, never imports `sdlc.py`, runs no subprocess,
  never returns `allow`, and exits 0 on every path.
- It runs before every shell call in a host, so parsing stays cheap, and the plain case (no
  `sdlc.py` in the text at all) stays the first and fastest exit.
- `guarded()`'s reading of the skills' rules keeps finding every step it finds today.

## Open questions

- ~~Parse with `shlex` (POSIX quoting, then judge each word in a command position), or a smaller
  scanner of quotes, heredocs and substitutions, and how far to follow PowerShell's own quoting?~~
  Resolved: a hand scanner in `guard.py` (spec, Design, *The scanner*); PowerShell keeps today's
  text match (R5).
- ~~Which programs feed a heredoc or a string to a shell (`bash`, `sh`, `zsh`, `eval`, `xargs`,
  `env`, `uv run`), and is that list the guard's to keep, or is "unknown program reading stdin"
  treated as data?~~ Resolved: the guard keeps `SHELLS` and `eval`, behind `WRAPPERS`; any other
  program's stdin and arguments are data (spec, Design, *Shells*).
- ~~Should the refusal's wording change too, so a refusal that does fire says which words
  matched?~~ Resolved: no; the wording stays (spec, *Alternatives rejected*).
