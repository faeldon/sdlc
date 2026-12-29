---
id: 671
slug: sdlc-commands-read-git-once
tier: 2
impact: patch
stage: shipped
created: 2026-12-29
opened: 2026-12-29T01:57Z
updated: 2026-12-29
shipped: 2026-12-29
idea: 2026-12-29-3
depends_on:
serves: [O5, O6]
origin: self
---

# 671 — One sdlc.py command asks git each question once

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

One `sdlc.py` command asks git the same read-only question several times, because each helper
asks for itself what its caller already holds. Counted in the test run measured on 2026-12-29
(575,352 child processes, about 10 ms each):

- **A change's diff and status.** `cmd_preflight` computes the diff once per report part
  (`changed_paths`, three git processes a call, 22,549 in the run), and `cmd_ship` reads the
  diff twice and `git status` four times.
- **Where am I.** `main()` evaluates `repo_root()` twice, and the commands ask
  `--show-toplevel` again.
- **The base branch's config.** `_config_at` runs `rev-parse --verify` before every `show`
  (11,783 probes for 11,766 shows), though a show that succeeds proves the ref; `_host_cases`
  resolves a commit and has it verified again.
- **The worktree list and the ignore rules.** `worktrees` and `_checkouts` parse the same listing
  separately (20,511 listings), and `work_ignored` and `folder_ignores` ask `check-ignore` back to
  back, twice over in status and each board reading.
- **The base branch's files.** `factory.toml` and `config.toml` are shown from git by several
  functions in one read-only command, beside the cached `base_config()`.

The review's skeptics put the repeats at about 32,000 processes a test run on their low-risk list
and up to 43,000 with the pieces not yet established: estimates, overlapping. Every command a
person runs pays a few of them too.

## Outcome

- Each fact above is read once per command and handed down as a value. No module-level cache is
  added, so a write, a lock, a later command and every in-process test call still ask git afresh.
- `preflight` and `ship` print what they print today, for every part, and the standalone
  commands keep their own read and output.
- The count pins in `tests/test_git_reads.py` and the train's git bounds hold or fall; none rises.
- A run measured the same way (`data/spawnprof.py`, in the review's report folder) shows the
  named rows down: `changed_paths`, `_status_entries`, `_config_at`, the worktree listings,
  `repo_root` and `check-ignore`.

## Adds or removes

It removes repeated reads. It adds no rule, check, refusal or cache: a helper takes the value its
caller holds in place of asking git. One piece, re-keying the detected base name by common dir,
touches an existing cache and is taken only if a measurement shows it saves anything.

## Affected

- **Area:** the core script's read paths: preflight, ship, status, the board's reading, `main()`.
- **Files & components:** `scripts/sdlc.py`, `scripts/board.py`, and the tests that stand in for
  the functions whose callers change (`tests/test_findings.py`, `tests/test_next_up.py`,
  `tests/test_folder_ignores.py`, `tests/test_board.py`, `tests/test_preflight.py`,
  `tests/test_risk.py`, `tests/test_git_reads.py`).
- **Downstream:** every host: these commands run in every repo that uses the plugin. Behaviour
  must not change; only the number of git processes does.
- **Contracts:** `_config_at` stays a fresh read (close reads cleanup and deploy config as it was
  before the merge); `next_id` counts under `_main_lock()`; a failed read is never kept;
  `tests/in_process.py`'s `RESET` and `EXEMPT` name every module cache; no git call names `main`;
  the Windows rules for any `subprocess.run`. `scripts/closing.py` is not edited, though its calls
  run through `_config_at`.

## Constraints

- No cached value outlives the command that read it, and none crosses a write, the numbering
  lock or a child process. The design notes list the wider designs the review's skeptics refused
  (a cached base with a tip, a snapshot handed down the call sites, a blanket git memo in
  `main()`, one listing carried into `new`'s claim); none is built here.
- A part with no merge base stays None, never an empty list; every refusal in `ship` still comes
  before its first write, and its status read after the stamp stays its own.
- The board passes values within one `state()` and keeps none in a module global.
- No test is renamed, merged or deleted.
- `factory.py`'s own repeated reads, and close's and the retrospective's, are other seeds'.

## Open questions

- ~~One change, as asked here, or the reads with no signature change first (`main()`'s duplicate,
  `_config_at`'s probe, `_host_cases`) and the hand-downs after?~~ Resolved: one change, approved as drafted, its cut marked between R2 and R3
- ~~Do the hand-downs keep today's function signatures, going around the functions tests stand in
  for, or do those tests change with the code?~~ Resolved: the tests that stand in for a function on the hand-down path take the new keyword; every hand-down is optional and no test is renamed
- ~~`_config_at`: show first and ask `rev-parse` only when the show fails, or one `cat-file --batch`
  answering both?~~ Resolved: show first, `rev-parse` only when the show fails (spec R1)
- ~~Is the combined read of the root and the common dir taken? Only after a test shows one
  `rev-parse` answers both alike in a worktree, a subdirectory, outside git and on a bare layout.~~ Resolved: not taken
- ~~Is `work_ignored` folded into the one `check-ignore --stdin` call? Only after a test shows a
  directory pattern is still reported before the folder exists.~~ Resolved: taken, behind a test written first; the build stops and asks if that test fails (spec R6)
- ~~Is the detected base name re-keyed by common dir at all, given the two skeptics disagree on
  whether anything is saved?~~ Resolved: not taken; Verification names the row to look at after this change
- ~~Base files in read-only commands: reuse `base_config`, or hand a value down?~~ Resolved: a value handed down, for `factory.toml` in `status` and the board alone (spec R9)
