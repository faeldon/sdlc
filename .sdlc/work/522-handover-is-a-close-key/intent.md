---
id: 522
slug: handover-is-a-close-key
tier: 1
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-21T23:03Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-4
depends_on:
serves: [O6]
origin: self
---

# 522 — A change that sets `land_deploy_handover` is a `commands` signal at its landing

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

516 added `[commands] land_deploy_handover`: the deploy exit codes that mean "handed to the
person", so close records the deploy `waiting` on them, with the command it printed, rather than
`stopped`. Close reads it from the base branch's config as it was before the change's merge
(`_deploy_plan()` in `scripts/closing.py`, through `_config_at()`), so a change never sets its own.

But the landing's `CLOSE_KEYS` (`plugins/factory/scripts/landing.py`), the keys whose change in a
change's own `.sdlc/config.toml` the landing flags as a `commands` signal ("sets what a close
runs"), doesn't name it. 516's spec left it out because it decides no command a close runs, only
how one exit reads. Yet in a train, an earlier change that sets it is on the base by the time a
later change closes, so it changes how that later change's deploy is read: an exit that would have
stopped the train as a failed deploy is recorded as waiting on the person instead, or the reverse.
The person's landing yes covers that without being shown it, and autopilot, which never lands a
`commands` signal, would land such a change unasked.

## Outcome

- A change whose own `.sdlc/config.toml` sets, changes or removes `[commands]
  land_deploy_handover` gets the landing's `commands` signal, named with its value on the base and
  once it lands (`commands.land_deploy_handover: [] → [77]`), as the other close keys are, and so
  autopilot never lands it.
- `CLOSE_KEYS` stays pinned to `sdlc.py`'s `CONFIG_KEYS` (`test_close_keys_are_config_keys`), and a
  test shows a change setting the key gets the signal and one that doesn't, doesn't.
- The land skill's Step 1, the factory README and `docs/REFERENCE.md`, where they list the close
  keys, name it.
- `./check.sh` passes.
- **Moves O6:** a change that alters how a later deploy's exit reads is shown to the person and
  never landed by autopilot alone.

## Adds or removes

Adds one key to an existing list. Nothing underneath would do it instead: the list is the one place
the landing reads which config keys change what a close does.

## Affected

- **Area:** the factory's landing signals.
- **Files & components:** `plugins/factory/scripts/landing.py` (`CLOSE_KEYS` and its comment),
  `tests/test_land.py` or wherever `close_keys_set()` is tested, `plugins/factory/skills/land/SKILL.md`,
  `plugins/factory/skills/autopilot/SKILL.md` if it lists the keys, `plugins/factory/README.md`,
  `docs/REFERENCE.md`.
- **Downstream:** the person at the landing's question; autopilot's landings.
- **Contracts:** the landing's WAIT approves itself only when no change carries a signal (this adds
  one, never removes one); `landing.py` is `[review] sensitive`.

## Constraints

- No other close key's signal, words or order changes.
- Close's own reading of the key (from the base branch before the merge) doesn't change.

## Open questions

- None.

## Approach

Add `("commands", "land_deploy_handover")` to `CLOSE_KEYS` after `("commands", "land_deploy")`,
and widen the comment above it to say it holds the keys that decide what a close runs or how its
deploy's exit is read. `_close_value()` renders a list as JSON already. Add a test beside the
existing `close_keys_set()` tests: a change setting `land_deploy_handover = [77]` is named with
`base` `unset` and `lands` `[77]`; one leaving it as forked is not. Name the key in the land skill's
Step 1 list of `commands` keys, the README's list and REFERENCE.md's, and in the autopilot skill's
list if it has one.
