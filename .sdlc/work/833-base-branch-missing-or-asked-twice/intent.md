---
id: 833
slug: base-branch-missing-or-asked-twice
tier: 1
impact: patch
stage: shipped
created: 2027-01-01
opened: 2027-01-01T15:34Z
updated: 2027-01-02
shipped: 2027-01-02
idea: [2027-01-01-21, 2027-01-01-14]
depends_on:
serves: [O4]
origin: self
---

# 833 — `retro` works with no base branch, and worktrees ask once which branch it is

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**The crash.** `sdlc.py retro`, `retro --report` and `retro --insights` end in a `TypeError` in a
repo that has no base branch and whose `.sdlc/config.toml` was never committed: a repo on a branch
that isn't `main`, with no `origin/HEAD`, tried before setup's commit. `_workarounds()` hands git the
missing branch as a revision, and only then checks whether there is one. `status` and `vet` work
there. With the config committed there is no crash, only by luck: git is asked for `<commit>..None`
and fails quietly.

**The repeated question.** Each worktree asks git which branch is the base, though every worktree of
a repo has the same answer. `_docs_lists_at()` asks whether the base branch exists just before a read
that would tell it. That is about 3,000 to 9,000 of the suite's 628,808 process starts, and a git
call or two in a command that reads several worktrees. It is small, and worth doing only beside
something else in this code.

## Outcome

- `retro`, `retro --report` and `retro --insights` exit 0 in a repo with no base branch, its config
  committed or not. Each workaround count is null with its reason, never 0.
- In one command, worktrees of one repo whose configs name no base share one answer. A worktree whose
  own config names a base keeps its own.
- `preflight`, run from a worktree, starts fewer git processes than before, and a test holds the
  count.
- Nothing any command prints changes otherwise.
- **Moves O4:** a retrospective can be read in a repo that hasn't settled its base branch yet.

## Adds or removes

Removes a git call that can't work, a repeated one, and a cache entry for each worktree. Adds no
setting, command or output. Setting `[git] base` in every repo would avoid both, but the usual repo
doesn't name one, and shouldn't need to.

## Affected

- **Area:** the base branch's one reader, and the retrospective's workaround counts.
- **Files & components:** `scripts/retro.py` (`_workarounds()`), `scripts/sdlc.py`
  (`_resolve_trunk()`, `_checkouts()`, `_docs_lists_at()`), `scripts/board.py` (`_copy_only()`), and
  their tests.
- **Downstream:** every command that reads the base branch, and the board.
- **Contracts:** none.

## Constraints

- `load_config()` stays the one reader of the config, and `_resolve_trunk()` the one place the base
  is decided.
- `trunk_refusal()` keeps its own check: it guards every command that writes, and it is the only
  place that would notice the base branch has gone.
- Git is never started just to find the cache's key.
- An `unset` answer is never kept, since the branch can still be made during the command.

## Open questions

None.

## Approach

**The crash.** In `_workarounds()`, ask `_log_blocks()` only when there is a base branch, in place of
asking and then discarding the answer. Tried in a scratch copy: this one change made all three
commands exit 0 in a repo whose config was never committed, one with no commit at all, one with no
`.sdlc/`, and one with its config committed.

**One answer for each repo.** `_TRUNKS` is keyed by the main checkout when `_COMMON_DIRS` already
holds the checkout's common dir and that dir is named `.git`, and by the checkout otherwise. Two bare
repos, or two submodules, can share a parent folder, so they keep their own keys. `_checkouts()`
already lists every worktree in one call: when its first entry holds a `.git` directory, it records
that as the common dir of each path it listed that has none recorded, so later calls of
`git_common_dir()` don't start git either.

**The repeated question.** `_docs_lists_at()` reads the file first, and asks whether the branch is
there only when that read fails, as `_config_at()` does. It still answers None for a branch that
isn't there, and the defaults for one that holds no config.

**The board.** It runs for hours and empties `_BASE_CONFIGS` at each reading but not `_TRUNKS`, so a
renamed base stays wrong until it restarts. One stale answer would now cover every worktree, so it
empties both.

**Tests**, each seen failing first:

- the three `retro` commands with no base branch, with the config committed, not committed, and with
  no commit at all, and each workaround count null with its reason;
- two worktrees of one repo ask once; a worktree naming its own base keeps it; two submodules, or two
  bare repos in one folder, never share;
- a base branch made during the command is found;
- `_docs_lists_at()` for a missing branch, a branch with no config, and one with a config that won't
  parse;
- a worktree naming its own `docs.product` still gets it;
- the number of git processes `preflight` starts from a worktree;
- the board gives the new base after a rename, with no restart.

Turned down, as the design notes say: a second reader of the config for the docs keys, keeping the
cache between the tests' in-process calls, and naming the base in every test repo.
