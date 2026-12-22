# 527-land-through-a-pull-request — entries

## [2026-12-22-19] [nit] Quote closing keywords in the intent's prose in the PR body

Left undone by 527-land-through-a-pull-request, filed as a nit when it landed: The pull request's body is the intent, and GitHub reads its closing keywords there as in a commit: an intent whose prose says "fixes #12" closes that issue on the merge, whatever its `closes:` line says. Quoting such words in the body would stop it.
See .sdlc/work/527-land-through-a-pull-request/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py
Cost: M
Value: med
Raised by: 527-land-through-a-pull-request

## [2026-12-22-20] [idea] Offer pr-check and `[git] land` in setup

Left undone by 527-land-through-a-pull-request, carried forward when it landed: `sdlc.py pr-check` is a command a person runs. `/sdlc:setup` could offer it, and could say `[git] land` exists, once somebody has switched a repo with it.
See .sdlc/work/527-land-through-a-pull-request/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-21] [nit] Have pr-check advise deleting merged branches

Left undone by 527-land-through-a-pull-request, filed as a nit when it landed: The branch a change was proposed on stays on the remote after the merge unless the repo deletes merged branches itself. `pr-check` could advise that setting too.
See .sdlc/work/527-land-through-a-pull-request/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: low
Raised by: 527-land-through-a-pull-request

## [2026-12-22-22] [nit] the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open

Raised by the security review of 527-land-through-a-pull-request, round 1: scripts/closing.py:2532: the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open

Theme: robustness
Paths: scripts/closing.py
Cost: M
Value: med
Raised by: 527-land-through-a-pull-request (contract)

## [2026-12-22-23] [nit] no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised

Raised by the test review of 527-land-through-a-pull-request, round 1: scripts/closing.py:2862: no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised

Theme: tests
Paths: scripts/closing.py
Cost: M
Value: med
Raised by: 527-land-through-a-pull-request (correctness)

## [2026-12-22-24] [nit] when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the next close removes the branch, so no ref holds them (reproduced); name the drop commit's parent instead, so `_unmerged()` still sees them

Raised by the security review of 527-land-through-a-pull-request, round 2: scripts/closing.py:3024: when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the next close removes the branch, so no ref holds them (reproduced); name the drop commit's parent instead, so `_unmerged()` still sees them

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 527-land-through-a-pull-request (contract)

## [2026-12-22-25] [nit] `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record stay (reproduced; nothing is lost); the `update-ref` expects the record's `commit`, so use the tip read at `verify` as the old value

Raised by the security review of 527-land-through-a-pull-request, round 2: scripts/closing.py:1816: `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record stay (reproduced; nothing is lost); the `update-ref` expects the record's `commit`, so use the tip read at `verify` as the old value

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 527-land-through-a-pull-request (contract)

## [2026-12-22-26] [nit] nothing pins that `pull-request.md`'s Step 3 passes `--approved <approves>`; without it a changed deploy is refused after every yes, so assert the flag in this test

Raised by the test review of 527-land-through-a-pull-request, round 2: tests/test_skills.py:677: nothing pins that `pull-request.md`'s Step 3 passes `--approved <approves>`; without it a changed deploy is refused after every yes, so assert the flag in this test

Theme: tests
Paths: tests/test_skills.py
Cost: S
Value: med
Raised by: 527-land-through-a-pull-request (correctness)
