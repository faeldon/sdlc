---
id: 388
slug: memo-reach
tier: 2
impact: none
stage: shipped
created: 2026-12-15
opened: 2026-12-15T08:57Z
updated: 2026-12-15
shipped: 2026-12-15
idea: 2026-12-15-16
depends_on:
serves: [O5]
origin: self
---

# 388 — Extend the git-read memo to the paths tests reach directly

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

385 opened `git_memo()` for each whole command in `factory.py`'s `main()`
(`plugins/factory/scripts/factory.py:12122`), emptied at every write, child process, lock and
wait. But most of the suite never goes through `main()`: tests call a `cmd_*` function, a step
driver (`drive_train()`) or a helper directly, in process, so the memo is never open for them and
every read asks git afresh. A re-profile after 385 landed (2026-12-15, 10 cores, `-n auto`,
`--dist load`) shows the two biggest repeat readers barely moved:

- `_base()` (`factory.py:1313`), the base branch's name, runs `rev-parse --verify -q <ref>` on
  every call: 14,906 → 14,498.
- `_base_factory()` (`factory.py:915`), the base branch's `factory.toml`, runs `git show
  <base>:.sdlc/factory.toml` (and `_base()` again) on every call: 9,087 → 8,898.

Together that is about 23k of the suite's 231,968 git processes, and both have 66 callers across
the factory's scripts. 385's R11 also found the train driver's steps out of the memo's reach for
the same reason, so its bound on a train's git calls stayed at 588 rather than half. Any
in-process caller, not only tests, pays the same cost.

## Outcome

- The suite starts markedly fewer git processes than 231,968, counted the way the 2026-12-15
  profile counted them, with `_base()`'s and `_base_factory()`'s shares both well under half
  their figures above; the before and after are recorded in `notes.md`.
- A train of two driven by `drive_train()` makes fewer git calls than 385's bound of 588, and the
  test that pins it is lowered to the new figure.
- No read is stale: the tests 385 added for writes, child processes, locks and waits still pass,
  and a test proves a read after a write in the newly covered paths sees the write.
- `./check.sh` passes.
- **Moves O5:** the plugin's own gate, and every factory step a host runs in process, asks git
  less for the same answers, so a landing's gate and a build round's finish sooner on the same
  machine.

## Affected

- **Area:** `plugins/factory/scripts/factory.py`'s git reading (`git_memo()`, `_git()`,
  `_git_forget()`), and where a memo opens; possibly `landing.py`, `autopilot.py`, `holding.py`
  and `parking.py`, which share those reads through their binding.
- **Files & components:** `factory.py` (`_base()`, `_base_factory()`, `git_memo()` and the
  `cmd_*` entry points or `@command` wrapper), the loaded modules above, and the tests that pin
  git-call bounds (`tests/test_git_reads.py`, `tests/test_train.py`'s `TRAIN_GIT_BOUND` and
  `STEP_GIT_BOUND`, `tests/in_process.py`).
- **Downstream:** every factory command a host runs, and every test that calls a step in
  process. `sdlc.py` is out of scope unless the spec finds the same gap there.
- **Contracts:** `landing.py` and `autopilot.py` are `[review] sensitive`; the memo's rule that
  a write, child process, lock or wait empties it (385 R1–R4) must hold wherever it now opens.

## Constraints

- A memoised read is never stale: the emptying rules 385 set apply unchanged, and a read after
  any write in the same span sees the write.
- The train's and autopilot's loops still run with no memo across steps (385 R4): a memo opened
  per step must not outlive it.
- `factory.py` never imports `sdlc.py`; modules loaded by path keep calling shared reads as
  `factory.<name>`, so a test's stand-in still reaches them.
- No test may depend on the memo being open or shut to pass, beyond the tests that pin it.

## Open questions

- ~~Where should the memo open: in each `cmd_*` (a decorator on `@command`), in the step functions
  the train and autopilot drive, or by caching `_base()`/`_base_factory()` on their own, keyed on
  what they read (the config file's content and the ref's commit)?~~ Resolved: spec R1 (a
  decorator on every `cmd_*`, applied at binding for the loaded modules) and R5
  (`_base_factory()`'s read cached by the base's commit id); caching `_base()` alone rejected.
- ~~Does `sdlc.py` have the same gap (tests calling its `cmd_*` directly with no memo), and is it
  worth taking in here or in a change of its own?~~ Resolved: out of scope; `sdlc.py` has no git
  memo at all, a design of its own (spec, *Alternatives rejected*).
- ~~How low can the train-of-two bound go once steps are covered, and should R11's "half" bar from
  385 be restated?~~ Resolved: spec R9, the measured figure plus 10%, strictly below 588, with
  "half" dropped.
