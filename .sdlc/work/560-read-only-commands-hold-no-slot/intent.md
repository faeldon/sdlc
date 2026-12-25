---
id: 560
slug: read-only-commands-hold-no-slot
tier: 2
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T15:36Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-28
depends_on:
serves: [O5]
origin: host
---

# 560 — A read-only command an agent runs takes no machine slot

## Problem

Under per-command slots, `factory.py command-run` (`cmd_command_run()` in `plugins/factory/scripts/factory.py`) holds an agent's slot for every Bash call an agent session runs, `sed -n`, `grep` and `cat` included. Agents together may hold at most the pool less a gate's weight plus one, so with a gate running only a handful of commands run at once across every agent on the machine, and the rest wait, up to `COMMAND_WAIT` (5 minutes) before exiting 75. A host's supervisor measured it on 2026-12-24, with three or four builds beside a landing's check: trivial reads took a p90 of 26 to 36 seconds, one builder spent 27 minutes on 94 of them, 7 waited over a minute, and one heredoc ran into the Bash tool's 420-second timeout. A read holds no CPU worth bounding; the wait is pure queueing.

## Outcome

- A Bash call whose every simple command passes the factory's read-only list runs at once under `command-run`, taking no slot and waiting on none, its output and exit unchanged; it is still noted in the session's log.
- Every other command holds the agent's slot exactly as today, and an agent's session still never holds a slot while it thinks.
- **Moves O5:** agent minutes per change fall on a busy machine, since a builder or reviewer reading code no longer queues behind gates.

## Adds or removes

It adds an exemption to the per-command hold, decided by the read-only list `landing.read_only_command()` already keeps for acceptance checks (`READ_ONLY_PROGRAMS`, `READ_ONLY_GIT`, the grep flag rules). Raising the agents' share of the pool would let reads through too, but it would let heavy commands through with them, and the pool's bound is what keeps a gate's run honest. Reusing the list keeps one rule for what counts as harmless to run.

## Affected

- **Area:** the factory's machine pool and its per-command wrapper.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_command_run()`, `_run_unheld()`), `plugins/factory/scripts/landing.py` (`read_only_command()`, or a function beside it if the slot rule needs a narrower list), the factory README's *Per-command slots*, `tests/`.
- **Downstream:** every agent session the factory starts, the board's machine strip and `status`'s `■ Machine` (holds counted in use), the session audit `COMMAND_SLOTS_OFF` reads (the log of held calls), the machine history's measured fit.
- **Contracts:** `[machine] slots` as the bound on what the factory runs at once; the read-only list's rules (`read_only_command()`'s docstring), which never judge intent and refuse paths outside the checkout; the slot audit that turns per-command holds off when the log falls short.

## Constraints

- Only what the list passes runs unheld: a pipeline, `;` chain or `&&` chain with one command off the list holds as today, and a recursive grep that follows links never passes.
- The exemption is about slots alone: no permission rule, no allowed-tools rule and nothing the harness asks changes.
- The session audit must still read a per-command session as holding per command: an unheld read cannot make it think the wrapper stopped working.
- `git` stays limited to the read-only subcommands the list names.

## Open questions

- ~~Is the acceptance checks' list right for this, or too narrow for an agent's reads (`sed -n`, `ls`, `find` without `-exec`, `rg`), and too strict about paths outside the checkout (the plugin's own files)?~~ Resolved: a sound base, too narrow; `sed -n` by line number and `ls` are added for slots alone, `find` and `rg` keep holding, and paths outside the checkout keep holding (spec R2 to R4).
- ~~Should an unheld read still take a short memory-pressure check, or none at all?~~ Resolved: none, since it would bring back the wait (spec R1).
- ~~How does the audit count an unheld call: logged as held, logged apart, or not logged?~~ Resolved: logged like any call, before it is judged (spec R7).
