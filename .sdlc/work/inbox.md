# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-23-2] [idea] Defuse a linked issue URL after a closing keyword if GitHub follows it

Left undone by 532-pr-landing-hardening, carried forward when it landed: `defused()` quotes a reference that stands right after a closing keyword. A link whose text is words, "fixes [the crash](https://github.com/o/r/issues/12)", has the words between the two, so its URL is left as it is. Whether GitHub closes an issue by such a link can't be told offline: try it beside the quoted reference in the throwaway repo the spec's Verification names.
See .sdlc/work/532-pr-landing-hardening/notes.md in its commit.
Theme: landing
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

## [2026-12-23-15] [idea] Warn when open changes together push AGENTS.md's Architecture section past its cap

`test_agents_md_architecture_stays_a_map` caps AGENTS.md's `## Architecture` section at 400 lines. Each open change can fit under it alone, yet fail it once they stack: a train then ejects the later one at its gate, and someone trims the map by hand before it can land. `start` or `land-check` could add up the open changes' net lines in that section and warn before the train, so the trim is made in one change while it is still being built. Seen 2026-12-23, when 533, 534, 535 and 537 added 19 lines to a 394-line section and 534 was ejected.
Theme: landing
Raised 2026-12-23.

## [2026-12-23-16] [nit] `_scaffold_left()` still reads prompt lines inside a fence

A written spec whose fenced example quotes one of the spec template's own prompt lines word for word is still refused as `template text left`. The case 540 fixed, the author's own placeholder lines, is done.
Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 540-fenced-prompts-arent-a-scaffold (correctness)

## [2026-12-23-18] [nit] metrics.requirements() counts an indented wrapped id line as a requirement

Left undone by 539-plain-numbered-requirements, filed as a nit when it landed: `metrics.requirements()` (`scripts/metrics.py`) counts an indented wrapped line opening `R1.`, `R1)` or `R1:` as an `R<n>` item, so close's `requirements=` for a plain-numbered spec holding one is wrong (1 instead of 3). The factory's reader no longer does; the two agree on every other plain spec tried.
See .sdlc/work/539-plain-numbered-requirements/notes.md in its commit.

Theme: correctness
Paths: scripts/metrics.py
Cost: S
Value: low
Raised by: 539-plain-numbered-requirements

## [2026-12-23-19] [idea] A numbered item with open bold past its R<n> id is read as a plain list

Left undone by 539-plain-numbered-requirements, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it.
See .sdlc/work/539-plain-numbered-requirements/notes.md in its commit.
Theme: correctness
Raised 2026-12-23.

## [2026-12-23-20] [nit] status's Bugs figures should count a shipped, unclosed change's fix as being built

Left undone by 541-shipped-change-holds-its-seed, filed as a nit when it landed: pre-existing: scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built.
See .sdlc/work/541-shipped-change-holds-its-seed/notes.md in its commit.

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 541-shipped-change-holds-its-seed

## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

At handback (`stage NNN test`, and a patch round's `done`), print the facts orienting.md's
*Landing now or waiting* weighs: the other changes within a step of ready and their steps,
overlaps with them, the measured landing-gate time and the machine's load. Then the supervisor's
land-now, land-together or wait recommendation can't be skipped. Seen 2026-12-23, when 539's
patch round finished and was reported ready alone while 541 was minutes from READY.
Theme: landing
Raised 2026-12-23.

## [2026-12-23-23] [idea] A simple-harness design rule in AGENTS.md and the review

Add a design rule to AGENTS.md and a failure class to .sdlc/REVIEW.md so every change applies the
simple-harness principles. Keep what controls what the model may do (the person's yes at each
stage that writes, the named pushes, the records ledger, risk read from the base branch); remove
what dictates how it thinks or organises its work; give a model facts or a tool rather than more
prose when it misses a step; use a Claude Code built-in (background sessions, `claude agents`,
messages between sessions, worktrees, plan mode) where one covers the job, keeping a script only
where it is a guard; and a change that adds a prescription says why a fact, a tool or a built-in
wouldn't do. The review's cost-and-simplification pass gains the class "a prescription added where
a fact, a tool or a built-in would do". The rule points at the product doc's Principles section
rather than restating it, and keeps AGENTS.md's Architecture section under its line cap, so it is
built once the retro has written that section. Decided 2026-12-23, after Boris Cherny's
bitter-lesson remarks, to adopt it as philosophy, remove scaffolding by default, and watch the
retro's figures rather than run A/B experiments.
Theme: simplification
Priority: high
Raised 2026-12-23.

## [2026-12-23-22] [nit] The board shows no issue links for a remote reached through an SSH alias

Left undone by 542-github-remote-through-ssh-alias, filed as a nit when it landed: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `scripts/board.py`, `_issue_base()`), so a repo reached through an SSH alias shows no issue links. Read from the code, not tried.
See .sdlc/work/542-github-remote-through-ssh-alias/notes.md in its commit.

Theme: robustness
Paths: scripts/board.py
Cost: S
Value: low
Raised by: 542-github-remote-through-ssh-alias

## [2026-12-23-24] [idea] A major release is the person's decision, never added up from changes

Today a change's `impact: major` (anything renamed, removed or moved) makes the next release a
major one, so retiring one skill made 2.2.0 a computed 3.0.0. A major version should mark a
release that changes what the product is to its users: a new direction, or a body of capability
that changes how they use it. Rename the change impact `major` to `breaking`, which raises the
minor version and leads the release notes under Breaking changes, and make a major only ever a
person's `/sdlc:release X.0.0`, planned in the direction doc's Next major release, which release
shows beside the version it proposes. History's `impact: major` is read as `breaking` for good.
This follows EffVer (JAX, Zarr, Matplotlib) and Django's practice of scheduled removals; the draft
wordings are kept with the supervisor.
Theme: release
Raised 2026-12-23.

## [2026-12-24-1] [idea] Cut the evidence check's citation rules to what a guard needs

The evidence check stops a builder report or behaviour check whose cited command doesn't match, as
cited, a call the session ran. Each never-ran stop so far was answered by reading one more shape
(337, 402, 414, 441, 473, 477, then 481 and 490 under M33), and spurious stops rose all the same,
to 0.81 per change from 0.67 (47 in 33 of 58 changes), never ran 23 of them and the behaviour
check 22 of those. Bug 2026-12-23-17 is the `cd` shape, and 540 was shipped by hand over it. Keep
the guard, a claim resting on a command that ran and its exit, and drop the rules on how a citation
is worded, matching a cited command to the session's own calls by what ran. Watch escapes, rework
and stops at the next retrospective, and put the rules back if one rises.
After: 2026-12-23-23
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-2] [idea] Cut orienting.md and the build skill to a goal and the facts the scripts print

The supervisor's prose is the plugin's largest: the build skill's SKILL.md is 12,744 tokens and
its seven side files 11,062 more, and `orienting.md` (12,509 bytes) is printed whole after every
summary. The build skill was edited by 8 of the window's 59 changes and `orienting.md` by 7. Much
of it says how to weigh and word what the scripts already print (status, sweep, verdicts, start's
question). Cut `orienting.md` to the goal and the reads, and the build skill's steps to what the
script doesn't already decide, keeping every WAIT and every guard. O7 measures these tokens per
release; watch stops and escapes at the next retrospective.
After: 2026-12-24-1
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-3] [idea] Let the builder lay out its own review at light depth

At light depth the factory runs a fixed panel (code and behaviour, test for a Tier 2, docs when a
path calls for it) whatever the diff holds. Reviewers were the window's most runs after the
builder (at Tier 2, behaviour 103, code 63, test 63, docs 59, security 49). Let the builder name
the reviewers its diff needs at light depth, the script keeping the full panel for a sensitive path
and refusing a list that leaves out one a rule requires. Watch escapes at the next retrospective,
now 0.12 per change by report date, and put the panel back if they rise.
After: 2026-12-24-2
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-4] [idea] Make plan.md the builder's choice at Tier 2

A Tier 2 change must have a `plan.md` (`TIER_ARTIFACTS`), which under the factory the builder
writes and no person reads before it builds. Requiring the file dictates how the builder organises
its work. Make it optional for a factory build, kept where the builder writes one, with vet and the
board reading its absence as sound; the spec stays required. It changes what a Tier 2 needs, so it
is a Tier 2 change itself.
After: 2026-12-24-3
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-5] [idea] Weigh factory.py agent against Claude Code's background sessions

`factory.py agent` starts every agent as a headless claude session, files its reply and keeps its
session for resuming. Claude Code now offers background sessions, `claude agents` and messages
between sessions, which may do part of that. Evaluate which parts a built-in covers and which are
guards to keep (the vouched records, the HEAD check, the machine slots). No snapshot of Claude
Code's built-ins was taken this window, so take one with `sdlc.py harness --probe` first. An
evaluation, never a swap.
After: 2026-12-23-23
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-6] [idea] Look again at ten tests their code moved past

Ten tests' code changed in 9 to 12 later changes since each was last touched: test_factory_sweep
and test_factory_depth (last 517), test_prompts (511), test_deploy (516), test_factory_seed,
test_lifecycles and test_patch_lifecycle (523), test_metrics (518), test_patch_round (519) and
in_process (529). Look again at each in one change (merge, rewrite, move or delete it), whose
review decides. The timed suite again ran out its 600 seconds while factory runs held the
machine, so no test is named for its time.
Theme: tests
Raised by the retrospective of 2026-12-24.

## [2026-12-24-7] [idea] A check never greps a multi-word phrase as one line of prose

The test review's commonest important finding this window was a check that couldn't fail: 16 of
its 17. Four were a multi-word phrase grepped against one line of a doc, which breaks on a rewrap
or can't fail (524 F2, 529 F4, 533 F5 fixed, 511 F3 answered wrong), and the same shape is a nit in
three of the five reviews of changes that escaped (241 F5, 456 F8, 488 F4). Make it a refusal the
script makes rather than a finding a reviewer keeps raising: vet, or land-check, flags a
`checks.md` command that greps a phrase of several words in a `.md` file.
Theme: tests
Raised by the retrospective of 2026-12-24.

## [2026-12-24-8] [bug] A temp path marked twice reads as <tmp><tmp>, so 544's scratch rule fails on Linux

CI's Linux job is red on main at a08be7b: tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
fails, the only failure of 8938. `run_records._marked()` writes the temp folder as `<tmp>` only as
a whole path, but a path that directly follows a mark already written still matches, so with the
temp folder at `/tmp` the text `<tmp>/tmp.a1/host` becomes `<tmp><tmp>.a1/host`. The same happens
on a Mac with TMPDIR=/tmp, where `/private/tmp/tmp.XYZ` is marked through `/private/tmp` and then
again through `/tmp`. 544's `_scratch()` then sees no `<tmp>/` path, and a citation led by a `cd`
home is refused as never run: on a Linux host, the `mktemp -d` shape 544 was built for. The
whole-path rule dates from 148-gate-records-redact-tmp; nothing leaned on it until 544. The
landing's gate runs on a Mac whose temp folder is under /var/folders, so it never sees the case.
To see it: TMPDIR=/tmp uv run --group dev pytest -q tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
What should happen: marking a text twice changes nothing, so `<tmp>/tmp.a1/host` stays as it is.

Severity: med
Paths: scripts/run_records.py, tests/test_evidence_record.py
Introduced by: 544-failed-scratch-move-stays-home
Theme: evidence

## [2026-12-24-9] [idea] Keep a leftover commit known as release's own when a proposal is killed before its record is written

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A proposal that replaces a leftover commit, killed between moving `refs/sdlc/proposed/sdlc-release` to its new commit and writing the record (`_make_release()` in `scripts/closing.py`), loses what said the leftover was release's own: the next run refuses it as a commit release didn't push, with the command that removes it. Nothing is lost or overwritten. Writing the record before moving the ref would close it, but a rerun that finds its commit already made would then have to set the ref too.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.

## [2026-12-24-10] [idea] A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited.

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited. It was so before 543. Reading it with replacement characters isn't enough: the paths go back to git to be added and put back, so they have to round-trip.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.
