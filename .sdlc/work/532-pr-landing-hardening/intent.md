---
id: 532
slug: pr-landing-hardening
tier: 2
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:16Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-22-20
depends_on:
serves: [O2]
origin: self
---

# 532 — PR landing closes the gaps its first phase left open

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

527-land-through-a-pull-request taught `/sdlc:close` to land a change through a pull request
(`[git] land = "pr"`). Its landing left seven nits and one seed in the register, each about PR
mode, and the person's instruction S2 ("build fully the GitHub pull request feature from the seeds
that we have now") takes all of them. This change takes nits 2026-12-22-19, 2026-12-22-21,
2026-12-22-22, 2026-12-22-23, 2026-12-22-24, 2026-12-22-25 and 2026-12-22-26, and the idea
2026-12-22-20.

- **An intent's prose can close the wrong issue** (2026-12-22-19, and the security review's
  2026-12-22-22, the same gap). The PR's body is the change's intent, and GitHub reads closing
  keywords in a PR body as it does in a commit. An intent whose prose says "fixes #12" closes
  issue 12 when the PR merges, whatever its `closes:` line says. `owns()` in `scripts/closing.py`
  guards against this only for the change's own number.
- **A recovery line can lose commits** (2026-12-22-24). When a dropped change turns out to have
  merged, the refusal near `scripts/closing.py:3024` tells the person to run `git reset --keep
  <the proposed commit>`. If the change was shipped again before the drop, that discards the newer
  commits, and the next close removes the branch, so no ref holds them. The review reproduced it.
- **A rerun can't finish** (2026-12-22-25). `close --unrecorded` after a refresh that stopped
  between its rebase and its record, and then a squash merge, fails at `delete branch` with the
  worktree already gone. A rerun then finds no worktree, so the branch and the proposal record
  stay. Nothing is lost, but nothing finishes it. The review reproduced this too: the
  `update-ref` near `scripts/closing.py:1816` expects the record's `commit` as its old value.
- **Two handoffs are untested** (2026-12-22-23). In this repo, close hands itself to `main`'s
  script and then to the merged one (`_handoff()`). No test runs a PR-mode close here, so neither
  handoff is exercised: proposing, or finishing with `--unrecorded` passed on.
- **A flag is unpinned** (2026-12-22-26). Nothing pins that `skills/close/pull-request.md`'s
  Step 3 passes `--approved <approves>`. Without it, a changed deploy is refused after every yes.
- **Setup doesn't mention PR mode** (2026-12-22-20, 2026-12-22-21). `sdlc.py pr-check`
  (`cmd_pr_check()`) lists what a repo needs before switching to PR mode, but it is a command a
  person has to know about: `/sdlc:setup` neither offers it nor says `[git] land` exists. And the
  branch a change was proposed on stays on the remote after the merge unless the repo deletes
  merged branches itself, which `pr-check` doesn't advise.

## Outcome

- A PR's body never closes an issue but the change's own and those on its `closes:` line. Closing
  keywords in the intent's prose are quoted or defused in the body, and a test proves an intent
  saying "fixes #12" opens a PR whose body would close nothing else.
- A dropped change found merged is told a recovery that keeps every commit the branch holds,
  naming the drop commit's parent, so `_unmerged()` still sees the newer commits. A test
  reproduces the shipped-again case and finds them reachable.
- `close --unrecorded` after a stopped refresh and a squash finishes on its first run: the branch
  and the proposal record are removed. A test reproduces the case.
- A test in this repo runs a PR-mode close through both handoffs, propose and finish, with
  `--unrecorded` passed on.
- A test pins that `pull-request.md`'s Step 3 passes `--approved <approves>`.
- `pr-check` says when the remote keeps merged branches, and how to turn their deletion on.
- `/sdlc:setup` says that `[git] land` exists and offers `sdlc.py pr-check`, for a repo that lands
  through pull requests, without changing what a repo landing locally is asked.
- `land = "local"` behaves exactly as today.
- **Moves O2:** a team landing through pull requests loses no commit and closes no issue by
  accident, and a stopped close always has a rerun that finishes it.

## Adds or removes

It adds a defusing step to the PR body, a check and a line to `pr-check`'s report, a mention in
setup, and tests. It changes two recovery paths in `scripts/closing.py`. Nothing underneath would
do it instead: the body has to carry the intent, and the two recovery paths are wrong as written.

## Affected

- **Area:** close's PR path and its checks, and setup's text.
- **Files & components:** `scripts/closing.py` (the PR body and `owns()`, the drop refusal near
  3024, the `--unrecorded` finish near 1816, `cmd_pr_check()`); `skills/setup/SKILL.md`;
  `skills/close/pull-request.md`; `scripts/trackers/github.py` if `pr-check`'s new check reads the
  remote's setting through it; `tests/test_skills.py`, and the PR-mode close tests;
  `docs/REFERENCE.md` (*Landing through a pull request*).
- **Downstream:** teams with `[git] land = "pr"`; the issues a PR's merge closes; setup's question
  for every host.
- **Contracts:** `[review] sensitive` paths (`scripts/closing.py`, `scripts/trackers/github.py`);
  core never calls `gh` (only the tracker does); every git step close takes is one git refuses when
  something would be lost; only `_push()` and `_push_change()` push, never forced but the one
  `--force-with-lease`; setup's WAIT and what it writes.

## Constraints

- No forced push beyond 527's one `--force-with-lease` on the change's own branch.
- `pr-check` stays read-only.
- Setup changes nothing for a repo that doesn't land through pull requests, and `readiness`'s
  `complete` still errs towards false.
- The existing close, push and adoption tests pass unchanged.

## Open questions

- ~~Quote the keywords (backticks), or drop the `#` from a number the change doesn't own? Either
  stops GitHub's parsing; the second changes what a reader sees more.~~ Resolved: the reference
  alone goes in backticks, every pair quoted (spec R1 to R4).
- ~~Does setup offer `pr-check` only when `[git] land = "pr"` is set, or whenever the tracker is
  GitHub?~~ Resolved: Step 6's report mentions it for any GitHub-tracked repo, the `complete` stop
  only with `land = "pr"` set (spec R15).
- ~~Can `pr-check` read the "delete branch on merge" setting through the tracker, or is that only a
  line of advice?~~ Resolved: it reads GraphQL's `deleteBranchOnMerge` in the query it already
  sends (spec R13).
