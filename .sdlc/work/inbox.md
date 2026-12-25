# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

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

## [2026-12-23-19] [idea] A numbered item with open bold past its R<n> id is read as a plain list

Left undone by 539-plain-numbered-requirements, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it.
See .sdlc/work/539-plain-numbered-requirements/notes.md in its commit.
Theme: correctness
Raised 2026-12-23.

## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

At handback (`stage NNN test`, and a patch round's `done`), print the facts orienting.md's
*Landing now or waiting* weighs: the other changes within a step of ready and their steps,
overlaps with them, the measured landing-gate time and the machine's load. Then the supervisor's
land-now, land-together or wait recommendation can't be skipped. Seen 2026-12-23, when 539's
patch round finished and was reported ready alone while 541 was minutes from READY.
Theme: landing
Raised 2026-12-23.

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

## [2026-12-24-10] [idea] A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited.

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited. It was so before 543. Reading it with replacement characters isn't enough: the paths go back to git to be added and put back, so they have to round-trip.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.

## [2026-12-24-11] [nit] say close, not ship, deletes a fixed bug's register entry

Left undone by 546-major-release-is-the-persons-decision, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes".
See .sdlc/work/546-major-release-is-the-persons-decision/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 546-major-release-is-the-persons-decision

## [2026-12-24-12] [idea] Cut AGENTS.md's Architecture section to a map of pointers

AGENTS.md's `## Architecture` is at its 400-line cap (`test_agents_md_architecture_stays_a_map`), about 5,100 words that every session and every factory agent loads through CLAUDE.md. Its opening says each rule's detail lives once, where its pointer leads, but the largest blocks restate that detail: *Writes before a WAIT* (30 lines) lists all ten exceptions in full, *The factory* (30) and *Autopilot* (21) restate `factory.py`'s and `autopilot.py`'s docstrings and the factory README, *Landing through a pull request* (25) restates `closing.py`'s docstring, *Updates* (25) lists four caches whose rules `updates.py` holds, and *Modules loaded by path* (21) names every module twice. Cut each block to what a session needs to find its way, about 300 lines in all, moving any detail no docstring holds yet into the docstring it points at, and keep the 400-line cap, so the headroom absorbs open changes that add to the map together. Seen 2026-12-24, when 543, 546 and 545 stacked to 404 lines and 545 was ejected at the landing gate. Build it alone, once 545 and 549, which edit AGENTS.md, have landed; with the headroom, 2026-12-23-15's warning may no longer be needed.
Theme: simplification
Raised 2026-12-24.

## [2026-12-24-13] [nit] Design philosophy points at the product doc's Principles

Left undone by 549-simple-harness-rule, filed as a nit when it landed: `docs/CONTRIBUTING.md`'s *Design philosophy* covers `AGENTS.md`'s ground for a person, and doesn't point at the product doc's *Principles*. Left alone: the Approach names three docs.
See .sdlc/work/549-simple-harness-rule/notes.md in its commit.

Theme: docs
Paths: docs/CONTRIBUTING.md
Cost: S
Value: low
Raised by: 549-simple-harness-rule

## [2026-12-24-17] [idea] The register behind one interface, filed through the script

Every read and write of the register goes through `sdlc.py`: `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` file, edit and retire entries by a script command instead of `Edit`, and close and the factory's landing reach it the same way. No behaviour changes; it is the base a GitHub-issues register plugs into, for teams landing through pull requests.
Theme: register
Raised 2026-12-24.

## [2026-12-24-18] [idea] A register on GitHub issues, for repos on the GitHub tracker

An opt-in backend: each idea and bug an issue labelled by kind, theme and priority, with `After:` as GitHub's "blocked by"; nits one issue per theme, each nit a comment; a seed's notes a comment approved at filing. Reads are cached, close's register step becomes safe to rerun, and building a seed turns its issue into the change's issue.
After: 2026-12-24-17
Theme: register
Raised 2026-12-24.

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

A command, `sdlc.py register --to github`, behind one yes listing every entry: each open entry filed as an issue, an old-id-to-issue map so a rerun files nothing twice, every `After:`, `Groups:` and `idea:` line naming an old id rewritten, and `inbox.md` taken out of the tree in the same change.
After: 2026-12-24-18
Theme: register
Raised 2026-12-24.

## [2026-12-24-22] [idea] The retrospective, setup's commit and a drop's record go through a pull request

Where `[git] land` is `"pr"`, a protected base takes none of the commits these make on the local base today. Each goes up as its own pull request, as release does now, so each developer's retrospective proposes its direction and product edits where code is reviewed.
Theme: landing
Raised 2026-12-24.

## [2026-12-24-23] [idea] Landing through pull requests requires the issue register, and pr-check covers a switch from solo

A repo that starts solo and later turns on `land = "pr"` is the common path. `pr-check` adds the register on issues (or the command that moves it), GitHub's next issue number above every change number history used, and the factory's refusal of pull-request mode.
After: 2026-12-24-21, 2026-12-24-22
Theme: landing
Raised 2026-12-24.

## [2026-12-24-24] [idea] The factory lands through pull requests

`/sdlc-factory:land` and autopilot refuse a repo whose `[git] land` is `"pr"`, so a solo user who built with the factory loses its landing the day they switch. The train proposes each change through close's pull-request path and finishes it once GitHub merges.
After: 2026-12-24-17
Theme: landing
Raised 2026-12-24.

## [2026-12-24-25] [idea] Setup asks whether changes land through pull requests

Today setup never asks about `[git] land`: a first setup only mentions it in its report, and a repo already set up stops before any question, so a host on the GitHub tracker updating to the release with pull-request support is never told it exists. Setup should ask it, beside attribution, on a first setup and once on an update, for a repo on the GitHub tracker: an unset `git.land` there makes `readiness` incomplete, so an updating host's setup nudge shows. The question shows facts the script reads through the tracker as its evidence, whether the base branch is protected and requires pull requests, whether an org owns the repo, and how many people pushed to the base branch lately (none on a new repo), and recommends `pr` only when they point that way. It runs `pr-check` before a yes, and the answer is written either way, `land = "local"` included, so it is asked once. On a first setup a yes starts the register on issues, with nothing to move; on an update it covers 2026-12-24-23's switch.
After: 2026-12-24-23
Theme: landing
Raised 2026-12-24.

## [2026-12-24-26] [nit] nothing guards the reason `*` is named only with a box.

Raised by the test review of 556-task-box-closing-reference, round 1: tests/test_pull_request.py:445: nothing guards the reason `*` is named only with a box. With `*` added back to `[-+*]`, every case here should still give the same output, but matching `"fix\n" + "* " * 20 + "x"` took 0.8 s in my trial and grew about fourfold per two more stars. A case in `test_prose_with_no_pair_is_sent_as_it_is` with a long run such as `"Fix:\n" + "* " * 40 + "x"` would hang on that regression

Theme: tests
Paths: tests/test_pull_request.py
Cost: S
Value: med
Raised by: 556-task-box-closing-reference (correctness)

## [2026-12-24-27] [idea] A builder's own whole check counts as its round's gate when the tree hasn't changed

A builder may run `factory.py check <n>` itself, and nothing caps it or reuses what it proves: `cmd_check` proves nothing to the script, so the factory then gates the same tree again. A host measured a builder run it twice in one change, about 9.5 minutes each, the first waiting for gate slots, and then the round's own gate ran on the same build. Either take a green `check` on a tree unchanged since as the round's gate attempt, recorded and vouched as the gate's own, or cap `check` at one a round with a line saying why. Only builder.md's wording stands in the way today.
Theme: machine
Origin: host
Raised 2026-12-24.

## [2026-12-24-28] [idea] A read-only command an agent runs takes no machine slot

Under per-command slots every Bash call an agent runs takes its slot while it runs, `sed`, `grep` and `cat` included, and agents together hold at most the pool less a gate's weight plus one. A host running three or four builds beside a landing's check measured its trivial reads at a p90 of 26 to 36 seconds, 94 of them taking 27 minutes in one builder, 7 over a minute, and one heredoc hitting the 420 s timeout. A command the script's read-only list passes (`READ_ONLY`) holds nothing heavy, so `command-run` could run it at once without taking a slot, as it runs a harness hook.
Theme: machine
Origin: host
Raised 2026-12-24.

## [2026-12-24-29] [idea] Setup tunes a host's sdlc settings from what its history shows

`/sdlc:setup tune`: a read-only `sdlc.py tune` prints each config key with its value, its default and the figures that bear on it, `unmeasured` where no record holds one; the skill's short prompt gives the goal (changes done faster without weakening review) and proposes config edits behind setup's one question, host code changes as seeds, and plugin gaps upstream.
Theme: machine
Raised 2026-12-24.

## [2026-12-24-30] [idea] The factory tunes its own settings from what its runs show

`/sdlc-factory:tune`: `factory.py tune` prints the factory's settings in `.sdlc/factory.toml` (slots, reviewers, rounds, light depth, models, efforts, `round_check` and `land_rest`) beside its runs' figures, reading the core's through its copies; the same short prompt and the same three outlets.
After: 2026-12-24-29
Theme: machine
Raised 2026-12-24.

## [2026-12-25-1] [nit] Release's question names the leftover it replaces after a stopped proposal too

Left undone by 557-release-leftover-kept-through-a-kill, filed as a nit when it landed: `_release_question()` names a leftover commit it replaces ("in place of `abc1234`") only with no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. Read in the code, not run; the same before 557.
See .sdlc/work/557-release-leftover-kept-through-a-kill/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py, tests/test_release_pull_request.py
Cost: S
Value: low
Raised by: 557-release-leftover-kept-through-a-kill

## [2026-12-25-6] [idea] Bisect a red train tip by its failing tests, not by full gates

When the gate at a train's tip fails, find the change at fault by running only the test ids that
failed there on each prefix, and fall back to the full gate on a prefix when the failure isn't a
test id (ruff, plugin validate). The new tip after an ejection still gets the full gate. Seen
2026-12-25: train 2 ran 4 full gates of 6–7 minutes each to find one failing test in 559.
Theme: landing
Raised 2026-12-25.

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

## [2026-12-25-8] [idea] Run the build-round gate on GitHub Actions, off this machine

This repo's `check.sh` gains `--remote`, and `[commands] round_check` points at it, so a factory
build round's gate runs on GitHub Actions instead of this machine. It builds a throwaway commit of
the worktree with a temporary index (`git commit-tree`, so no branch, index or `HEAD` moves),
pushes it to a private gate mirror repo under `refs/gates/<id>`, dispatches a workflow that splits
the round's tests across 4 shards on standard runners, polls it every 30 seconds or so (the API
allows 5,000 calls an hour), exits with its result and deletes the ref. `check`, `land_rest` and
`bisect_check` stay local, so everything that lands is still gated on this machine. Measured fit
lowers the round gate's local weight after about 18 runs, with no plugin change. Seen 2026-12-25:
13 round gates ran a median 9.4 min and waited a median 8.2 min for slots (50 min at worst), while
5 landing gates ran 7.1 min and never waited. Remote, a round gate would take about 6.5–7 min
(0.5 push, 0.5–1 runner start, 1.5 setup, about 4 of tests), at about $0.18 a gate, $90–110 a
month at 20 a day after GitHub Pro's $18. GitHub Free runs 20 jobs at once, so 5 gates at once at
4 shards. The private mirror keeps work in progress and run records off the public repo, and the
leak scan stays ahead of anything public. Its intent must answer one design question: this is a
push that no question stands behind, to a scratch ref on a private mirror. If gates on an idle
machine come out slower, a later change can let the factory run the remote form only when the gate
would wait (`[commands] round_check_remote`).
Theme: machine
Raised 2026-12-25.

## [2026-12-25-11] [idea] Size each agent command by its own kind, not one shared estimate

The machine pool reserves cores for every command an agent runs from one shared history per step
and level (`machine_pool.measured_cores()`, the 90th percentile of the last 20 rows), so a quick
`ruff check` or one test file reserves what a full `pytest -n auto` run used. Seen 2026-12-25: of
the last 79 agent commands the median used 0.9 cores, the 90th percentile 2.4 and the 95th 10.3,
yet each command reserved 10.1 cores. 564's builder held 10.1 for a command that had just started,
so 565's builder's command waited as "cores busy" (10.1 + 10.1 over 18 cores) while the load was
6.3; 554's builder had commands refused after waiting 5 minutes each. Key the measured history by
the command's kind (a full suite, `pytest -n auto` or `./check.sh`, against everything else, or by
its first words), so a small command reserves what small commands use, and let a command that has
run a while be counted by the load it shows rather than its reservation alone. `status`'s and the
board's "cores busy" should also say when the wait is a reservation rather than load. 560 takes
read-only commands out of the pool; this sizes the rest.
Theme: machine
Raised 2026-12-25.

## [2026-12-25-9] [nit] drop `_wrong()`'s unused `role` parameter and its caller in `_judged()`

Left undone by 563-behaviour-evidence-by-what-ran, filed as a nit when it landed: `evidence._wrong()` keeps a `role` parameter it no longer reads, now that its `RUNS_THE_CHANGE` branch is gone (563): drop it with its one caller in `_judged()`.
See .sdlc/work/563-behaviour-evidence-by-what-ran/notes.md in its commit.

Theme: refactor
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 563-behaviour-evidence-by-what-ran

## [2026-12-25-10] [nit] make `EVIDENCE_NOTE` say the citation check is the builder's and resolver's alone, and a behaviour record is judged alone

Left undone by 563-behaviour-evidence-by-what-ran, filed as a nit when it landed: `EVIDENCE_NOTE`, the header of every new evidence record, still says "A reply's `## Evidence` cites commands; the script checks each against this record's last run of it", which is the builder's and the resolver's alone now; a behaviour record's header could say its record alone is judged.
See .sdlc/work/563-behaviour-evidence-by-what-ran/notes.md in its commit.

Theme: docs
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 563-behaviour-evidence-by-what-ran
