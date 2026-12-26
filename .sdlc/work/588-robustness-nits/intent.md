---
id: 588
slug: robustness-nits
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T02:26Z
updated: 2026-12-26
shipped: 2026-12-26
idea:
depends_on:
serves: [O6]
origin: self
---

# 588 — Pay down the robustness nits

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three small robustness gaps, each filed as a nit by the change that saw it:

- **A malformed run can raise after the verdict (2026-12-26-1, from 575's security review):** in
  `tests/remote_gate.py`, `check_seconds()` guards only the time parse. A job or step that isn't
  a dict (`job.get`, `s.get`) raises, and so does an aware time subtracted from a naive one
  (`end - start`). Either happens after the run's verdict is known, so a malformed `jobs` entry
  from `gh run view` turns a reading that should give `None` into an exception.
- **A resumed proposal falls through on `stale` (2026-12-25-26, from 555's security review):** in
  `plugins/factory/scripts/landing.py`, `_pr_propose()` takes a resuming train whose `close
  --check` says `stale` on to `close --approved` without knowing why it is stale. That is right
  when the stale is close's own unfinished push, and wrong otherwise: the base or the branch moved
  under a proposal the yes didn't see.
- **The kept times never drop a deleted file (2026-12-25-24, from 576):** `keep_times()` in
  `tests/remote_gate.py` merges each run's times into the kept file. A file that was deleted or
  renamed keeps its old entry for ever, carried in every scratch commit and never read by
  `split()`. It's harmless at today's size, but it only grows.

## Outcome

- `check_seconds()` gives `None` for any malformed `jobs` entry, rather than raising: a job or a
  step that isn't a dict, and a mix of aware and naive times. A test feeds each shape and gets
  `None`.
- A resumed proposal whose `close --check` says `stale` goes on to `close --approved` only when the
  stale is close's own unfinished push, as its record shows. Any other stale stops the train for
  `/sdlc:close NNN`, saying why. A test covers each.
- `keep_times()` keeps only the times of test files the tree still has. A test with a deleted
  file's entry shows it gone after a merge, and a failure still leaves the file as it was.
- `./check.sh` passes.
- **Moves O6:** the landing and the remote gate stop on what they can't read rather than going on
  past it.

## Adds or removes

It adds a guard and a stop, and prunes the kept times. Nothing underneath could do it instead:
each nit names the one place where the gap is.

## Approach

1. **`check_seconds()`:** move the step filter and the subtraction inside the guard, and skip or
   refuse a job or step that isn't a dict, so every malformed shape gives `None`. Its docstring
   says so.
2. **`_pr_propose()`:** when `stand == "stale"` and the train is resuming, go on only when close's
   proposal record says its own push was left unfinished (`PROPOSALS`, read through `close
   --check`'s `shown`). Otherwise stop with `_close_stopped()`, naming `/sdlc:close NNN`. Where
   close's `--check` gives nothing to tell them apart, stop: a stop is the safe side here. The
   landing's own record and `runs/land-step.md` say why. `landing.py` is `[review] sensitive`.
3. **`keep_times()`:** after merging, keep only the paths among the tree's test files, read as
   `split()` reads them, and write the file only when it changed.

Nits taken in: 2026-12-26-1, 2026-12-25-26, 2026-12-25-24.
