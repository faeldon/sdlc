---
id: 392
slug: guard-command-position
kind: plan
created: 2026-12-15
updated: 2026-12-15
---

# 392 — The user-only guard refuses only a step it would run, not one a command mentions · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/guard.py`: add `run_steps()` and its scanner (`_scan()`, `_judge()`, `_program()`,
  `_dash_c()`, `_expansions()`, `_backtick()`), `RUN_RE`, `SHELLS`, `WRAPPERS`, `DEPTH`,
  `_Unparsed`; `decide()` calls `run_steps()` for `Bash` after today's `subcommands()` filter and
  before `guarded()`. `subcommands()`, `STEP_RE`, `guarded()` and `READ_ONLY` stay as they are.
  The docstring says where a step is matched (R9).
- `tests/test_guard.py`: `test_a_mention_passes` (R1), `test_a_run_is_denied_wherever_it_runs`
  (R2), `test_every_skill_command_is_still_found` (R3),
  `test_an_unparsed_line_refuses_only_the_run_form` (R4), `test_powershell_is_guarded_too`
  extended (R5), `test_a_call_with_no_sdlc_reads_no_skill` extended (R7),
  `test_the_scanner_never_raises` (R8); `_decide()` asserts no decision is `allow` (R8).
- `docs/REFERENCE.md`, *The user-only guard*: a step is matched where the call would run it;
  quoted heredocs, quoted arguments and comments are text; PowerShell is matched on its text (R9).
- `.sdlc/work/392-guard-command-position/checks.md` (new): R9's acceptance check.

Two departures from the spec's Design, both made while building:

- The cheap first filter for a Bash call is `NAMED_RE`, `STEP_RE` that also takes a
  backslash-newline or a quote before the step, since R2's `backslash-newline` and `quoted-step`
  cases are runs `STEP_RE` never names. `STEP_RE`/`subcommands()` are unchanged, and still the
  filter and the judgment for PowerShell and for `guarded()`.
- A shell reading a pipe (`echo "…" | bash`, no `-c`, no script) sends the whole call back to
  `subcommands()` (`_ShellReadsPipe`): the intent's constraint keeps a string fed to a shell
  refused where it is today, and the Design's "any other program's arguments are data" would
  have let that one through. Tested as R2's `piped-to-a-shell` and `piped-to-sh-s`.

Reused: `subcommands()` (cheap filter, PowerShell, past `DEPTH`, the scanner's last-resort
fallback), `sdlc.bash_commands()` in R3's test, `test_metrics`' entry helpers for transcripts.

## Work order

1. **Mentions pass (R1, R7).** Tests for every R1 case and R7's extension, red; then the scanner
   for words, quotes, comments, separators, redirections and heredocs (a quoted body is data),
   and `decide()` wired to `run_steps()` for Bash. Green on R1, R7 and every existing test.
2. **Runs still found (R2).** The parametrized run cases, red where the slice-1 scanner misses
   them; then `$(…)`/backticks/`<(…)` scanned as commands (inside double quotes and unquoted
   heredoc bodies too), shells' `-c` strings and heredoc/here-string bodies, `eval`, wrappers.
3. **Skills' own commands (R3).** Test over `sdlc.bash_commands()` of every `sdlc` skill.
4. **Unparsed lines and robustness (R4, R8).** `_Unparsed` → `RUN_RE`; any other exception →
   `subcommands()`; `DEPTH`; the never-raises cases.
5. **PowerShell boundary (R5, R6).** Extend `test_powershell_is_guarded_too`; `pwsh`/`powershell`
   inside a Bash command get `subcommands()`.
6. **Docs (R9).** REFERENCE.md, the docstring, `checks.md`.

## Tests

- R1: `test_a_mention_passes` (parametrized; `_metrics` and `guarded` monkeypatched to raise).
- R2: `test_a_run_is_denied_wherever_it_runs` (denied under `sdlc:status`, passes under
  `sdlc:intent`).
- R3: `test_every_skill_command_is_still_found`.
- R4: `test_an_unparsed_line_refuses_only_the_run_form`.
- R5: `test_powershell_is_guarded_too`, extended.
- R6: `test_guarded_is_the_skills_rules_less_read_only`, unchanged.
- R7: `test_a_call_with_no_sdlc_reads_no_skill`, extended.
- R8: `test_the_scanner_never_raises`; `_decide()` asserts no `allow`; the existing import,
  no-command and run-on-its-own tests.
- R9: `checks.md`, `## The docs say where a step is matched`.

## Rollback

`git revert` of the change's commit restores today's text match. Nothing is written outside the
repo: the guard writes nothing and keeps no state.
