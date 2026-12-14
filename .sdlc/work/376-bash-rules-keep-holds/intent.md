---
id: 376
slug: bash-rules-keep-holds
tier: 2
impact: patch
stage: shipped
created: 2026-12-14
opened: 2026-12-14T11:15Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-14-24
depends_on:
serves: [O5]
origin: self
---

# 376 — Let per-command holds reach hosts whose Bash rules the wrapper can't change

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

374-machine-holds-by-default made per-command holds the default: an agent session the factory
starts holds its weight of the machine only while a Bash command runs. But `command_slots()`
(`plugins/factory/scripts/factory.py`, ~7511) still falls back to the whole-session hold whenever
`bash_rules()` finds any Bash permission rule in any settings file the session reads (363's D6,
decided as "fall back whenever a settings source the session reads has any Bash permission rule").
This repo's `.claude/settings.json` has several `allow` rules (`Bash(uv run --quiet --script
*/scripts/sdlc.py status *)` and the like), and so does any host `/sdlc:setup` gave the plugin's
read-only allow rules, so the new default reaches almost nobody who uses the plugin as intended.

D6 rests on a behaviour-review finding in 363 that the shell prefix makes Claude Code match Bash
permission rules against the wrapper rather than the agent's own command. The comment above
`COMMAND_SLOTS_FROM` (~7359) and the factory README (~369) say the opposite: "Permission rules
still match the model's own command, since the prefix is applied as the command runs." Both can't
be true, and neither has been checked in a live session. 374 captured what Claude Code 2.1.346
hands a prefix (`tests/fixtures/shell-prefix/`), but not how its permission check sees the call.

## Outcome

- Which of the two is true for the `claude` versions per-command holds run on is recorded with its
  evidence, and the code comment, the README and `bash_rules()`'s docstring say the same thing.
- `command_slots()` falls back only for a rule whose answer the wrapper could change: if rules
  match the model's command, none does, and only what else D6 guards (an unreadable settings file,
  a mode other than `bypassPermissions`/`auto`) still falls back; if they match the wrapper, a
  `deny` or `ask` rule, or an `allow` rule a held command would stop matching, still falls back.
  Where that can't be told, the whole-session hold stays.
- A session in this repo, with its own `allow` rules, takes per-command holds when the finding
  allows it, and a test pins the rule each way.
- **Moves O5:** the per-command default reaches the hosts the plugin's own setup writes rules for,
  so their gates stop waiting on sessions that are only thinking.

## Affected

- **Area:** the factory's per-command holds.
- **Files & components:** `plugins/factory/scripts/factory.py` (`bash_rules()`, `command_slots()`,
  the comment above `COMMAND_SLOTS_FROM`), `tests/test_machine.py`, the factory README's
  *Per-command slots*, `docs/REFERENCE.md` (*The machine's share*), possibly a new fixture beside
  `tests/fixtures/shell-prefix/`.
- **Downstream:** every factory agent session in a host with Bash rules: whether a host's
  permission rules still bind as written.
- **Contracts:** D6's promise that a host's rules bind as before and nothing is newly refused;
  AGENTS.md's paragraph on the per-command trial and its fallbacks.

## Constraints

- A host's `deny` and `ask` rules must bind exactly as they would with no prefix. Nothing may be
  newly allowed or newly refused by per-command holds.
- Where the finding can't be established for a `claude` version, the whole-session hold stays the
  fallback for that version.
- The live check is a paid `claude -p` run, so it is the builder's single capture (as 374's
  fixtures were) or a person's step, never part of the gate.

## Open questions

- ~~Do Claude Code's Bash permission rules match the model's command or the prefixed wrapper? How is that shown, and recorded, so a later `claude` that changes it is caught?~~ Resolved: a recorded capture shows it (spec R1), `rules_finding()` reads it (R2) and `RULES_MATCH` pins it with its version (R3); a later `claude` is caught by rerunning the capture (Verification).
- ~~If they match the wrapper, can any `allow` rule be kept safely, or does only a rule-free settings set (or `bypassPermissions`) qualify?~~ Resolved: under `bypassPermissions` an allow rule changes no answer, so it keeps holds; under `auto` only the bare `Bash` does; deny and ask always fall back (spec R6).
- ~~Does an unreadable settings file, or one whose `permissions` isn't an object, still fall back whatever the finding? (374 R12 names such files.)~~ Resolved: yes, whatever the finding (spec R5–R7).
