---
id: 330
slug: agents-shell-on-windows
tier: 2
impact: patch
stage: shipped
created: 2026-12-10
opened: 2026-12-10T12:08Z
updated: 2026-12-10
shipped: 2026-12-10
idea: 2026-12-10-11
depends_on: []
serves: [O6, O1]
origin: self
closes: [329]
fixes: [2026-12-10-11]
---

# 330 — Factory agents get a shell on Windows when PowerShell is the primary shell

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-10-11, from issue #329: on Windows with PowerShell as the primary shell, a headless
`claude -p` session gets the `PowerShell` tool and no `Bash` tool. The factory's agents that need a
shell list only `Bash` in their `tools:` frontmatter: the builder, the arbiter, the resolver, and
the code, security, test, docs and behaviour reviewers (`plugins/factory/agents/*.md`). On such a
machine each runs with no shell at all. The builder edits files but can run nothing, so its
`## Evidence` cites no command; `verdicts` stops the round on that, the mend gets the same reply,
and the reask is a fresh session with the same tools, so the run can only go to `hand`, after a
full opus builder run and a mend are spent. The reviewers that rely on a shell (behaviour, test,
code) are no better off. The interactive supervisor session on the same machine has both tools, so
nothing looks wrong until the first agent reports.

Even with the tool allowed, the evidence check would refuse the work: the record `factory.py agent`
writes from a session's stream reads only `tool_use` blocks named `Bash`
(`plugins/factory/scripts/evidence.py`, around line 905), so a command run through `PowerShell`
is one the session "never ran". The per-role call counts on a `Close` commit (`Sdlc-Calls`,
`shell_edits=`, `bg=` in `scripts/metrics.py`) read `Bash` alone too, and the agents' prompts and
the skills that brief them word their commands for a POSIX shell.

Nothing in the plugin finds this before a paid run: `factory.py start` and `config` say nothing,
and the first builder run is spent before the problem shows.

## Outcome

- On a machine whose headless sessions get `PowerShell` and no `Bash`, every factory agent that
  needs a shell gets one, and a build runs end to end: the builder runs the gate's command and its
  checks, cites them in `## Evidence`, and the reviewers that run commands can run them.
- A command an agent ran through `PowerShell` is in its evidence record as one run through `Bash`
  is, with its exit and output, and the evidence check accepts a citation of it by the same rules;
  a test builds that record from a real-shaped `PowerShell` stream and fails without the change.
- The close's per-role figures count `PowerShell` calls beside `Bash` ones, by the same names, so a
  Windows host's factory runs aren't recorded as running nothing.
- Before any paid run, `factory.py start` (or `config`) says when an agent session here would have
  no shell tool, refusing the run with that reason, or says plainly where it can't tell without a
  paid probe; it never spends a builder run to find out.
- Every agent prompt and skill line that tells an agent to run a command still reads true for an
  agent whose shell is `PowerShell`, or says which shell it assumes.
- **Moves O6:** a factory build on Windows stops its person only for what needs them, not for a
  shell it was never given.
- **Moves O1:** a Windows host gets from setup to a factory-built closed change without editing
  what the plugin wrote.

## Affected

- **Area:** the factory's agents, its evidence record and check, and the close's metrics
- **Files & components:** `plugins/factory/agents/` (builder, arbiter, resolver, reviewer-code,
  reviewer-security, reviewer-test, reviewer-docs, reviewer-behaviour), `plugins/factory/scripts/
  evidence.py`, `plugins/factory/scripts/factory.py` (`agent`, `start`, `config`),
  `scripts/metrics.py`, `scripts/factory_records.py` (its copies of the evidence parsing, if any),
  the factory skills and README that describe the agents' tools, `tests/`
- **Downstream:** every factory run on a Windows host; the evidence check every run's builder and
  behaviour check pass; the `Sdlc-*` trailers the retrospective reads
- **Contracts:** "Agents that judge have no Write; only the builder and the resolver edit" (a shell
  can write, as `Bash` already can); `evidence_problems()` alone judges a citation against the
  record `agent` writes from the session's own stream; the metrics trailer format is extended,
  never redefined; "The scripts run on Windows" (`tests/test_windows.py`); copies of `factory.py`'s
  parsing in core are pinned by `tests/test_modules.py`

## Constraints

- A machine whose sessions get `Bash` behaves exactly as today: same tools offered, same evidence,
  same trailers.
- The evidence check stays as strict for `PowerShell` as for `Bash`: a cited command the session
  never ran, ran with no exit, or ran red is refused the same way.
- No agent gains a tool beyond a shell: no `Write` or `Edit` for an agent that judges.

## Open questions

- ~~Is `PowerShell` beside `Bash` in each agent's `tools:` enough, or does `factory.py agent` need
  to start sessions so they are sure to get `Bash`?~~ Resolved: both listed in each shell agent's
  `tools:`, which is the only place the script sets tools; forcing `Bash` is rejected (spec R1, Design).
- ~~Can `start` tell, without a paid probe, which shell tool a headless session will get?~~
  Resolved: no; on Windows it warns that it can't tell, refusing nothing (spec R8).
- ~~Which of the agents' and skills' command lines rely on POSIX shell syntax, and how is each made
  to read true for both?~~ Resolved: the agents' `$(seq 30)` loops, `&&` joins and "the Bash tool"
  lines, covered by one **Your shell.** paragraph; the supervisor's skill lines stay (spec R9).
