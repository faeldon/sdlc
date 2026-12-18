---
id: 452
slug: train-questions-name-the-host-commands-a-batch-sets
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T14:23Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-18-21
depends_on:
serves: [O6]
origin: self
---

# 452 — A landing's question names the host commands its changes set

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory landing asks one question for the whole batch, and the train's close steps then run
`sdlc.py close` for each change with no question of their own (`plugins/factory/scripts/landing.py`,
`land --close`). Close reads the host commands it runs per change: `commands.land_deploy` and
`commands.close_cleanup` (under `close_cleanup_runs`) from the base branch as it stood just before
that change's merge (`scripts/closing.py`, `_config_at(main, start)`), and `archive.command` and
`git.push` from the main checkout's config at the start of its close. In a train, both already
hold every earlier change in the batch that has closed.

The question reads them once. `land-check` names the deploy from the base branch as it is then
(`base_deploy()`), and autopilot's preview does the same at `--preview`. So when an earlier change
in a batch sets or edits one of those keys, a later close runs a command no question named, and
outside the repo for a deploy. A batch whose base had no deploy can even pass itself as
`by=auto`, and under autopilot the change that sets the key may be one no person read. Nothing
signals it: `land_signals()` raises sensitive and irreversible signals only from the host's
`[review]` lists, and `.sdlc/config.toml` is in neither by default, nor among autopilot's default
guards. 448's security review found this (its D3 and D5), and its landing filed it as this seed.

The question doesn't name the base's own cleanup either. `land_question()` and `land_shown()`
name only the deploy, and nothing in `landing.py` or `autopilot.py` reads `close_cleanup`,
`close_cleanup_runs` or `archive.command`, though close runs each.

Two nits 448 left go with it. `docs/REFERENCE.md`'s *Needs you* paragraph (around line 978)
describes each change waiting on the person and leaves out the open deploys `status` lists first
there, each a line of its own, as the deploy section (around line 165) and the board already say
(2026-12-18-22). And `tests/test_deploy.py` has no direct test that a close rerun with no
`pending` deploy entry reports `ran: false` with its reason and runs nothing; the nearest,
`test_a_failed_deploy_never_runs_twice`, never reaches that branch (2026-12-18-23).

## Outcome

- A change in a landing batch whose own diff sets, changes or removes a host command a close runs
  (`commands.land_deploy`, `commands.close_cleanup`, `commands.close_cleanup_runs`,
  `archive.target`, `archive.command`, `git.push`) carries a signal naming each key with its value
  on the base and its value once the change lands. What the change itself sets is measured
  against where it forked, never against a base that moved after, so a key only the base changed
  is never said to be the change's.
- The landing's question and its shown text name those commands, so the yes covers them, and a
  batch holding such a change never approves itself.
- The question and shown text also name the base's own cleanup when `close_cleanup_runs` is on,
  beside the deploy they already name; autopilot's preview names it too.
- Autopilot never lands a change with that signal: it holds it for the person, as it holds a
  person's step or a host probe's refusal.
- `docs/REFERENCE.md`'s *Needs you* paragraph says that open deploys are listed there first, each
  as a line of its own and not a change, in the deploy section's words (Nits taken in:
  2026-12-18-22).
- A test in `tests/test_deploy.py` reruns a close whose deploy entry was removed or marked failed,
  and checks its report reads `ran: false` with `its record holds no pending deploy` and that
  nothing ran (Nits taken in: 2026-12-18-23).
- **Moves O6:** a landing's yes covers every command its closes run, so a factory batch never
  runs one no person was shown.

## Adds or removes

Adds a signal kind, a clause in the landing's question and its shown text, an autopilot hold, a
sentence in REFERENCE.md and one test. Removing something underneath wouldn't do it: close
reading host commands from the config as it lands is what keeps a change from turning on its own
deploy (448 R3), so the fix is to show what an earlier change sets, not to read the config
earlier.

## Affected

- **Area:** the factory's landing and autopilot; close only as what they describe.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_signals()`,
  `SIGNAL_KINDS`, `land_question()`, `land_shown()`, `cmd_land_check()`),
  `plugins/factory/scripts/autopilot.py` (`land_batch()`, `preview_question()`),
  `plugins/factory/skills/land/SKILL.md`, `plugins/factory/skills/autopilot/SKILL.md`,
  `plugins/factory/README.md`, `docs/REFERENCE.md`, `tests/test_land.py`,
  `tests/test_autopilot.py`, `tests/test_deploy.py`. `scripts/closing.py` is read, not changed.
- **Downstream:** every person who answers a factory landing's question, and every autopilot run;
  hosts that set `land_deploy`, `close_cleanup` or a command tracker.
- **Contracts:** the landing's WAIT and autopilot's WAIT, what each approves (always Tier 2 here);
  `SIGNAL_KINDS` as a closed list, pinned by `test_every_signal_has_a_kind`; close reading its
  host commands from the config before its own merge, never from the change (448 R3); autopilot's
  holds.

## Constraints

- Close keeps reading its host commands as it does now; this changes what the landing shows and
  holds, not what close runs.
- `land-check` stays read-only, and the new signal runs no host command.
- Autopilot's preview question and the land skill's question stay worded by the script, quoted
  literally by their skills.
- A batch with no such change, and a base with no cleanup or deploy, reads exactly as today.

## Open questions

- ~~Does the signal fire on any change that edits a host-command key, or only when a later change
  in the same batch closes after it?~~ Resolved: any change; close reads `archive.*` and
  `git.push` live, so a change's own edit governs later closes and batches too (spec R1).
- ~~Is `git.push` a host command for this?~~ Resolved: yes, a close key with `archive.target`
  (spec R1, R5).
- ~~Is the land-check comparison enough, or should `land --close` also check before each close?~~
  Resolved: the land-check comparison alone; a mid-train edit is reviewed again or comes from a
  base whose own landing was asked (spec, approved as drafted).
- ~~Should close read `archive.command` as it reads the deploy, or is naming it enough?~~
  Resolved: naming it; close's reading is unchanged here (spec R6, Constraints).
