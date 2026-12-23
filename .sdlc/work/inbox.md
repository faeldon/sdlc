# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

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

## [2026-12-22-28] [nit] `instruct --set` can't clear a line's check words or name

Left undone by 531-instruct-skill, filed as a nit when it landed: `factory.py instruct --set` can replace a line's how-to-check words or its name but never clear one: an empty file is skipped. The instruct skill says so and offers a close and a new line. A `--clear check|name` would do it, if anyone wants it.
See .sdlc/work/531-instruct-skill/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py, plugins/factory/skills/instruct/SKILL.md
Cost: S
Value: low
Raised by: 531-instruct-skill

## [2026-12-23-1] [bug] The factory's spec edits stop on requirements numbered without R

`requirement_items()` in `plugins/factory/scripts/factory.py` reads a requirement only when it starts `R<n>.` (`REQ_ITEM_RE`). A spec-writer that numbers them as a plain list, `1.` … `25.`, gets specs whose items the factory can't see. So a person's answer that moves, adds, changes or drops a requirement stops the change: `verdicts` reads `D1 changes R25, but spec.md's ## Requirements holds no R25: edit spec.md by hand, then rerun`, even though item 25 is there. It should either read a plain-numbered item as `R<n>`, or the spec-writer and `write-spec` should only ever produce `R<n>.`, so every spec the factory writes is one it can edit.

To see it: a Tier 2 spec whose `## Requirements` items start `1.`, a blocking decision answered `change R1 to: …`, then `factory.py verdicts NNN --head <head>`, which stops with the line above. Met on 2026-12-22 by 535; specs now open number this way in 533, 534 and 537.

Severity: med
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/run_state.py, plugins/factory/agents/spec-writer.md
Introduced by: 241-requirements-the-factory-checks
Theme: robustness

## [2026-12-23-2] [idea] Defuse a linked issue URL after a closing keyword if GitHub follows it

Left undone by 532-pr-landing-hardening, carried forward when it landed: `defused()` quotes a reference that stands right after a closing keyword. A link whose text is words, "fixes [the crash](https://github.com/o/r/issues/12)", has the words between the two, so its URL is left as it is. Whether GitHub closes an issue by such a link can't be told offline: try it beside the quoted reference in the throwaway repo the spec's Verification names.
See .sdlc/work/532-pr-landing-hardening/notes.md in its commit.
Raised 2026-12-23.

## [2026-12-23-3] [nit] the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1.

Raised by the security review of 532-pr-landing-hardening, round 1: scripts/trackers/github.py:57: the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1. #12" are sent unquoted, as are `fixes&nbsp;#12` and `fixes [the bug](https://github.com/o/r/issues/12)`. I don't know that GitHub closes an issue from any of these, but the comment says the pattern errs towards a match. Allow `-`, `+` and `\d+[.)]` at a line start, and add these shapes to the person's throwaway-repo check

Theme: robustness
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 532-pr-landing-hardening (contract)

## [2026-12-23-4] [nit] the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

Raised by the test review of 532-pr-landing-hardening, round 1: tests/test_pull_request.py:1508: the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

Theme: tests
Paths: tests/test_pull_request.py
Cost: S
Value: med
Raised by: 532-pr-landing-hardening (correctness)

## [2026-12-23-8] [bug] A spec with a fenced example of placeholders reads as an unfilled template

`is_unfilled()` in `scripts/sdlc.py` counts every line matching `PROMPT_RE` (`^<[^>]`) and calls the file a scaffold at `UNFILLED_THRESHOLD` (2) or more, fenced code blocks included. A written spec whose example shows a layout with placeholder lines such as `<what the review says overall>` inside a ``` fence is read as the template, so `artifact_gaps()` reports "spec.md is still the template" and `sdlc.py ship` refuses to stamp it. `status` marks it `spec~` all along. It should skip fenced blocks, as `open_items()` beside it already does.

To see it: a Tier 2 change whose spec.md holds a fenced block with two lines starting `<`, then `sdlc.py ship NNN`, which refuses. Met on 2026-12-23 by 537, whose landing stopped at its commit step until the three lines were indented.

Severity: high
Paths: scripts/sdlc.py
Theme: robustness

## [2026-12-23-9] [bug] A train ejects a change whose refusal was fixed inside its uncommitted folder

After a landing command refuses a change, `train.py`'s reading retries the step only when `_worktree_print()` in `plugins/factory/scripts/train.py` says the worktree changed since. The print hashes `HEAD`, the status entries and `git diff --binary HEAD`. A change's own folder is untracked until its commit, so its status entry is one `??` line for the whole folder and `git diff HEAD` holds none of its contents: an edit to `spec.md` or any file in it leaves the print as it was. The reading then says "nothing in its worktree changed since it refused" and names `eject`, and the change leaves the train though its cause is gone. The print should hash the untracked files' contents too (the change's folder at least, `runs/` still left out).

To see it: a train whose `commit` step refuses on a fault in the change's folder (an unfilled-looking `spec.md`), fix that file, then `factory.py train`, which still names `eject`. Met on 2026-12-23 by 537, left out of its train after its spec was fixed.

Severity: high
Paths: plugins/factory/scripts/train.py
Introduced by: 400-landing-keeps-fix-and-retries-refusal
Issue: #530
Theme: landing

## [2026-12-23-10] [idea] PR landing: each person's register and retrospectives on a branch of their own

When a team lands through pull requests, each person's register and retrospective reports live
on their own register branch (sdlc/register/<login>) in the shared repo, never on the base
branch: inbox-commit, close and retro commit there, retro proposes direction and product doc
edits as a pull request, change numbers come from GitHub issues, and working alone is unchanged.
In PR mode every shared file on a protected base is trouble today: register ids from
`next_entry_ids()` collide across clones, inbox.md conflicts between branches, and the register
and retrospective commits can't land on a protected base at all. Change branches then carry only
the change. Retro's inputs stay shared (each `Close` commit's trailers, `Sdlc-Fixes:` included);
only the register's own figures and retro's record become personal. Triage warns, never hides,
when an issue is already claimed by a change or triaged by someone else. Forks and handing over a
change midway were weighed and left out.
Theme: landing
Raised 2026-12-23.

## [2026-12-23-11] [idea] PR landing: a team retrospective across every register branch

A team retrospective that reads every sdlc/register/* branch (open bugs, retired bugs, seed
follow-through, each person's reports) into one summary across the team. Once each person's
register and retrospectives live on their own branch (2026-12-23-10), a person's retro sees only
their own register figures, while what every landed change records is already shared on the base
branch. This gathers the personal parts back together for the team, by git reads of those
branches alone, without making any of them shared files again.
After: 2026-12-23-10
Theme: landing
Raised 2026-12-23.

## [2026-12-23-12] [idea] Seed notes written when an idea or bug is filed

/sdlc:idea and /sdlc:bug keep the entry short (title, a few lines of what and why, a bug's way
to see it, its key lines) and write the seed's design notes to an ignored
.sdlc/reports/notes/<id>.md when there is more than the entry says: a summary of what was
discussed and decided, or the supervisor's reading marked as such, shown in the filing question
so the yes confirms it; /sdlc-factory:build and /sdlc:intent pick them up for the spec. Today
notes are written only on the factory's seed path at build time, when the discussion may be gone
from the session. A seed nothing was discussed about, and an obvious one, gets no notes; notes
stay uncommitted as 486 decided, and a retired seed's notes go with it.
Theme: register
Raised 2026-12-23.

## [2026-12-23-13] [idea] Grill an unclear idea before filing it, and split one into several seeds

/sdlc:idea offers a grilling before filing an idea that is ambiguous or complex and wasn't
discussed: rounds of the decisions that can be settled now, each with a recommended answer that
yes accepts, facts looked up by read-only agents rather than asked, stopping when nothing is open
or the person says file now, its answers written into the seed's notes as the person's; and when
a grilled or discussed idea is better as several seeds, it recommends the split with why, and one
yes files them all, each with its After: line and its own notes. Today a thin idea is filed as
told, so the spec-writer guesses what it leaves open, and a discussion that ends in several seeds
is filed one /sdlc:idea run at a time, the After: ids typed by hand. The grilling follows the
design-tree method of Matt Pocock's grilling skill; it is offered, never forced, and runs in
plain text rounds, not dialogs; /sdlc:bug's one-yes filing from a report is the model for the
split.
After: 2026-12-23-12
Theme: register
Raised 2026-12-23.

## [2026-12-23-7] [idea] review-pr refuses a remote that uses an SSH host alias

Left undone by 537-review-a-teammates-pull-request, carried forward when it landed: A remote whose URL uses an SSH host alias (`git@github-work:o/r.git`) isn't known as GitHub's, so `review-pr` refuses there with "no remote of this checkout points at o/r". Read from `_remote_of()`'s pattern, not tried on a real one.
See .sdlc/work/537-review-a-teammates-pull-request/notes.md in its commit.
Raised 2026-12-23.

## [2026-12-23-14] [bug] Next up offers to build a seed whose change is shipped but not closed

`next_up()` in `scripts/sdlc.py` counts a seed as taken only when one of the changes it is given names it on its `idea:` or `fixes:` line. `status` gives it its `open` list (`scripts/sdlc.py:2879`), which leaves out every change at `stage: shipped` or `dropped`. So a change waiting on its close, or put back by a landing train, frees its seed: the seed is listed as ready, or `next in series`, with `/sdlc-factory:build <id>` beside it, and following that command would open a second change for work already shipped. A seed whose change is shipped should still read as being built until close removes it.

To see it: a change at `stage: shipped` that hasn't closed, whose `idea:` names a seed, then `sdlc.py status --all`, which lists the seed under Next up with a build command. Met on 2026-12-23 with 2026-12-22-14 (535, put back by a train) and 2026-12-22-15 (534, in its train).

Severity: med
Paths: scripts/sdlc.py
Theme: register

## [2026-12-23-15] [idea] Warn when open changes together push AGENTS.md's Architecture section past its cap

`test_agents_md_architecture_stays_a_map` caps AGENTS.md's `## Architecture` section at 400 lines. Each open change can fit under it alone, yet fail it once they stack: a train then ejects the later one at its gate, and someone trims the map by hand before it can land. `start` or `land-check` could add up the open changes' net lines in that section and warn before the train, so the trim is made in one change while it is still being built. Seen 2026-12-23, when 533, 534, 535 and 537 added 19 lines to a 394-line section and 534 was ejected.
Theme: landing
Raised 2026-12-23.

## [2026-12-23-5] [idea] Release deletes the sdlc-release branch a closed pull request left behind

Left undone by 534-release-through-a-pull-request, carried forward when it landed: A release whose pull request was closed, then made locally with the key back at `local`, leaves `sdlc-release` on the remote. A later release through a pull request refuses it and names the command that removes it; release could delete it itself, with the lease.
See .sdlc/work/534-release-through-a-pull-request/notes.md in its commit.
Raised 2026-12-23.

## [2026-12-23-6] [nit] the new stray-file refusal also catches the release's own leftovers.

Raised by the code review of 534-release-through-a-pull-request, round 2: scripts/closing.py:446: the new stray-file refusal also catches the release's own leftovers. If `after_bump` creates and stages a new file, and it, `prepare` or the commit then fails, the file is put back as untracked. The next run refuses it as "here untracked before the release" until someone removes it by hand; `tests/test_release_pull_request.py:322` does exactly that. When putting the files back through a pull request, delete the files the command created (tracked changes now, neither in `HEAD` nor in the untracked set from before it ran), or have the failure message say to remove them.

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 534-release-through-a-pull-request (correctness)
