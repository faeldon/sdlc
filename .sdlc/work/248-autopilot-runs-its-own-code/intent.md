---
id: 248
slug: autopilot-runs-its-own-code
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T04:27Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-23]
reworks: [216]
serves: [O6]
origin: self
---

# 248 — Autopilot runs the code it began with

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Autopilot's loop runs each step as a fresh subprocess of `factory.FACTORY_SCRIPT`, the running
`factory.py` (`run_step()`, `plugins/factory/scripts/autopilot.py:590`). Where the plugin is read in
place from the clone autopilot lands into, a landing that edits `plugins/factory/scripts/factory.py`,
the factory's agents or prompts, or `scripts/sdlc.py` changes what every later step of the same run
executes, while the long-lived loop still holds the old `autopilot.py` in memory: one run, mixed
versions. `sdlc_path()` refuses only a different manifest version, which doesn't change before a
release. The README says the default guards mean "the code that runs the rest of the run is never
landed unseen", which holds only where a repo's `[review] sensitive` happens to name the factory's
own files; this repo's names `autopilot.py`, `landing.py` and `closing.py`, not `factory.py` or
`sdlc.py`. 247 patches this repo's list by hand; any repo developing the plugin with its own list
has the same gap.

## Outcome

- A run executes only the code it began with, from `--begin` to its last step, whatever it lands in
  between: each step's subprocess, the `sdlc.py` it calls, and the agent definitions and prompts its
  agents read. Or, if pinning proves too costly, a run under way always holds a change to the running
  plugin's own scripts, agents and prompts, whatever `guards` says, saying why.
- A test lands a change that edits `factory.py` during a run and shows the run's next step still runs
  the code it began with; it fails today.
- The README's sentence about the guards is true in every repo, not only where the sensitive list
  covers it.
- **Moves O6:** an unattended run never switches its own code partway through, so its one WAIT
  approves what actually runs.

## Affected

- `plugins/factory/scripts/autopilot.py`: `run_step()`, `_env()`, `--begin`, `hold_causes()`.
- `plugins/factory/scripts/factory.py`: `FACTORY_SCRIPT`, `sdlc_path()`, how `agent` finds the agent
  definitions and prompts.
- `plugins/factory/README.md`: the guards paragraph.
- Read by every autopilot run; it changes behaviour only where the plugin is read in place (this
  repo and anyone developing the plugin). A host on the marketplace cache runs the factory from
  `~/.claude/plugins/cache/`, which no landing touches.

## Constraints

- A run that lands nothing of the plugin's own code behaves exactly as today.
- Any pinned copy lives outside every tree (the git common dir, like the run's state), is removed
  when the run ends, and never dirties a checkout.
- Landing still goes through `sdlc`'s own `ship` and `close` of the factory's version; the train and
  its run lock are unchanged.
- `--by autopilot` stays refused to every process but the loop's own children
  (`autopilot_running()`).

## Open questions

- ~~Pin or hold?~~ Resolved: hold. The spec holds a change to the running plugin's own code whatever
  `guards` says (R2, R3), and ends a run whose code changes under it (R4, R5); pinning was ruled out
  because `claude --agent` loads agent definitions from the plugin as installed, and close hands off
  to the live `sdlc.py` (spec, *Alternatives rejected*).
- ~~If pinning: which files, and where?~~ Resolved: nothing is copied; the held directories are
  R1's, and their digests go in `AUTOPILOT_STATE` (R4).
- ~~Once this lands, does 247's `guards` go back to unset?~~ Resolved: 247 was dropped for this
  change, and `guards` was never set.
- Should the train get the same pin? Left out of this change: a train's batch is approved by a
  person who saw its diff; a seed of its own if wanted.
