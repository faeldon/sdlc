---
id: 325
slug: cases-from-base-tree
tier: 2
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T05:19Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-12-08-26
depends_on: [311, 315, 319, 320, 321, 322]
serves: [O6]
origin: self
---

# 325 — A host's cases scope and runner run from the base branch's own tree

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

313 let a host declare its own skills' cases: `[cases] scope` and `run`, read from the base
branch's config (`_host_cases()`, `_config_at()`), so a change can't reword them. But both commands
run from the change's own checkout (`cwd=checkout` in `_host_scope()` and `_run_host_cases()` in
`scripts/sdlc.py`), so the code they run is the change's. 313's ship review found that a change can
print an empty scope (no `Skill evals:` note asked, no landing signal, so `by=auto` or autopilot
lands it) or a pass from its own runner. 313 narrowed it with `_scope_runner_edited()`: a change
that edits a file the command names reads as `unread`, or a skip for `run`. Code that script reaches
in other files (a module it imports, a map it reads, a `Makefile` target, `python -m`) is still the
change's own, still runs with no prompt inside `preflight` and the factory's `land-check`, and can
still decide its cases. REFERENCE.md says so, and tells a host to list its runner under
`[review] sensitive`, but nothing enforces it.

The register holds the idea and five nits 313's review filed against the same code:

- 2026-12-08-26 (idea): run `scope` and `run` from the base branch's own tree.
- 2026-12-08-24 (nit): a `scope` that times out is killed at `sh` only, so a child it started can
  outlive it, and on Windows `communicate()` waits for it past the 60 s limit.
- 2026-12-08-27 (nit): `_scope_runner_edited()`'s docstring still describes the `scope` guard
  alone, though `_run_host_cases()` calls it for `run` too.
- 2026-12-08-28 (nit): REFERENCE's `run` bullet doesn't say a runner's imported code can still
  decide its verdict.
- 2026-12-08-29 (nit): `_run_host_cases()`'s skip reasons put the runner's last line, uncut and
  unquoted, into the question, as `_host_scope()` no longer does since 313's F12.
- 2026-12-08-30 (nit): the guard compares only the resolved path, so a changed symlink, or a word
  after a `cd`, gets through.

## Outcome

- A host's `scope` and `run` run with the base branch's own tree as the code they execute: a
  checkout of the merge base the change was cut from, which the change can't edit, with the
  change's checkout given to them (as the working directory or an argument, as the spec decides)
  so `scope` still diffs what the change changed and `run` still exercises the change's skills.
- A change that edits the host's runner, anything it imports, or anything it reads from the tree
  can no longer decide its own scope, cap or verdict; a test where a change edits a module the
  scope script imports shows the base branch's answer, never the change's.
- The base tree's checkout lives outside every worktree, is made only when a host's `[cases]`
  command is about to run, and is removed or reused safely; nothing about it reaches a change's
  folder or the register.
- `scope`'s timeout kills everything it started, on POSIX and on Windows, and the 60 s limit holds
  (2026-12-08-24).
- Every reason taken from a host command's output, `run`'s included, is cut and quoted as
  `_host_scope()`'s is (2026-12-08-29).
- `_scope_runner_edited()` is retired, or kept only for what the base tree doesn't cover, with its
  docstring saying which (2026-12-08-27, 2026-12-08-30); REFERENCE's `scope` and `run` bullets
  say what the change can and can't decide, and drop the `[review] sensitive` advice if it's no
  longer needed (2026-12-08-28).
- In this plugin's own repo nothing changes: its `evals/` suite is not a host's `[cases]`.
- **Moves O6:** a host's own cases are a check the change under review can't switch off or fake.

## Affected

- **Area:** the skills' cases in a host (`scripts/sdlc.py`), and their docs
- **Files & components:** `scripts/sdlc.py` (`_host_scope()`, `_run_host_cases()`,
  `_scope_runner_edited()`, `_cases_report()`, `_sh()` or its callers for the process group),
  `docs/REFERENCE.md` (*Your own skills' cases*), `skills/ship/cases.md`,
  `tests/test_host_cases.py`
- **Downstream:** hosts that set `[cases]` (their `scope` and `run` now run against a base-tree
  checkout); `preflight`, `land-check`, `ship`, `run-cases` and the factory's `cases`, which call them
- **Contracts:** "The base branch: `git.base`" (no literal `main` in a git call); "never a stash";
  worktrees under `.claude/worktrees/` belong to changes, so the base tree lives elsewhere (the git
  common dir); "The scripts run on Windows" (the process group, `encoding=`, `as_posix()`);
  `READ_ONLY`, since `preflight` still runs `scope` unprompted

## Constraints

- No host command runs from the change's own tree: a host's `[cases]` code is always the base
  branch's.
- `preflight` stays read-only for the repo: the base tree's checkout writes nothing a change's
  folder, a checkout's index or the register holds.
- The host's documented contract (`{base}`, `{out}`, the JSON and the note) keeps working for a
  runner that diffs from its working directory, or says plainly what a host must change.

## Open questions

- ~~Does `scope` run with the base tree as its working directory and the change's checkout passed in
  a new `{checkout}` placeholder, or the other way round?~~ Resolved: the base tree is the working
  directory and `{checkout}` carries the change's checkout; a command without it runs nothing (spec
  R1, R4).
- ~~Where does the base tree live, and is it one detached worktree kept and moved per run, or a
  fresh one each time?~~ Resolved: a fresh checkout of the base tip under the system temp dir for
  each run, always removed, so runs never share one (spec R5 to R7).
- ~~Is `_scope_runner_edited()` still needed once the code is the base branch's?~~ Resolved: no,
  it is removed (spec R10).
