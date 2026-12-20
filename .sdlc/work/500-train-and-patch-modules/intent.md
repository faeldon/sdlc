---
id: 500
slug: train-and-patch-modules
tier: 2
impact: none
stage: shipped
created: 2026-12-20
opened: 2026-12-20T12:02Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-13
depends_on:
serves: [O5]
origin: self
---

# 500 — Move `landing.py`'s train and patch-round code into modules of their own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`plugins/factory/scripts/landing.py` was 5,385 lines at the last retrospective (up 1,075 over its
window) and is 5,751 now. 27 of the window's changes touched it, and it is in 3 of the 9 changes
with an attributed escape (104, 139, 456). It holds several subjects at once, and the two largest
are not the landing itself:

- the train: its state (`TRAIN_STATE`, `write_train()`, `train_live()`), `cmd_train()` and its
  `--begin`, `--eject` and `--stop`, the reading that names each step (`_train_reading()`), the
  tip's gate and build and their reuse (`train_gating()`, `reusable_gate()`, `build_due()`), and
  `train --run`'s loop under `TRAIN_RUN_LOCK` (`RUN_STEPS`, `_run_plan()`, `_run_steps()`), from
  about line 3347 to 5160, some 1,800 lines; and beside it `cmd_resolve()`, the rebase that
  stacks a change and replays a resolution (`_replay()`, `_rebase_settling()`), about 400 more;
- the patch round's part of the landing: amending a patch round built since a change's commit
  into it (`patch_unamended()`, `patch_amended()`, `_patch_plan()`, `_amend_patch()`), about 125
  lines, while the patch round's own commands (`cmd_patch()`, `patch_verdicts()`,
  `patch_offer()` and their readers) live in `factory.py`, some 600 lines there.

Every reviewer of a change to `landing.py` reads the whole file at full depth, since
`[review] sensitive` names it, and a rule in the train is easy to miss beside the landing's
dispositions and signals. The machine code left `factory.py` the same way in 491
(`machine_pool.py`), as the evidence, autopilot, parking and holding code did before it: loaded by
path, bound to a live view of `factory.py`'s names, the line held by `tests/test_modules.py`.

## Outcome

- The train lives in a module of its own under `plugins/factory/scripts/`, loaded and bound as
  `landing.py` is, with a docstring that states its rules: the state in the git common dir, the
  steps the reading names, the tip's one gate and its reuse, the bisection and ejection, the run
  lock and `RUN_STEPS`, and that a branch moves only by the commands that print their undo.
- The patch round's code lives in a module of its own, the same way, with a docstring that states
  its rules.
- `landing.py` keeps `land`, `land --close`, `land-check`, the dispositions and signals, and is
  shorter by what moved; no behaviour changes: every test passes as it was, `tests/test_train.py`,
  `tests/test_patch_round.py` and `tests/test_land.py` included, with only how they reach a name
  changed where that has to.
- `tests/test_modules.py` holds each new line: a function lives in a module only when it is that
  module's or only code there calls it.
- `[review] sensitive` names each new module that takes code which moves a host's branches, so the
  train stays reviewed at full depth; and every copy core keeps of the train's files
  (`TRAIN_STATE`, `TRAIN_RUN_LOCK`, `TRAIN_LOG`) still pins against what it copies.

## Adds or removes

It adds two modules and moves code into them, and adds their paths to `[review] sensitive`; it
removes nothing a host or a person sees. Removing code instead would not do: the train, its run
loop, the resolve and the patch round are each in use at every landing.

## Affected

- **Area:** the factory's scripts.
- **Files & components:** `plugins/factory/scripts/landing.py`, `plugins/factory/scripts/
  factory.py` (the loaders, and the patch round's commands if they move), two new modules,
  `.sdlc/config.toml`'s `[review] sensitive`, `tests/test_modules.py`, the train, patch-round and
  land tests that reach names through `factory.landing`, `AGENTS.md`'s factory paragraph and the
  factory README where they say where a function lives.
- **Downstream:** `autopilot.py`, which calls the train through its binding; `scripts/sdlc.py`,
  `scripts/board.py` and `scripts/factory_records.py`, which keep pinned copies of the train's file
  names and read its state, lock and log.
- **Contracts:** modules loaded by path, never imported (`AGENTS.md`); `landing.py` is the one
  place the factory commits, through `sdlc`'s own `ship` and `close`; `[review] sensitive` is read
  from the base branch, so a change can't lighten its own review; core's copies pinned by
  `tests/test_modules.py`; the scripts run on Windows (no platform module imported at the top).

## Constraints

- No behaviour change: a pure move, every name the other modules or tests reach still reachable
  where they reach it, so a test's stand-in reaches it.
- The train's steps still run through `factory.FACTORY_SCRIPT`, never a module's own path.
- The commit stays in `landing.py` alone: the train module moves branches by the commands that
  print their undo, and commits nothing itself.
- The constants and paths core's copies pin against stay where the pins look, or the pins move
  with them in the same change.

## Open questions

- ~~Does `cmd_resolve()` and its rebase go with the train, or stay in `landing.py`?~~ Resolved:
  it goes to `train.py` with its rebase helpers; it reads and writes the train's state, and its
  `--onto` is the train's `resolve` step (spec R2, Design).
- ~~Does the patch round's module take its commands from `factory.py` too?~~ Resolved: yes, the
  commands and their own readers (spec R4); the record readers core's copies pin, `worktree_tree()`,
  `_patch_cfg()` and `_patch_command()` stay in `factory.py`, and the landing's amend commit stays in
  `landing.py` (spec R5, R8).
- ~~What are the modules called?~~ Resolved: `train.py` and `patch_round.py` (spec R1).
