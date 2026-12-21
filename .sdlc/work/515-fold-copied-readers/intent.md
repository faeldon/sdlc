---
id: 515
slug: fold-copied-readers
tier: 2
impact: none
stage: shipped
created: 2026-12-21
opened: 2026-12-21T15:27Z
updated: 2026-12-22
shipped: 2026-12-22
idea: [2026-12-20-29, 2026-12-20-41]
depends_on:
serves: [O5]
origin: self
---

# 515 — Fold the readers two changes left copied: the untracked-path readers and the `KEPT_APART` pairs

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two landed changes left a reader written twice, each copy with its own rules, so a fix to one
leaves the other behind.

- **Two readers of untracked paths (2026-12-20-29, left by 484-landing-reuses-a-green-build-gate).**
  `factory._unseen_paths()` in `plugins/factory/scripts/factory.py` lists a checkout's untracked
  paths outside every change folder and the id counter (`COUNTER`), from `git ls-files --others
  --exclude-standard`, for the build gate's count of what a check can't see. `landing.
  _all_untracked_outside()` in `plugins/factory/scripts/landing.py` lists a worktree's untracked
  paths outside one change's own folder and `STATE_FILES`, from `git status` entries, the ignored
  ones included, for the landing's ship arguments and its stray-file refusal (four callers). They
  answer nearly the same question with different exemptions: all change folders against one,
  `COUNTER` against `STATE_FILES`, ignored files left out against kept. The seed calls them copies
  in two modules that need a pinned-copy decision, but `landing.py` is bound to `factory.py`'s
  names (AGENTS.md, *Modules loaded by path*), so one can call the other as `factory.<name>` with no
  pinned copy; what is left to decide is which exemptions each caller needs.
- **Nine pairs kept apart (2026-12-20-41, left by 495-one-record-reader).** 495 made
  `scripts/run_records.py` the one reader of a factory run's records, and
  `tests/test_modules.py`'s `KEPT_APART` lists the nine names still defined both there and in a
  factory script (`_terms`, `landing`, `_whole`, `gate_kind`, `look_mark`, `resolved_files`,
  `shown_items`, `REPLY_RE`, `capped_park`), each with a line on how the two differ. Several differ
  only in what they are given (a folder against its text, the config against its minutes), which a
  thin wrapper over the module's reader would keep; others may differ in what they mean. 495's spec
  asked first before merging any, since merging one changes a reader's fields, and the seed
  proposed a change per pair.

## Outcome

- One function decides which untracked paths of a checkout are outside a change, and the build
  gate's count and the landing's four callers each get their list from it, with the exemptions each
  needs named at the call. A test shows a path that one copy counted and the other didn't is treated
  as the spec says at each caller.
- Each `KEPT_APART` pair is either merged, the factory's name a wrapper over (or a use of) the
  module's reader, or stays apart with its reason sharpened in `KEPT_APART`. The list holds only
  pairs that differ in meaning, and `test_modules.py`'s check that each listed pair still differs
  passes.
- Every caller's behaviour is unchanged unless the spec names the change, and `./check.sh` passes.

## Adds or removes

It removes code: one of the two untracked-path readers, and the factory-side copy of each pair that
merges. It adds nothing but the parameters that carry each caller's exemptions, where one function
now serves callers that needed different ones.

## Affected

- **Area:** the factory's scripts and the shared record reader.
- **Files & components:** `plugins/factory/scripts/factory.py`, `plugins/factory/scripts/landing.py`
  (a `[review] sensitive` path), `plugins/factory/scripts/autopilot.py`, `evidence.py`,
  `parking.py`, `scripts/run_records.py`, `tests/test_modules.py` and the tests of each caller.
- **Downstream:** the build gate's unseen-path count, the landing's staging and its stray-file
  refusal, and every reader of the merged pairs: the board, `status`, close and the factory, through
  `run_records.py`.
- **Contracts:** `run_records.py` is pure and is the one reader of a run's records, loaded by both
  scripts with nothing bound into it (AGENTS.md, *Modules loaded by path*); `landing.py` is a
  `[review] sensitive` path, since it is the one place the factory commits.

## Constraints

- The landing never stages a file it didn't before, and never refuses one it allowed: the stray-file
  refusal and the ship arguments keep their outcomes on every case their tests cover.
- `run_records.py` stays pure: no subprocess, no import of `sdlc.py` or `factory.py`.
- A pair whose two sides mean different things stays apart; merging is never forced to shorten the
  list.

## Open questions

- ~~Which `KEPT_APART` pairs merge, and which stay apart? The spec reads each pair's two sides and
  their callers, and says.~~ Resolved: `_terms`, `resolved_files`, `shown_items` and `capped_park`
  merge (R5–R8); the other five stay apart with sharper reasons (R9).
- ~~Is one change enough for all nine pairs, or does the spec take those that differ only in what
  they are given, and leave the rest as seeds of their own?~~ Resolved: one change; nothing is left
  to become a seed.
- ~~Should the folded untracked-path reader live in `factory.py`, which `landing.py` reaches through
  its binding, or in `landing.py`, as one of the landing's own functions?~~ Resolved: in `landing.py`,
  as `untracked_outside()`, under `[review] sensitive` (R1, R4).
