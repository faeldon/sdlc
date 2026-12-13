---
id: 365
slug: land-probe
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T15:11Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-13-25
depends_on:
serves: [O6]
origin: self
closes: [361]
---

# 365 — Let a host check a change before the landing's gate

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A change can carry a test that can't pass on the base branch's data: for example, an
expected-values table that is still empty for something the change adds. The factory's round gate
runs the base branch's `[commands] round_check` (or `check`) in the change's worktree, which may
not reach the data the landing's gate does, and today the landing only finds out at its gate
(`gate <NNN> --land`, the base branch's `[commands] check` at the train's tip), after the train has
committed, stacked and spent a full gate, then bisected to the change at fault and ejected it
(issue #361).

`land-check` already reads each change before the question and raises signals the person weighs
(`land_signals()` in `plugins/factory/scripts/landing.py`), and it already runs one host command
read-only, the base branch's `[cases] scope`, from a fresh checkout of the base branch. But a host
has no way to tell it "this change can't pass here yet" before the train begins. The plugin can't
know what data a host's test needs: only the host can say.

## Outcome

- A host can declare, in its base branch's config, a check `land-check` runs for each change in
  the batch before the question, read-only and offline by the host's contract, as `[cases] scope`
  is; its answer for a change is a signal the landing's question shows, with the host's words for
  why, before any commit or gate.
- A change the host's check refuses is never landed without the person seeing why: the question
  shows the signal, and the batch can leave it out.
- With the key unset, nothing changes: no command runs and no signal appears.
- A check that fails to run, times out or prints what the script can't read is a signal of its
  own, saying so, never a silent pass.
- **Moves O6:** a factory landing spends its gate on changes that can land, and stops its person
  only for what the host itself flags.

## Affected

- **Area:** the factory's landing (`plugins/factory/scripts/landing.py`) and its config.
- **Files & components:** `land_signals()`, `cmd_land_check()`, the factory's config readers
  (`_base_factory()`, `DEFAULTS`), `plugins/factory/README.md`'s config block and landing section,
  `docs/REFERENCE.md`, the land skill's signal list (`plugins/factory/skills/land/SKILL.md`), tests
  in `tests/test_landing*.py`.
- **Downstream:** every host's landing question; autopilot, which lands only a batch with no
  signal, so a host's refusal holds the change there too.
- **Contracts:** the places the factory runs a host's command (`_run_check()`, `[cases] scope`'s
  read-only run from a fresh base checkout); `child_env()`; the land skill's WAIT and what its yes
  approves; a config key read from the base branch, never the change's own copy; the scripts run on
  Windows.

## Constraints

- The check is read from the base branch's config, so a change can't switch off or edit its own
  probe.
- It never writes in the change's worktree or the main checkout, and runs no paid step.
- It adds a signal only: it never ejects, drops or reorders a change by itself.

## Open questions

- ~~Where the key lives: a new `[land] probe` in `.sdlc/factory.toml`, or a `[commands]` entry in
  `.sdlc/config.toml` beside `check` and `round_check`?~~ Resolved: `[land] probe` in `.sdlc/factory.toml`, read from the base branch alone (spec R1).
- ~~What the check is given: the change's checkout (`{checkout}`, as `[cases] scope` is), its diff,
  or both; and whether it runs once per change or once over the batch?~~ Resolved: `{checkout}` and `{base}`, once per change (spec R4, R7).
- ~~How its answer is read: an exit code alone, or a last line the script reads for the host's
  reason, as a host's cases run is trusted for its last line alone?~~ Resolved: exit 0 with a last line `SDLC-PROBE: pass` or `SDLC-PROBE: refuse: <reason>`; anything else is unread (spec R5, R6).
- ~~Does it run in the change's worktree as it stands, or a fresh checkout of the base branch with the
  change applied, as the landing's gate will see it?~~ Resolved: from a fresh checkout of the base branch's tip, the change's worktree passed as `{checkout}` (spec R3).
