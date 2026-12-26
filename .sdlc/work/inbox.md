# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-23-15] [idea] Warn when open changes together push AGENTS.md's Architecture section past its cap

`test_agents_md_architecture_stays_a_map` caps AGENTS.md's `## Architecture` section at 400 lines. Each open change can fit under it alone, yet fail it once they stack: a train then ejects the later one at its gate, and someone trims the map by hand before it can land. `start` or `land-check` could add up the open changes' net lines in that section and warn before the train, so the trim is made in one change while it is still being built. Seen 2026-12-23, when 533, 534, 535 and 537 added 19 lines to a 394-line section and 534 was ejected.
Theme: landing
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

## [2026-12-25-19] [idea] Check whether a remote-taken round gate's `Changed:` digest matches the landing's paths for hosts that set `land_rest`

Left undone by 571-builder-check-runs-remote-first, carried forward when it landed: A round attempt taken from a remote `check` carries the `Changed:` digest of the paths the remote was told before the builder's report existed, so a landing's own changed paths (which hold `build/round-N.md`) won't match it and `land_rest_for()` runs the full `check` instead. That is safe, and this repo sets no `land_rest`. Not checked: whether a gate's own round attempt fares any better once reviews are written after it. Worth a look for a host that sets `land_rest`.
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

## [2026-12-26-3] [idea] Count bug retirements on issues in retro once it reads issue history

Left undone by 558-register-on-github-issues, carried forward when it landed: Bug retirements on issues carry no `Sdlc-Retired:` trailer (no commit), so retro counts none until 2026-12-24-20 reads issue history: the spec left this open for the person.
See .sdlc/work/558-register-on-github-issues/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-4] [bug] A change the train leaves out at begin never shows under Needs you

When `train --begin` leaves a change out (a conflict with main that git can't settle), `status` and
the board never put it under Needs you, though only the person can move it on. `needs_of()` flags a
shipped change only on a landing stop or an idle loop, and begin's `left_out` writes neither.
Seen on 555: it shows only as Landing `→ /sdlc-factory:land 555 (behind main by 28: rebase and ship
again)` and Train `put back`. It should show a need naming the conflict and its way on.

Severity: med
Paths: scripts/sdlc.py, plugins/factory/scripts/train.py
Introduced by: 415-landing-follow-ups-ignore-retry-and-behind
Theme: landing

## [2026-12-25-25] [nit] `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

Raised by the security review of 555-factory-lands-through-prs, round 1: plugins/factory/scripts/landing.py:3600: `closed_on_base()` trusts a commit subject alone; also check the `Close` commit's trailers or its parent shape against `proposed.commits`

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 555-factory-lands-through-prs (contract)

## [2026-12-25-26] [nit] a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

Raised by the security review of 555-factory-lands-through-prs, round 1: plugins/factory/scripts/landing.py:3530: a resumed proposal falls through to `close --approved` on `stale` without knowing why it is stale; stop for `/sdlc:close` unless the stale is close's own unfinished push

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

## [2026-12-26-6] [idea] A far-behind change's conflict at train --begin goes to the resolver

A change `train --begin` can't bring up to date is left out for the person today (555 on
2026-12-26), while a conflict met while stacking goes to the train's resolver and is reviewed
again. Treat both the same: the resolver settles the far-behind conflict, reviewed again, and the
change stays in the train; it is left out only when the resolver can't.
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

## [2026-12-26-9] [idea] The builder cites only commands whose last run was unpiped

Replace 573's "a | tail adds nothing" sentence in builder.md's Evidence section with an instruction
the builder can act on when it reads it: rerun any command you cite unpiped before citing it. The
builder pipes to keep its own context small, and the old sentence comes too late to change a run
already made (579 on 2026-12-26 cited six piped commands and needed a mend). Checked by `part-run`
mend causes falling over the next builds; pipefail in the agent's shell is the fallback if they don't.
Theme: evidence
Raised 2026-12-26.

## [2026-12-25-24] [nit] prune deleted files from the kept times in keep_times()

Left undone by 576-shards-split-by-time, filed as a nit when it landed: The kept times file never drops a file that was deleted or renamed: its old entry stays, carried in every scratch commit and never read by `split()`, which weighs only the files the tree has. Harmless at today's size; prune to the tree's test files in `keep_times()` if it ever grows noticeably.
See .sdlc/work/576-shards-split-by-time/notes.md in its commit.

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: low
Raised by: 576-shards-split-by-time
