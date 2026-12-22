# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-21-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding main locally. A team that reviews through pull requests
would want ship to push the branch and open a PR (its body carrying Closes #N), close to wait for
the merge on GitHub and then fast-forward from the remote, and the PR's review to stand alongside
ship's. An opt-in way of landing, not a default.
Theme: landing
Priority: low
Raised 2026-12-21; first filed as 2026-10-24-6.

## [2026-12-22-8] [nit] the status skill should say a put-back change's Landing line is a wait while its patch round runs

Left undone by 519-patch-round-lifecycle, filed as a nit when it landed: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that round. Left out: the spec names the land skill's prose alone, and an edit there puts `/sdlc:status`'s paid cases in scope.
See .sdlc/work/519-patch-round-lifecycle/notes.md in its commit.

Theme: docs
Paths: skills/status/SKILL.md
Cost: S
Value: med
Raised by: 519-patch-round-lifecycle

## [2026-12-22-12] [idea] /sdlc:status gives the orientation report, with more when the factory is enabled

One command to remember: the person invokes /sdlc:status whether or not the factory is enabled, and gets more when it is, rather than a separate orientation the supervisor gives. Its report becomes WHERE THINGS STAND (in progress, blocked, ready) and NEXT FOR YOU (numbered steps, the person's instructions first), with or without the factory; without it the groups are the board's columns and the register. The data stays in sdlc.py status alone, since an sdlc skill never runs factory.py: add to it what the factory's sweep, train and instruct --list show that status lacks, such as a step whose process is gone without a record and each instruction's how-to-check words. The factory judgment (land now or wait, weighing overlaps, checking each instruction against its own words) goes in a side file of the status skill, read only when config says the factory is enabled, so a host without it reads nothing more. The factory's prompts/orienting.md keeps its hook, and its update section points at status's report, so there is one layout, defined in the core. Nit 2026-12-22-8 edits the same skill and can be taken in.
After: 2026-12-22-7
Theme: status
Raised 2026-12-22.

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

## [2026-12-22-18] [bug] A check that times out reads as a failure, under one fixed 300 s limit

Every acceptance check runs under one fixed limit, CHECK_TIMEOUT = 300 in scripts/sdlc.py, with
no setting a host can raise. A check that runs longer is stopped and recorded exactly as a failing
one, with passed false and Verdict: FAIL in land-accept.md, the timeout seen only in its last
output line. A stacked train then ejects the change with "its acceptance checks failed on the
change as rebased ... ship it by hand", though nothing in it is wrong. In a host whose checks build
against a warehouse, one legitimate check took about 4.5 minutes and passed under the limit, then
timed out an hour later as a stacked check. Splitting the check is the only way past it, and that
edits checks.md after the landing's yes, so the landing asks again. A fix: a per-repo default (say
[checks] timeout, 300 when unset), optionally a per-check Timeout line in checks.md, and a timeout
recorded as one, in land-accept.md and in the train's reason, whose way on is to rerun or raise its
timeout rather than ship by hand. To see it: a check that sleeps past the limit fails, its record
saying FAIL with no word of a timeout.

Severity: med
Paths: scripts/sdlc.py, plugins/factory/scripts/landing.py
Issue: #528
Theme: landing
