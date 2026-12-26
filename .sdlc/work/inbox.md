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

## [2026-12-26-23] [nit] check whether `_post_once()`'s `there()` skip is reachable, and remove it if not

Left undone by 587-pin-what-no-test-proves, filed as a nit when it landed: `register_github._post_once()` (triage's verdict comment) keeps its own `sending` skip, `there()`, which reads `verdicts(home)`, a read of its own, not `plan()`'s view. 587 looked only at `_Run.once()`; whether `there()` can ever find what a lagging listing hides is unchecked.
See .sdlc/work/587-pin-what-no-test-proves/notes.md in its commit.

Theme: robustness
Paths: scripts/register_github.py
Cost: S
Value: low
Raised by: 587-pin-what-no-test-proves

## [2026-12-26-28] [bug] A remote gate that falls back doesn't say why, and a slow runner spends its whole budget

When a remote gate exits 75 and the factory runs the local gate instead, the gate record keeps only the
last 80 lines of output, all of them the local run's, so the remote's "couldn't run: <why>" is lost.
On 2026-12-26, 585's round-3 gate fell back after one shard's `playwright install --with-deps` took 11
minutes on a slow apt mirror; the job hit gate.yml's 15-minute limit, the run read as cancelled, and
the gate took 27 minutes instead of about 10. Whether the job timeout or the 900 s budget fired is
unknowable from the record. See it: 585's build/round-3.gate.md names no reason for its fallback.
Fix: a `Fallback: <why>` line in the record; a short `timeout-minutes` on the install step (mirror's
gate.yml updated too); remote_gate.py's docstring saying a cancelled gate step is also 75.

Severity: low
Paths: plugins/factory/scripts/factory.py, .github/workflows/gate.yml, tests/remote_gate.py
Theme: machine

## [2026-12-26-29] [bug] An approving hold voids itself while the change it waits on is mid-landing

A hold waiting on a change that a landing train has taken in, but not yet closed, reads that change as
"names no open or closed change" (`dep_states()` gives `unknown`), so `release_state()` releases it
with `starts: false` and the person's yes is voided. On 2026-12-26, 596's "yes, draft the spec once
581 land" was voided at 581's commit step; nothing ran, but the yes must be given again. A change in a
train should still read as `waits` until its Close commit. Holds on 589, 591, 597 and 598 are exposed
the same way.

Severity: med
Paths: plugins/factory/scripts/holding.py
Theme: landing

## [2026-12-26-25] [idea] patch-mend for a train round's unreadable arbiter verified.md

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: A train round whose arbiter writes a `verified.md` the script can't read stops the train (`cause` `patch`) rather than mending it once, as a landing round's `mend` does. A `patch-mend` for the arbiter's own reply would keep the train going.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-26] [idea] move the land skill's commit-bullet dispositions to a side file

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: The land skill sits at 32,992 of its 33,000 bytes: the next addition to Step 3 needs another side file, or the `commit` bullet's disposition list moved to one.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-27] [nit] D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip".

Raised by the code review of 581-landing-yes-covers-patch-rounds, round 2: plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". This is still an open default. Tick D1, or amend the spec when the change lands.

Theme: docs
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 581-landing-yes-covers-patch-rounds (correctness)
