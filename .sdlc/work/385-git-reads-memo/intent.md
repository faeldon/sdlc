---
id: 385
slug: git-reads-memo
tier: 2
impact: patch
stage: shipped
created: 2026-12-15
opened: 2026-12-14T22:50Z
updated: 2026-12-15
shipped: 2026-12-15
idea: 2026-12-12-3
depends_on:
serves: [O5]
origin: self
---

# 385 — Cache repeated git reads per command

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The test suite takes 11m35s on 10 cores (6,287 passed, profiled 2026-12-15) and starts 274,170
subprocesses, 99% of them `git`; system CPU (3,010 s) is nearly double user CPU (1,583 s), the cost
of forking the test process for each one. Most of them ask a question the same command has already
asked: `_all_checkouts()` runs `worktree list --porcelain` 26k times, `_base()` `rev-parse --verify
<base>` 15k, `_slot_dir()` `rev-parse --git-common-dir` 14.5k (an answer that never changes for a
checkout), `_rebase_branch()` under `change_dirs()` 12k, and `_base_factory()` reads
`<base>:.sdlc/factory.toml` afresh for each of its seven readers (`_mode`, `_land`, `_ui`, `_park`,
`_gate_jobs`, `_machine`, `_load_config`), 9k. `factory.py`'s `git_memo()` already keeps git's
read-only answers for a span and empties them on a write, but only `factory.py:803` and `:6543`
open it, and `sdlc.py` has nothing like it beyond `_TRUNKS` and `_MAIN_ROOTS`. Two tests,
`test_a_train_of_three_lands_as_three_closes` and `test_the_step_memos_change_no_step`, run
3,161 git commands between them, 22 of their 24.5 s; the slowest tests take 14–16 s alone and
38 s under the parallel run's contention. A real factory run pays the same cost on every step.

## Outcome

- A factory command asks git each read-only question once while nothing has written, and a
  `sdlc.py` command reads its change folders, its base and its common dir once.
- A whole-suite `-n auto` run, measured as the 2026-12-15 baseline was, starts markedly fewer git
  processes than 274,170 and takes less than 695 s of wall time; the change records both figures.
- `test_the_step_memos_change_no_step` runs under 10 s alone (seed 2026-12-12-3).
- `./check.sh` passes, and tests prove a read after a write, after a child process, and across an
  in-process step sees git's current answer, never a kept one.
- **Moves O5:** each factory step and `sdlc.py` command spawns fewer processes, so a host's runs
  cost less time and CPU.

## Affected

- **Area:** the factory's and core's git reading, and the test harness that runs landing steps
  in-process.
- **Files & components:** `plugins/factory/scripts/factory.py` (`main()`, `git_memo()`,
  `_git_call()`, `_git_forget()`, `_slot_dir()`, `_base_factory()`, `_all_checkouts()`), every
  site in `factory.py`, `landing.py` and `autopilot.py` that starts a child that could move a ref;
  `scripts/sdlc.py` (`_git()`, `change_dirs()`, `_change_trees()`, `_resolve_trunk()`);
  `tests/in_process.py` (`RESET`, `EXEMPT`'s `_GIT_MEMO`), and new tests.
- **Downstream:** every factory step and `sdlc.py` command a host runs, the landing train and
  autopilot included; the test suite and its gate time.
- **Contracts:** *Modules loaded by path* (`landing.py`, `autopilot.py` reach the memo as
  `factory.<name>`); `in_process.RESET`, which `test_every_module_cache_is_reset_or_named`
  enforces; the train's and close's locks, whose state must be read fresh; `landing.py` and
  `autopilot.py` are `[review] sensitive`.

## Constraints

- A kept answer must never outlive a write: a stale `worktree list` or base tip could land onto the
  wrong commit or miss a worktree close must remove.
- Reads of the working tree and the index (`status`, `ls-files --others`, `diff` against the
  tree) are never kept, as `_git_class()` already rules.
- No behaviour change a host can see but time: same output, same refusals, same records.
- `factory.py` still never imports `sdlc.py`; each keeps its own memo.
- Windows: nothing platform-specific is introduced.

## Open questions

- ~~Open the memo for a whole command in `main()`, or only around each command's reading phases?~~
  Resolved: `main()`, with every child process, lock and wait emptying it and an AST test keeping
  future call sites to that (spec R1–R4).
- ~~`in_process.py` refuses a step while `_GIT_MEMO` is open: should an in-process step start with
  a fresh memo of its own, and the parent's be emptied after it?~~ Resolved: yes, as a real
  process boundary leaves it (spec R6).
- ~~Which `sdlc.py` reads are worth a memo?~~ Resolved: none; `_change_trees()` gets a structural
  fix and the common dir becomes a per-checkout constant (spec R8, R9).
- ~~How much of the test-setup git belongs here?~~ Resolved: none; it is a fixture-template change
  after this one (spec, *Alternatives rejected*).
