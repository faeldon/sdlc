---
id: 618
slug: no-base-read-as-an-option
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-26T22:34Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-26-48, 2026-12-26-49]
depends_on:
serves: [O2]
origin: self
---

# 618 — No base branch or spike base reaches git as an option

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two places hand git a base it reads from a file a person can edit, positionally, with nothing
checking it first. Each was left undone by the change that found it and carried forward when it
landed.

- **2026-12-26-48, from 591.** `_resolve_trunk()` (`scripts/sdlc.py:825`) takes `git.base` as set
  (`if given: return given, "config"`, `:832`), any string. An option-shaped value, for example
  `--output=<file>` on `git log` or `git diff`, then reaches every git call that passes `trunk`
  positionally, and git reads it as an option: `trunk_refusal()` (`:858`) passes it to
  `rev-parse --verify -q refs/heads/<trunk>`, which a leading `-` survives, but the calls after it
  don't. Nothing in `sdlc.py` calls `git check-ref-format`.
- **2026-12-26-49, from 602.** A spike's `state.json` holds `base`, which `--begin` writes from
  `rev-parse --verify` (`plugins/factory/scripts/factory.py:14701`). `_spike_state()` (`:14601`)
  reads it back with no check, and two calls pass it to git positionally: `_spike_drop_branch()`'s
  `git log … f"{state['base']}..{branch}"` (`:14918`), and `_spike_begin()`'s resume, `git worktree
  add … state["base"]` (`:14721`). If someone edits `base` to begin with `-`, git reads it as an
  option and can write a file. 602's R17 (`_spike_names()`, `:14589`) guards the same kind of
  `state.json` edit for the spike's worktree and branch, but not for its base.

- **Moves O2:** a value from a config or state file never makes git write somewhere the person
  didn't ask for.

## Outcome

- A `git.base` that begins with `-`, or that `git check-ref-format --branch` rejects, is refused as
  a config problem: `_resolve_trunk()` never returns it, `trunk_refusal()` says why naming
  `git.base`, and no git call receives it. A valid name, set or detected, resolves as today.
- `_spike_state()` reads a `base` that isn't a full hex object id as no state, or the spike's
  commands refuse it with why; no git call receives it. A spike `--begin` wrote resumes and drops
  as today.
- Tests pin each: an option-shaped `git.base` (`--output=<path>`) is refused and leaves no file
  written; an invalid ref name is refused; a `state.json` whose `base` is `--output=<path>` makes
  neither the resume nor the drop write that file. Each fails on today's code.
- `./check.sh` passes.

## Adds or removes

Adds two checks, each where the value is read, so every caller after it is safe. Putting
`--end-of-options` before each positional use would do it at the call site instead, but `trunk`
reaches dozens of calls in `sdlc.py`, `closing.py` and the factory: one check where it is resolved
is smaller and can't be missed by a new call.

## Affected

- **Area:** core's config resolution (`git.base`) and the factory's spike.
- **Files & components:** `scripts/sdlc.py` (`_resolve_trunk()`, `trunk_refusal()`, and the
  config reading that surfaces the problem), `plugins/factory/scripts/factory.py`
  (`_spike_state()`, or `_spike_begin()` and `_spike_drop_branch()`), `tests/test_config_resolution.py`,
  `tests/test_factory_spike.py`, and `docs/REFERENCE.md`'s *The base branch* if it names what
  `git.base` accepts.
- **Downstream:** every command that reads the base branch, in every host; a refusal only for a
  value no working setup holds.
- **Contracts:** *The base branch: `git.base`* (a command that writes asks `trunk_refusal()` first;
  kept, and it now refuses one more case); the Windows rules (`encoding="utf-8"` on any new git call).

## Constraints

- A valid base, set or detected, resolves exactly as today, and `_TRUNKS`'s cache is unchanged.
- `check-ref-format` runs at most once per resolved name, never per git call.

## Open questions

- Whether an invalid `git.base` falls back to detection or stays refused. Recommended: refused, so
  a typo is never silently replaced by `main`.

## Approach

In `_resolve_trunk()`, refuse a given base that starts with `-` or that
`git check-ref-format --branch <base>` rejects, returning no trunk with a source that says why, so
`trunk_refusal()` names `git.base` and the reason, and `config` lists it as a problem. In the
factory, have `_spike_state()` treat a `base` that isn't a full hex object id
(`re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", base)`) as unreadable state, which the spike's
commands already refuse or start afresh from; check both callers keep that path. Tests beside the
existing ones in `tests/test_config_resolution.py` and `tests/test_factory_spike.py`, each in a
scratch repo asserting the `--output` file never appears.
