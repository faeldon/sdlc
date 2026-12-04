---
id: 247
slug: guard-factory-code-for-autopilot
tier: 1
impact:
stage: dropped
created: 2026-12-04
opened: 2026-12-04T04:25Z
updated: 2026-12-04
dropped_at: plan
idea:
depends_on:
serves: [O6]
origin: self
---

# 247 — Guard the factory's own code for autopilot in this repo

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Autopilot runs every step as a fresh subprocess of the clone's `factory.py` (`run_step()`,
`plugins/factory/scripts/autopilot.py:590`), so a run that lands a change to
`plugins/factory/scripts/factory.py`, the factory's agents or prompts, or `scripts/sdlc.py` runs the
rest of itself on the new code, while the long-lived loop still holds the old `autopilot.py` in
memory. `sdlc_path()` refuses only a different manifest version, which doesn't change before a
release. The default guards (`[autopilot] guards` unset: the policy and review docs, `[review]
irreversible` and `[review] sensitive`) don't catch it here: this repo's sensitive list names
`autopilot.py`, `landing.py` and `closing.py`, not `factory.py` or `sdlc.py`. The planned run on
host seeds -13, -14, -15 and -17 would edit `factory.py` and land those edits unattended mid-run.

## Outcome

- `.sdlc/factory.toml`'s `[autopilot]` sets `guards` to the defaults spelled out (setting the list
  replaces them, `autopilot.py:183–198`): the policy and review docs (`AGENTS.md`, `.sdlc/SDLC.md`,
  `.sdlc/REVIEW.md`), `[review] irreversible` (`defaults/`, `templates/`) and every `[review]
  sensitive` path as it stands, plus `plugins/factory/scripts/factory.py`,
  `plugins/factory/agents/`, `plugins/factory/prompts/` and `scripts/sdlc.py`, with a comment saying
  why: autopilot runs the clone's code in place, so changes to its own code are built unattended but
  held for a person to land.
- A run given factory seeds builds them and holds every one; changes elsewhere still land.
- **Moves O6:** an unattended autopilot run here never switches its own code partway through.

## Affected

- `.sdlc/factory.toml`: the `[autopilot]` section and its header comment.
- Read by autopilot's `hold_causes()` in this repo's runs only; no host reads it.

## Constraints

- No path the default guards protect today stops being guarded.
- Autopilot fixes its config at `--begin`, so a run under way keeps its old guards; only new runs
  see the change.

## Approach

Add a `guards = [...]` list under `[autopilot]` in `.sdlc/factory.toml`, built from what
`_default_guards()` resolves today plus the four factory paths, with a comment saying why, and
update the file's header comment (which says the guards are unset). Take the defaults from the
code's own output, not from memory, so none is missed, and add a check that the list keeps every
default guard, so a later edit to the sensitive list can't leave it behind.

## Open questions

- A hand-copied list drifts when `[review] sensitive` changes: a test pinning that `guards` holds
  every default plus these four, or the comment alone?
- Should `plugins/factory/skills/` be guarded too? Skill text is read by agents in their own
  sessions, not by the running loop.
- Once the bug's real fix (pinning a run's code at `--begin`) lands, does this list go back to
  unset?

## Dropped

248-autopilot-runs-its-own-code fixes the cause (bug 2026-12-04-23) in the factory itself, by
pinning or holding what a run executes, so a hand-kept `[autopilot] guards` list in this repo's
`.sdlc/factory.toml` would only duplicate it and drift as `[review] sensitive` changes. Autopilot
waits in this repo until 248 lands instead of running behind a stopgap.
