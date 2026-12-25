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

## [2026-12-24-12] [idea] Cut AGENTS.md's Architecture section to a map of pointers

AGENTS.md's `## Architecture` is at its 400-line cap (`test_agents_md_architecture_stays_a_map`), about 5,100 words that every session and every factory agent loads through CLAUDE.md. Its opening says each rule's detail lives once, where its pointer leads, but the largest blocks restate that detail: *Writes before a WAIT* (30 lines) lists all ten exceptions in full, *The factory* (30) and *Autopilot* (21) restate `factory.py`'s and `autopilot.py`'s docstrings and the factory README, *Landing through a pull request* (25) restates `closing.py`'s docstring, *Updates* (25) lists four caches whose rules `updates.py` holds, and *Modules loaded by path* (21) names every module twice. Cut each block to what a session needs to find its way, about 300 lines in all, moving any detail no docstring holds yet into the docstring it points at, and keep the 400-line cap, so the headroom absorbs open changes that add to the map together. Seen 2026-12-24, when 543, 546 and 545 stacked to 404 lines and 545 was ejected at the landing gate. Build it alone, once 545 and 549, which edit AGENTS.md, have landed; with the headroom, 2026-12-23-15's warning may no longer be needed.
Theme: simplification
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

## [2026-12-25-2] [idea] Correct "ship deletes the entry" to close in guide/process.md, templates/inbox.md and the idea skill's refusals

Left undone by 553-register-behind-one-interface, carried forward when it landed: Three more places say ship takes a seed's or a bug's entry out of the register, when close does, in its `Close` commit: `guide/process.md` (*Seeds*, "`sdlc.py ship` deletes the entry its `idea:` names"), `templates/inbox.md` ("that change's commit deletes the entry") and `skills/idea/SKILL.md` with the refusals `inbox-commit` prints ("its change removes it at ship"). R23 names three files and none of these; the guide needs `sdlc.py record`, and `templates/` is `[review] irreversible`.
See .sdlc/work/553-register-behind-one-interface/notes.md in its commit.
Raised 2026-12-25.

## [2026-12-25-3] [nit] Drop the retag wording from Step 4's preview

Left undone by 553-register-behind-one-interface, filed as a nit when it landed: `skills/idea/SKILL.md` Step 4 still names a retag in its preview ("for a retag, the heading and lines as they become"), though only `/sdlc:bug` retags: the words can go.
See .sdlc/work/553-register-behind-one-interface/notes.md in its commit.

Theme: skills
Paths: skills/idea/SKILL.md
Cost: S
Value: low
Raised by: 553-register-behind-one-interface

## [2026-12-25-4] [nit] Say close, not ship, deletes each nit taken in (line 1230)

Left undone by 553-register-behind-one-interface, filed as a nit when it landed: pre-existing: docs/REFERENCE.md:1230: it says ship deletes each nit taken in, but close does that in the `Close` commit.
See .sdlc/work/553-register-behind-one-interface/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 553-register-behind-one-interface

## [2026-12-25-12] [idea] Name the bisect attempt in the reviewer and arbiter prompts' "landing round runs check" clause

Left undone by 564-bisect-by-failing-tests, carried forward when it landed: The reviewer and arbiter prompts (`plugins/factory/agents/*.md`) say "a landing round always runs `check`". It still holds for what covers a change, the tip's `check`, but a change under a bisected tip now holds `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing reviewer reading that record could take one for the landing's gate; a clause naming the bisect attempt would close that. Left out: the spec doesn't name the prompts, and each is pinned.
See .sdlc/work/564-bisect-by-failing-tests/notes.md in its commit.
Raised 2026-12-25.

## [2026-12-25-13] [bug] The board's round track shows a round that sent work back as all green

`pastRow()` in `scripts/board.html` marks a past round's reviews cell done once every reviewer
replied, whatever they said, and its arbitrate cell once the arbiter ran, so a round whose review
said CHANGES and whose arbiter kept a change reads all green, like a clean one. It should take the
board's amber changes tone, and the drawer's rounds table should colour its CHANGES cells the same.
Seen on 565's B1: security said CHANGES 1, the arbiter kept 1, the track was all green.

Severity: med
Paths: scripts/board.html, tests/test_board.py, tests/test_board_browser.py
Introduced by: 455-board-reads-at-a-glance
Theme: board

## [2026-12-25-16] [idea] The builder's full check runs on GitHub first

`factory.py check`, a builder's own full run, always runs `[commands] check` on this machine at a
gate's weight and never `round_remote`, so since 559 a builder's green run takes the place of the
round gate that would have gone to GitHub Actions. Try the base branch's `round_remote` first when
it sets one, falling back here on exit 75 as `gate` does, recorded `Scope: round` so 559's credit holds.
Theme: gates-on-github
Raised 2026-12-25.

## [2026-12-25-17] [idea] A landing gate that runs its long tests on GitHub

The landing gate (`gate --land`) runs the full `./check.sh` here by design, since the remote gate
is Linux only, so every landing holds a gate's share of the cores for minutes. Add a remote landing
gate: the long tests (the scratch-repo suites a round leaves out) on GitHub's Linux runners, only the
platform-bound remainder run here, falling back to the local `check` on exit 75.
Theme: gates-on-github
Raised 2026-12-25.

## [2026-12-25-18] [idea] Tell the builder the evidence record already keeps each command's tail

Builders cite commands piped into `tail` or `head`, so the evidence check rightly can't read their
exit, and each costs a mend or a paid reask (568 had 5 on 2026-12-25, 570 had 11; 568's reask reran
a 10-minute check only to cite it unpiped). `builder.md` says a pipe hides the exit, but not that the
record already keeps each command's exit and last 20 lines: add that fact, one sentence, no new rule.
Theme: evidence
Raised 2026-12-25.

## [2026-12-25-20] [idea] A short run that ran teaches the machine history

A held step shorter than HISTORY_MIN_WALL (2 s) adds no MACHINE_HISTORY row, so accept and precheck,
greps taking 0.0 s here, never get measured fit and take their fixed gate share, 13 of 18 slots,
every time. Record a short run that ran to its end as the near-zero cores it is; one that never
started or failed at once still adds nothing, as 375 meant.
Theme: gates-on-github
Raised 2026-12-25.

## [2026-12-25-21] [idea] A remote runs only when it pays

A step with a remote key (round_remote, land_remote, bisect_remote) runs here instead when its
measured local time is under twice the remote's measured overhead (queue, setup, push and poll,
about 1-1.5 min today): an optimization from facts, not a new switch. Key presence stays the on/off
per type, and acceptance checks get no remote key while they run in seconds.
After: 2026-12-25-17
Theme: gates-on-github
Raised 2026-12-25.

## [2026-12-25-22] [idea] The remote gate splits its shards by measured test time

The remote gate splits tests into its four shards greedily by file size, and a gate waits on its
slowest shard: on 2026-12-25 shard 3's pytest ran 363 s and shard 4's 196 s. Splitting by each
test file's measured time would bring every remote gate down toward the mean.
Theme: gates-on-github
Raised 2026-12-25.
