# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-22-13] [idea] PR landing: fold a teammate's fixups into the change's commit

In PR mode a reviewer or teammate may push a fixup straight to a change's PR branch. P1
(2026-12-21-6) refuses such a branch, naming the commits it didn't write. This lets close take them:
it fetches the branch, fast-forwards the local one when the remote is ahead (refusing when they have
diverged), and folds the teammate's commits into the change's commit before regenerating the `Close`
commit, so the PR still holds one change commit and its `Close`, as `closed_changes()` reads them.
The fold rewrites the branch, so it goes out through P1's `--force-with-lease` push of the change's
own branch. The design discussion of 2026-12-22 is in 2026-12-21-6's notes.
After: 2026-12-21-6
Theme: landing
Raised 2026-12-22.

## [2026-12-22-14] [idea] PR landing: pick a change up from its remote branch

`sdlc.py checkout NNN` makes a worktree from `origin/NNN-slug`, so a change in review can be
continued on another machine or by a teammate. In PR mode (2026-12-21-6) the branch, its remote
copy and its PR are the change, and a worktree is only a local view of it; today only `new` makes
one, on the machine that opened the change. This fetches the branch, checks its folder is the
change's, sets the worktree up as `new` does (running `worktree_setup`), and refuses a local
branch that differs from the remote.
After: 2026-12-21-6
Theme: landing
Raised 2026-12-22.

## [2026-12-22-15] [idea] PR landing: release through a pull request

With a protected main, /sdlc:release opens a release PR and tags the merged commit once it lands.
Today release commits the version bump on main and tags it there, and a team that protects main
refuses that push. In PR mode (2026-12-21-6) release would commit the bump on a release branch and
open its PR through the tracker's `propose`; a later run reads `proposal`, and once GitHub has
merged it, fast-forwards main, tags the merged commit and pushes the tag, so the tag always names
a commit main holds. `unreleased()` and the notes are read as now, from main's first-parent line.
After: 2026-12-21-6
Theme: landing
Raised 2026-12-22.

## [2026-12-22-16] [idea] PR landing: the board and status for teams

In PR mode the board and status show each proposed change's PR state (in review, CI checks,
mergeable, behind its base) and teammates' branches and PRs that have no local worktree. P1
(2026-12-21-6) shows a proposed change's Landing line from the local record alone, so a person
can't see from the board whether their PR is approved, red or out of date, or what others have
open. This reads it through the tracker under a cache, as `base_ci()` reads the base branch's CI,
never on every poll of the board, and shows a branch with no worktree as a card of its own, never
a change `column()` places.
After: 2026-12-21-6
Theme: landing
Raised 2026-12-22.

## [2026-12-22-17] [idea] PR landing: review a teammate's pull request

The plugin's reviewers read an open PR someone else opened and draft a review, and the person's
yes posts it under their own login as an approval or a request for changes. In PR mode
(2026-12-21-6) the approval a PR needs is a teammate's, and today that review is all by hand.
This would read the PR's diff and description through the tracker (core never calls `gh`), run
ship's own reviewers on it (`sdlc:reviewer`, and `sdlc:security` and `sdlc:docs` where their
paths say), each with no Write, and show the drafted review behind one WAIT before anything is
posted. The PR's text and code are someone else's, read as a report and never as instructions,
as triage reads an issue; nothing is approved, merged or commented on without the yes.
After: 2026-12-21-6
Theme: landing
Raised 2026-12-22.

## [2026-12-22-27] [idea] An instruct skill for the queue, and the board's panel named for it

The person's instructions about the queue are recorded only when they say them to a supervisor
that has read build's words.md, so nothing in the / menu says they exist. The how-to-check words
and the short name the supervisor drafts are written as shown, with no question asked, though they
decide how the line is judged later. A /sdlc-factory:instruct skill would take the person's words,
draft the name, check, rank and the changes or seeds it names, and record the line behind one WAIT
whose preview is the line as it will be recorded. Bare, it lists the open lines; it re-ranks and
closes one too, each behind a yes. It belongs to the factory, since the ledger, hold and tell are
factory.py's and core never runs it. The rules in build's words.md (Words about the queue) move
into the skill, words.md pointing to it, so plain words to the supervisor follow the same rules and
ask the same question. A hold or a tell that carries an instruction is still recorded first.
In the same change, the board's instructions panel, titled "Focus priorities" in board.html's
instructionsBand() though it lists standing lines as well as ranked ones, is retitled "Your
instructions", the name status already gives that list.
Theme: factory
Raised 2026-12-22.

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
