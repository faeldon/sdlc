---
id: 595
slug: pr-check-covers-a-switch
tier: 1
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:16Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-24-23
depends_on: [589]
serves: [O2]
origin: self
---

# 595 — pr-check covers a switch from solo: the issue register, and numbers GitHub won't reuse

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Most repos start solo and turn on `[git] land = "pr"` later. `sdlc.py pr-check`
(`cmd_pr_check()`, `scripts/closing.py`) is what tells such a repo it's ready. It checks the
tracker, numbering by GitHub's issues, a remote, `gh`, rebase merging, git's version and the base
branch. It misses two things that switch can break:

- **The register.** A register still in `.sdlc/work/inbox.md` is committed on the base branch by
  `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` (`cmd_inbox_commit()`). Under pull-request landing
  no pull request carries those commits, so they pile up as local-only commits that close and
  release stop on (REFERENCE.md, *Its limits*). On issues (`[register] backend = "issues"`), they
  aren't commits at all. 589 adds the move, `/sdlc:setup register` (`sdlc.py register --to
  github`), but nothing points a switching repo to it.
- **Numbers.** A solo repo numbered its changes from `.sdlc/last-id`. Under `ids_from: github`, a
  change's number is its issue's (`ids_mode()`). If GitHub's next issue number is at or below a
  number history already used, a new change takes a number twice, and two `NNN-slug` folders,
  branches and `Close` commits share it.

- **Moves O2:** a repo switching to pull requests never gets a change number twice, and never
  strands register commits on a base branch nobody pushes to.

## Outcome

- `pr-check` lists two more prerequisites, each `met`, `unmet` or `unknown` with what to do, and
  exits 1 while either is unmet:
  - **register**: `met` when `[register] backend` is `"issues"`. `unmet` otherwise, naming
    `/sdlc:setup register`, which moves it.
  - **numbers above history**: `met` when GitHub's next issue number is above every change number
    the repo has used (closed changes on the base branch, open change folders and branches, and
    `.sdlc/last-id`). `unmet` names the highest used and GitHub's next, and the way on. `unknown`
    when GitHub can't be read.
- `land-check` and `train --begin`, which already run `pr-check` first, refuse on either as they
  refuse on the others.
- REFERENCE.md's *To switch* list names both, and drops the limit the register line closes.
- Tests pin each new line's three states, on a fake tracker, and the exit code.
- `./check.sh` passes.

## Adds or removes

It adds two lines to an existing check, and one read to the GitHub tracker (the highest issue or
pull-request number, since they share a sequence). It changes no command's behaviour once a repo
is on pull requests. The factory's refusal of pull-request mode, which this seed once named, went
in 555, so there is nothing to remove.

## Affected

- **Area:** switching a repo to pull-request landing.
- **Files & components:**
  - `scripts/closing.py`: `cmd_pr_check()`;
  - `scripts/trackers/github.py`: a read of the highest issue number;
  - `scripts/sdlc.py`: the walk over used numbers, if no reader already gives it;
  - `docs/REFERENCE.md`: *Landing through a pull request*, *To switch* and *Its limits*;
  - `tests/test_pr*.py`.
- **Downstream:** every host that switches to `land = "pr"`.
- **Contracts:**
  - core never calls `gh`: the tracker reads GitHub, and core gets a dict;
  - `closing.py` is `[review] sensitive`;
  - `pr-check` changes nothing in the repo or on GitHub;
  - a number is matched with `names_change()`, never by prefix.

## Constraints

- `pr-check` stays read-only: it never moves the register or bumps GitHub's numbering, and only
  names the way on.
- When GitHub can't be read, the numbers line is `unknown`. It is never guessed `met`.

## Open questions

- What is the way on when GitHub's numbers are behind? Recommended: say how many issues short it is
  and leave the fix to the person (open and close placeholder issues, or wait). The plugin never
  files issues to pad the count.
- Does a repo with no register yet (a fresh setup) pass the register line? Recommended: yes, when
  `backend` is `"issues"`. A file backend with no `inbox.md` is still `unmet`, since the next
  `/sdlc:idea` would create one.

## Approach

In `cmd_pr_check()`, add `_found("register", …)` from `cfg["register"]["backend"]`, its way on
naming `/sdlc:setup register`. Add `_found("numbers above history", …)`: the highest used number
is the max of `closed_changes()`, `change_dirs()` and the branches `names_change()` reads, and
`.sdlc/last-id`. GitHub's next comes from a new GitHub tracker method returning the highest issue
or pull-request number (`None` when unreadable, giving `unknown`). Put both in `required`, so the
exit code and `land-check`'s refusal follow with no other change. Update REFERENCE.md's *To switch*
list, and remove the register line from *Its limits* where the issue register closes it. Test the
three states of each line with the fake tracker the `pr-check` tests already use.
