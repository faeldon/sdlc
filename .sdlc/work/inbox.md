# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

At handback (`stage NNN test`, and a patch round's `done`), print the facts that *Landing now, or
waiting* in `skills/status/factory.md` weighs: the other changes within a step of ready and their
steps, overlaps with them, the measured landing-gate time and the machine's load. Today the handback
prints only the run's cost, so the land-now, land-together or wait call is easy to skip. Seen
2026-12-23, when 539's patch round finished and was reported ready alone while 541 was minutes from
READY. Seed 2026-12-26-8 adds ready changes to a train already under way; this one comes earlier,
at handback, before any train begins.
Theme: landing
Raised 2026-12-23.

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

## [2026-12-24-10] [bug] A tracked name that isn't UTF-8 stops a release partway

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited. It was so before 543. Reading it with replacement characters isn't enough: the paths go back to git to be added and put back, so they have to round-trip.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.

Severity: high
Paths: scripts/sdlc.py
Theme: robustness

## [2026-12-24-19] [idea] Triage with the issue register labels and grills, never copies

With seeds on issues, an issue someone filed and a seed the plugin filed are the same object. Triage labels it, asks its author what is unclear, and records its verdict on the issue itself, so a teammate's machine never offers it again.
After: 2026-12-24-18
Theme: register
Raised 2026-12-24.

## [2026-12-24-20] [idea] Retro reads the issue register's history

After a repo moves its register to issues, the retrospective reads filed, retired, fixed and escaped from issue events, team-wide, and git history for the windows before, saying where it switched. It also counts the changes dropped through a pull request: since 554, such a drop leaves no Drop commit, only its issue closed as not planned with its reason and the stage it reached, so the retrospective reads those from the issue, and says their measured time and tokens are unrecorded rather than zero.
After: 2026-12-24-18
Theme: register
Raised 2026-12-24.

## [2026-12-24-21] [idea] Move a repo's register to GitHub issues in one approved step

A command, `sdlc.py register --to github`, behind one yes listing every entry: each open entry filed
as an issue through the issues backend, keeping its dated id in its entry marker, so no `After:`,
`Groups:` or `idea:` line needs rewriting and `REGISTER_SENDS` keeps a rerun from filing twice;
then `inbox.md` taken out of the tree and `[register] backend` set to `issues` in the same change.
Today `status` and `vet` name this seed when `inbox.md` is left over.
After: 2026-12-24-18
Theme: register
Raised 2026-12-24.

## [2026-12-24-23] [idea] Landing through pull requests requires the issue register, and pr-check covers a switch from solo

A repo that starts solo and later turns on `land = "pr"` is the common path. `pr-check` adds two
checks: the register is on issues (or it names `sdlc.py register --to github`, 2026-12-24-21, which
moves it), and GitHub's next issue number is above every change number history used, since
`ids_from: github` numbers changes by issue. The factory's refusal of pull-request mode, which this
once named, is gone since 555.
After: 2026-12-24-21
Theme: landing
Raised 2026-12-24.

## [2026-12-24-25] [idea] Setup asks whether changes land through pull requests

Today setup never asks about `[git] land`: a first setup only mentions it in its report, and a repo already set up stops before any question, so a host on the GitHub tracker updating to the release with pull-request support is never told it exists. Setup should ask it, beside attribution, on a first setup and once on an update, for a repo on the GitHub tracker: an unset `git.land` there makes `readiness` incomplete, so an updating host's setup nudge shows. The question shows facts the script reads through the tracker as its evidence, whether the base branch is protected and requires pull requests, whether an org owns the repo, and how many people pushed to the base branch lately (none on a new repo), and recommends `pr` only when they point that way. It runs `pr-check` before a yes, and the answer is written either way, `land = "local"` included, so it is asked once. On a first setup a yes starts the register on issues, with nothing to move; on an update it covers 2026-12-24-23's switch.
After: 2026-12-24-23
Theme: landing
Raised 2026-12-24.

## [2026-12-24-26] [nit] nothing guards the reason `*` is named only with a box.

Raised by the test review of 556-task-box-closing-reference, round 1: tests/test_pull_request.py:452: nothing guards the reason `*` is named only with a box. With `*` added back to `[-+*]`, every case here should still give the same output, but matching `"fix\n" + "* " * 20 + "x"` took 0.8 s in my trial and grew about fourfold per two more stars. A case in `test_prose_with_no_pair_is_sent_as_it_is` with a long run such as `"Fix:\n" + "* " * 40 + "x"` would hang on that regression

Theme: tests
Paths: tests/test_pull_request.py
Cost: S
Value: med
Raised by: 556-task-box-closing-reference (correctness)

## [2026-12-24-30] [idea] The factory tunes its own settings from what its runs show

`/sdlc-factory:tune`: `factory.py tune` prints the factory's settings in `.sdlc/factory.toml`
(slots, reviewers, rounds, light depth, models, efforts) beside its runs' figures, reading the
core's through its copies, with the same short prompt and the same three outlets as `/sdlc:setup
tune`. `round_check` and `land_rest` are core `[commands]` keys, which `sdlc.py tune` covers since
561.
Theme: machine
Raised 2026-12-24.

## [2026-12-25-7] [idea] The builder writes a comment only where the code can't say it

The builder writes a comment only where the code can't say it, and the code reviewer asks for any
other one to be removed. Allowed: an external reference (a URL, an upstream bug), a constraint the
code can't show (platform, performance, an invariant held elsewhere), or a pointer to the
requirement that sets it (490 R1). Not allowed: restating the code or a docstring, history or
narration, or a shortcut's justification, which is a DECISION or a note instead. The code
reviewer's CHANGE line sends an unneeded comment back to rework, so it is removed in the change,
never filed. Only what a change adds is judged. This is a prescription because no tool can judge
whether a comment is needed: a grep for excuse wording found 1 hit in the repo, a false positive.
Seen 2026-12-25: the last 20 landed changes added 315 comment lines, 17% of them citing a change,
a requirement or a URL.
Theme: simplification
Raised 2026-12-25.

## [2026-12-25-2] [idea] Correct "ship deletes the entry" to close in guide/process.md, templates/inbox.md and the idea skill's refusals

Left undone by 553-register-behind-one-interface, carried forward when it landed: Three more places say ship takes a seed's or a bug's entry out of the register, when close does, in its `Close` commit: `guide/process.md` (*Seeds*, "`sdlc.py ship` deletes the entry its `idea:` names"), `templates/inbox.md` ("that change's commit deletes the entry") and `skills/idea/SKILL.md` with the refusals `inbox-commit` prints ("its change removes it at ship"). R23 names three files and none of these; the guide needs `sdlc.py record`, and `templates/` is `[review] irreversible`.
See .sdlc/work/553-register-behind-one-interface/notes.md in its commit.
Raised 2026-12-25.

## [2026-12-25-12] [idea] Name the bisect attempt in the reviewer and arbiter prompts' "landing round runs check" clause

Left undone by 564-bisect-by-failing-tests, carried forward when it landed: The reviewer and arbiter prompts (`plugins/factory/agents/*.md`) say "a landing round always runs `check`". It still holds for what covers a change, the tip's `check`, but a change under a bisected tip now holds `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing reviewer reading that record could take one for the landing's gate; a clause naming the bisect attempt would close that. Left out: the spec doesn't name the prompts, and each is pinned.
See .sdlc/work/564-bisect-by-failing-tests/notes.md in its commit.
Raised 2026-12-25.

## [2026-12-25-19] [idea] Pin that a remote-taken round gate's `Changed:` digest matches the landing's for `land_rest`

Left undone by 571-builder-check-runs-remote-first, carried forward when it landed. Both the
remote-first round gate's `Changed:` digest and `land_rest_for()`'s paths come from
`_changed_with_fork()`, which leaves out the change folders, so `build/round-N.md` and reviews
written after the gate enter neither, and the digests should match. No test proves it: add one
where a `From: check` remote attempt, taken before the builder's report exists, still lets a host
that sets `land_rest` run it in place of the full `check`.
See .sdlc/work/571-builder-check-runs-remote-first/notes.md in its commit.
Raised 2026-12-25.

## [2026-12-26-1] [nit] move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

Raised by the security review of 575-remote-runs-when-it-pays, round 1: tests/remote_gate.py:331: move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: med
Raised by: 575-remote-runs-when-it-pays (contract)

## [2026-12-26-2] [idea] Prove or drop `_Run.once()`'s two skips with a lagging-listing test

Left undone by 558-register-on-github-issues, carried forward when it landed: R8's `_Run.once()` skips a `done` write and looks for a `sending` one on GitHub, but neither is what the rerun tests rest on: the fresh read in `plan()` already shows a landed holder or comment (so it is `skipped`), and the tracker's label, link and close calls compare first. With either skip broken, `test_a_stopped_filing_reruns_once` and `test_a_stopped_retirement_reruns_once` stay green; with the record's `resumed` read broken, both fail. A test whose listing lags a write (GitHub's search index does) would prove the two skips; or they could go, if the fresh read is judged enough.
See .sdlc/work/558-register-on-github-issues/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-25-26] [nit] a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Raised by the security review of 555-factory-lands-through-prs, round 1: plugins/factory/scripts/landing.py:3545: a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 555-factory-lands-through-prs (contract)

## [2026-12-26-5] [idea] The landing's yes covers its patch rounds

When a landing review keeps findings or a change's own gate fails, the train runs a patch round
itself, up to 3 per change per landing, the kept lines or the gate record as the builder's
direction, instead of putting the change back for a second yes. Each round is reviewed by the kind
of change it makes, always by the reviewer whose finding it fixes, beside the round check. It asks
again only when a patch changes the terms the yes showed, and stops on a loop the records show.
Partly reverses 456's "the landing never edits code"; autopilot still never patches.
Theme: landing
Raised 2026-12-26.

## [2026-12-26-7] [idea] A marshal agent plans the landing train and rules on its patch rounds

A read-only `marshal` agent, its own role, plans the stack's order at `train --begin` and rules on
every patch round past the first, on a loop the records show, and before a resolution is patched
again: CONTINUE, PUT BACK <change> or STOP. `train --run` checks its plan before taking any step.
Its goal is to land what can land on the yes's terms and put back what can't.
After: 2026-12-26-5
Theme: landing
Raised 2026-12-26.

## [2026-12-26-8] [idea] The marshal adds ready changes with no signal to a train under way

The marshal's plan may add a change that became ready mid-landing, but only one with no signal,
which would have landed without asking; one with a signal is proposed for the next landing.
`train --run` checks it against dependencies, the batch limit and the signals.
After: 2026-12-26-7
Theme: landing
Raised 2026-12-26.

## [2026-12-25-24] [nit] prune deleted files from the kept times in keep_times()

Left undone by 576-shards-split-by-time, filed as a nit when it landed: The kept times file never drops a file that was deleted or renamed: its old entry stays, carried in every scratch commit and never read by `split()`, which weighs only the files the tree has. Harmless at today's size; prune to the tree's test files in `keep_times()` if it ever grows noticeably.
See .sdlc/work/576-shards-split-by-time/notes.md in its commit.

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: low
Raised by: 576-shards-split-by-time

## [2026-12-26-11] [idea] Grilling marks a question that needs a spike, and the build offers it

Grilling gains one outcome: an open question it marks "needs a spike", with what would settle it.
/sdlc-factory:build on a seed whose notes hold an unanswered one offers the spike before drafting
the spec, and the build question names the spike's findings when there are some, so the yes sees
them. A feasibility question, one whose answer decides whether to file at all, is spiked during
the idea phase instead.
After: 2026-12-26-10
Theme: spike
Raised 2026-12-26.

## [2026-12-26-12] [nit] read pipeline_counts() once per retrospective

Left undone by 569-builder-lays-out-light-review, filed as a nit when it landed: `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in each.
See .sdlc/work/569-builder-lays-out-light-review/notes.md in its commit.

Theme: retro
Paths: scripts/retro.py
Cost: S
Value: low
Raised by: 569-builder-lays-out-light-review

## [2026-12-26-13] [idea] add real `- SKIP REVIEW:` replies to the skipped_reviews() cases

Left undone by 569-builder-lays-out-light-review, carried forward when it landed: `tests/test_run_records.py`: the `skipped_reviews()` cases are shapes the builder invented, since no real `- SKIP REVIEW:` reply exists yet; once the first light runs have them, add a few from a change folder's `build/` (round 1's code nit).
See .sdlc/work/569-builder-lays-out-light-review/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-14] [idea] Board's next step for a begin stop should not offer close by hand

Left undone by 583-left-out-at-begin-needs-you, carried forward when it landed: The board's next step for any landing stop reads `fix what it names, then /sdlc-factory:land NNN, or /sdlc:close NNN by hand` (shipped). For begin's stop the close by hand is no way on, as the branch is behind the base. The need itself names the right one.
See .sdlc/work/583-left-out-at-begin-needs-you/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-15] [idea] Groom the register: refresh, retire and group seeds against the code as it is now

`/sdlc:idea --groom` reads each open seed against the code as it stands and proposes, behind one
approval, which to reword (names and lines that moved, work a landed change already did), which to
retire (superseded, stale, duplicate) and which to retag, and which to build together, as
`/sdlc-factory:build <ids>` groups by the files they share. Status says `Groom due` once enough
changes have landed since the last groom and seeds name code that has changed since they were
filed. Old seeds drift as the code changes, and re-checking them by hand is slow.
Theme: register
Raised 2026-12-26.

## [2026-12-26-16] [idea] Make a builder's piped test runs count as evidence, so its report needs no mend

Builders run their tests through `| tail` while they work, then cite those runs. The evidence
check rightly refuses them (`CITED_PART_RUN`: behind a pipe the exit is the last stage's), and
each refusal costs a mend turn. 582 told the builder to cite only unpiped runs, yet four of
the six builds started this session needed the mend (581, 586, 587, 588), 588 among them though
its base already held 582's rule. Make a piped run's exit trustworthy mechanically: agent
shells run with `pipefail` on, or the evidence record keeps each pipe stage's exit.
Theme: evidence
Raised 2026-12-26.

## [2026-12-26-17] [idea] Warn before the remote gate's Actions budget runs out, and ask to raise it

When the private mirror's Actions budget is spent, GitHub refuses every remote gate and each
falls back to a full local run until the month resets. Nothing warns before that cliff: on
2026-12-26 it was found only by a local gate running. Have the remote gate forecast, from the
budget, this month's usage and the gates actually run, when the budget runs out, and signal a
fixed line when that is within a few days, which the person sees with the amount to raise it by.
The person raises it; nothing changes a budget unasked.
Theme: machine
Raised 2026-12-26.

## [2026-12-26-18] [idea] Offer both the hold and an immediate build when a change overlaps open ones, the script recommending one

When a change or seed only overlaps open changes, the build question keeps `yes` first and
leaves `yes, build once … land` as a typed answer, so the person has to know to type it (591's
question did this, with overlaps in the same code as four changes). Show both in the dialog
whenever an overlap exists: the hold first and marked recommended when an overlap is in the same
code, `yes` first otherwise, so either choice is one click. The answer pushed out of the four goes
to typed.
Theme: landing
Raised 2026-12-26.

## [2026-12-26-19] [bug] Agents may use only 6 of 18 slots, held back for a local gate that now runs remotely, and status hides it

Agent steps may lock only the slots a local gate leaves (`slot_range()`: the top
`slots - gate_weight + 1`, with a gate weighing three quarters of the pool), 6 of 18 here. Round
and landing gates now run on GitHub and hold one local core, so 12 slots sit idle while agents
queue: on 2026-12-26 581's reviewers waited up to 108 s at CPU 0.2×. `status` and the board say
"6 of 18 slots in use (agent 6)", which reads as free while the agents' room is full, so the
"slots full" wait looks false. The agents' room should follow how gates run, and the machine line
should show it (`agents 6 of 6`).

Severity: med
Paths: scripts/run_records.py, plugins/factory/scripts/machine_pool.py, scripts/sdlc.py, scripts/board.html
Theme: machine

## [2026-12-26-24] [bug] A private term outside a change folder passes a remote gate and lands

`tests/test_nothing_local.py` reads its private terms from `.sdlc/terms.local`, which is
gitignored and so absent on GitHub's runner, where round and landing gates now run first. There
it checks only its generic patterns. The landing's own leak scan (`train.leak_lines()`) reads only
the change folders. So a private term written into code or docs elsewhere passes a green landing
gate, and the next push publishes it. To see it: put a term from `.sdlc/terms.local` in a doc a
change edits, and land it through a remote gate; `./check.sh` run locally refuses it. A fix:
run that test locally after a remote landing gate passes, or scan the whole diff at landing.

Severity: high
Paths: tests/test_nothing_local.py, plugins/factory/scripts/train.py, tests/remote_gate.py
Theme: machine

## [2026-12-26-20] [nit] `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails.

Raised by the code review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14190: `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails. R12 says a row holds names and numbers only. That text could carry a path or a stack-trace fragment. A fixed phrase such as "branch-figures failed" would keep the row clean.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (correctness)

## [2026-12-26-21] [nit] rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Raised by the security review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (contract)

## [2026-12-26-22] [nit] the no-path check leaves out `why`, the one free-text field in the row

Raised by the security review of 584-spike-on-a-seed, round 1: tests/test_factory_spike.py:561: the no-path check leaves out `why`, the one free-text field in the row

Theme: tests
Paths: tests/test_factory_spike.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (contract)
