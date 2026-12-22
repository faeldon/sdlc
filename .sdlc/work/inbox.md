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

## [2026-12-22-7] [idea] Lifecycle tables: declared states, transitions and cross-lifecycle guards

Each lifecycle in the plugin has a reader that works its state out of the change's records (`patch_state()` for a patch round, the deploy record's `deploying`, `stopped` and `waiting`, the train's reading, `STAGES` for a change), but its transitions and the guards one lifecycle puts on another are never written down in one place: each command checks its own starting states inline, and factory.py's `STARTS` is only part of a transition table. So a reader can forget a state, and a guarded step can ask about the wrong ones, as bug 2026-12-22-6 did when the landing counted a stopped patch round and never a running one. The idea is a small table per lifecycle, beside its reader, declaring its states, each transition as from, to and the command that makes it, and the guards other lifecycles put on it (a change lands only while its patch round is none or done). State stays derived from the records, never stored, so there is no engine and no second copy of the truth. Tests enforce the tables: every reader handles every state, every declared transition happens when its command runs on a fixture in its from-state, and every guarded step refuses in each state its guard refuses. Each table is drawn as a diagram into `docs/PROCESS.md`, pinned by a test so the docs can't drift from the code. Patch round first, then deploys, the train and the change's stages, one lifecycle per change, each only if the one before earned its keep; the build loop's `verdicts` next is a scheduler, and stays out.
After: 2026-12-22-6
Theme: robustness
Raised 2026-12-22.

## [2026-12-22-8] [nit] the status skill should say a put-back change's Landing line is a wait while its patch round runs

Left undone by 519-patch-round-lifecycle, filed as a nit when it landed: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that round. Left out: the spec names the land skill's prose alone, and an edit there puts `/sdlc:status`'s paid cases in scope.
See .sdlc/work/519-patch-round-lifecycle/notes.md in its commit.

Theme: docs
Paths: skills/status/SKILL.md
Cost: S
Value: med
Raised by: 519-patch-round-lifecycle

## [2026-12-22-9] [nit] the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g.

Raised by the security review of 520-autopilot-ranking-file-safe, round 1: plugins/factory/scripts/autopilot.py:551: the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g. `- … 10 more (4 judged in scope by the supervisor) in <path>`

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 520-autopilot-ranking-file-safe (contract)

## [2026-12-22-10] [bug] Clicking a deploy card on the board opens nothing, and the board then misses a change

Found by the review of 521-board-page-tests-under-node.
pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`.

Severity: med
Paths: scripts/board.html, tests/test_board.py

## [2026-12-22-11] [nit] `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug.

Raised by the code review of 521-board-page-tests-under-node, round 1: tests/test_board.py:6781: `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug. Have it check that the error is the `replaceChildren` of null thrown in `paintDeploy`

Theme: tests
Paths: tests/test_board.py
Cost: S
Value: med
Raised by: 521-board-page-tests-under-node (correctness)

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
