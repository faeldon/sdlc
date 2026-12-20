# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

## [2026-12-20-12] [idea] Move the factory's machine slot and admission code into its own module

`plugins/factory/scripts/factory.py` grew from 10,784 to 15,285 lines this window, touched by 14 of the last 30 changes, and blame puts 18 later changes on 355-machine-budget's lines and 15 on 359-board-machine-waits'. The machine admission, slot, weight and reading code (the 355 to 475 chain) moves out into a module loaded and bound as `parking.py` and `holding.py` are, its tests along the same seam. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-13] [idea] Split `landing.py`'s train and patch-round code into modules of their own

`plugins/factory/scripts/landing.py` (5,385 lines, up 1,075) is in 3 of the 9 changes with an attributed escape (104, 139, 456) and 27 of the window's changes touched it. Its train loop and its patch-round handling move into modules loaded and bound as `landing.py` is, its tests along the same seam. Raised by the retrospective of 2026-12-20.
After: 2026-12-20-12
Theme: factory

## [2026-12-20-14] [idea] Rethink `scripts/factory_records.py`: one reader of a run's records, not pinned copies

`scripts/factory_records.py` was touched by 26 of the window's 117 changes, 12 of the last 30, and grew to 3,236 lines, because each record `factory.py` adds or changes needs its parsing copied there and pinned by `tests/test_modules.py`. Two copies of one rule drift (2026-12-20-6 was the same rule missing in both). Weigh a pure module of the record readers both scripts load by path, `factory.py` still never importing `sdlc.py`, against keeping the copies. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-15] [idea] REFERENCE.md and the factory README name the code's lists instead of restating them

`docs/REFERENCE.md` (17 changes) and `plugins/factory/README.md` (16) changed together in 13 of the last 30 changes, and the docs review's important findings are mostly a count or list they restate that the code changed, such as "six fields" where the code now names eight (359 F14, F15). Where a doc restates a list the code holds (`READY_CAUSES`, `IDLE_CAUSES`, the record names), point to the constant, or pin the restatement by a test. Raised by the retrospective of 2026-12-20.
Theme: docs

## [2026-12-20-16] [idea] Rethink AGENTS.md: the map holds detail it says belongs where its pointers lead

27 of the window's 117 changes edited `AGENTS.md`, most adding a clause to its factory paragraph, which now runs to well over a hundred lines of rules the map says live in `plugins/factory/README.md` and `factory.py`'s docstring. Cut the map back to the boundaries and the rules no one function shows, and move each rule's detail to the doc its pointer names. Raised by the retrospective of 2026-12-20.
Theme: docs

## [2026-12-20-17] [idea] Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer

`/sdlc-factory:spec` hasn't run here for three retrospective windows, and none of the five host repos read shows a run of it: every Tier 2 change got its spec through `/sdlc-factory:build`'s spec-writer, and a spec written without a build is `/sdlc:spec`'s. Retire it, with a `.sdlc/deprecations.toml` entry pointing at `/sdlc-factory:build` and `/sdlc:spec`.

What a build can't do yet is change the spec it builds to beyond adding: the script's fixed edits add a requirement (`add a requirement:`, `amend`), move one to Verification (`move`) or write a Tier 1's spec (`upgrade`), but a person's answer that rewords or drops a numbered requirement, `follow R<k> over R<n>` included, lives in `decisions.md` alone, so the spec and the ledger can disagree, and a host once had to rewrite a spec by hand for it. Add a fourth fixed edit, run by the script only on the person's blocking answer starting `change R<n> to: <words>` (and `drop R<n>`), marked `(changed by D<n>)` or struck `(dropped by D<n>)`, as `amend_spec()` marks its line, so no agent edits an approved spec and the spec stays the record; the builder offers it where it now offers `follow R<k> over R<n>`. Autopilot never takes it, as it never moves or amends one.

Keep `/sdlc:spec`, for running each step by hand, and `sdlc.py lookup`, which `/sdlc:intent` and `/sdlc:spec` call for a host's issue fields: unmeasured, not unused. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-18] [idea] Look again at the ten tests that drifted from the code they load

Ten test files load code that changed since the change that last touched them, each in 12 or 13 later changes: `tests/test_factory_docs.py`, `tests/test_factory_edits.py`, `tests/test_indicators.py`, `tests/test_output_checks.py`, `tests/test_patch_round.py`, `tests/train_driver.py`, `tests/test_config_resolution.py`, `tests/test_factory_depth.py`, `tests/test_factory_seed.py` and `tests/test_suite_shape.py`, most last touched by 456 or 458. Look again at each (merge, rewrite, move or delete it) in one change, whose review decides. The run times couldn't be read this time: the timed suite ran out its 600 s while three factory runs held the machine. Raised by the retrospective of 2026-12-20.
Theme: tests

## [2026-12-20-23] [idea] Acceptance checks that compare against the merge base fail once the change is stacked in a train

An acceptance check in `checks.md` written against `git merge-base main HEAD` (say, "no test or figure moved since the change began") passes in the change's worktree. It fails once the train stacks the change on another, because the merge base then includes the change below it. In another repo this cost a patch round. The builder's guidance on writing `checks.md` should say to compare against the change's own starting point (or the stacked commit's parent), not the merge base, and a lint could flag `merge-base` in a check's command.
Theme: factory
Origin: host
Raised 2026-12-20.

## [2026-12-20-24] [idea] The landing question's preview shows what changed since the last yes, not 150 lines again

`land-check`'s `shown`, the preview of the landing's yes, runs past 150 lines for a batch with notes, checks and decisions. When the question is asked again (after a patch round, an ejection or a put-back), the person rereads everything to find what changed. A supervisor in another repo now summarizes what changed since the last question and points to the full text. The preview could lead with what differs from the last one shown for the same batch, with the full text in a file.
Theme: factory
Origin: host
Raised 2026-12-20.

## [2026-12-20-30] [idea] The board's card shows a patch round in progress

A change in a patch round shows no progress on its board card: the round track knows build rounds (B<n>) and landing rounds (L<n>) only, so while the builder, gate and reviewers work on a patch, the card has no `→ now:` line, and the only sign is the next-step text ("the factory is patching it, in patch round 1"). Seen on 484's patch round 1, which built D6, was gated and reviewed by four reviewers, with nothing on its card saying so.

The card should say `→ now: patching · <step>` (`P<k>` beside the B and L rows), with the patch round's steps as the build round's are shown (build, gate, review, done or stopped), and a short line of what is being patched: the answers and kept lines the round builds, by id (D6), not their full text. Kept concise: one row and one line, as a build round's.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.

Left undone by 484-landing-reuses-a-green-build-gate, carried forward when it landed: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Folding them into one would keep their rules in step.
See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-31] [bug] The board's Stalled line gives a UTC clock time, not how long ago

A Stalled card on the board says when its idle step started as a UTC clock time ("Stalled at review since 14:05 UTC"), in its state line and again in its stalled line. A person reading it has to convert to their own time zone and work out how long it has sat. It should say how long ago, in the reader's terms: "Stalled at review for 25 minutes" (or "… 2 hours"). To see it: leave a factory change idle at a step its supervisor owes for past the stall threshold, then open the board.

Severity: low
Paths: scripts/board.py, scripts/board.html
Introduced by: 457-one-action-row-and-drawer-head
Theme: board

## [2026-12-20-32] [nit] make the drawer's "no open deploy" sentence neutral

Left undone by 488-deploy-reports-facts-only, filed as a nit when it landed: The board's deploy drawer, once its entry is gone, says `No open deploy for <change> now: sdlc.py deployed cleared it.` An entry also goes when a rerun's deploy exits 0, so the sentence can name the wrong cause. `test_the_deploy_drawer_is_built_by_h` pins the wording, which this change kept; a neutral `No open deploy for <change> now.` would need that pin moved.
See .sdlc/work/488-deploy-reports-facts-only/notes.md in its commit.

Theme: ux
Paths: scripts/board.html, tests/test_board.py
Cost: S
Value: low
Raised by: 488-deploy-reports-facts-only

## [2026-12-20-33] [idea] The person's instructions get a short name and a panel of their own

A few small improvements to the supervisor's orienting. The update's first part says "Focus
priorities" in place of "Focus". The board shows the person's open instructions in a panel of
its own, coloured apart from the queue strip, so it reads as the current focus at a glance,
instead of one long run-on line of id, words, names and conditions.

Each instruction also gets a short descriptive name that fits on one line (S1 "Build the newer
milestones"), shown first in the panel and in the update. The person's exact words stay in the
ledger and are shown when the line is opened. The supervisor drafts the name when it records an
instruction and shows it beside the words, as it does the how-to-check words, and records it
only as shown; the person may change it later through instruct --set.
Theme: board
Raised 2026-12-20.

## [2026-12-20-35] [bug] The Windows CI job fails on a deploy test that reaches signal.SIGKILL

`tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own[posix]` patches `os.name`
to `posix` and then runs `closing._run_deploy()`, whose timeout path calls `_kill_group()`
(`scripts/sdlc.py:5666`), which reads `signal.SIGKILL`. Windows has no `SIGKILL`, so on CI's
Windows job (`pytest -m portable`) the test raises `AttributeError: module 'signal' has no
attribute 'SIGKILL'`, and the job has been red on main since 6de9fb2 (1 failed, 2248 passed).
The deploy code itself is right on Windows, which takes the `taskkill` path; only the test is
wrong. While it stays red, every landing shows "CI on main is red" as a signal. The test should
pass on every platform, for example by patching `signal.SIGKILL` (with `raising=False`) beside
`killpg`, or by skipping the posix case off POSIX. To see it, open the Windows job of any CI run
on main since 6de9fb2, such as run 50605182056.

Severity: high
Paths: tests/test_deploy.py
Introduced by: 488-deploy-reports-facts-only
Theme: tests

## [2026-12-20-36] [idea] The supervisor may word a direction more clearly, for the person to approve

Today a direction to a running change is recorded only in the person's exact words, or in words
the supervisor drafted and the person approved exactly as shown (the build skill's Words for a
running change, and tell). A spoken direction is often loose: it points at a rendering the
builder never saw ("the tighter version"), or undoes an earlier direction without saying which.
The supervisor should be able to clarify it before it is recorded: restate it in plain,
self-contained words, name what it replaces, and show that text to the person, who approves it or
corrects it. The approved text is what the builder gets, recorded as drafted by the supervisor
and approved by the person, with the person's own words kept beside it so neither is mistaken
for the other. The same goes for answers to findings and decisions that need a sentence of
context. The person's words were "I think it's okay if you, as the supervisor, clarify the
direction, not necessarily word for word. I will still need to approve it, anyways, so better if
it's clearer before we gave the instructions."
Theme: factory
Raised 2026-12-20.

## [2026-12-20-34] [idea] Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record

Left undone by 490-never-ran-stops-split-and-cut, carried forward when it landed: The judge reads a reply through `_placeholders()` alone, while the evidence record is written through `_own_folder()` then `_placeholders()`. A citation of the change's own folder by its bare number (`ls .sdlc/work/NNN/build`) is read as `work/<NNN>/…` (`_defused()`), while the record holds the same call as `work/NNN-slug/…`, so a citation of exactly what ran is refused as never ran. Reading the reply through `_own_folder()` first, as the record is written, would cut it; it changes what the judge matches, so it is left out of this change (found building R3's test).
See .sdlc/work/490-never-ran-stops-split-and-cut/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-37] [idea] Approval questions are short and plain, with the full terms one answer away

Every skill's approval question is worded by the script, and they have grown long and cryptic:
the factory's seed question runs to about 250 words, naming the gate command, every reviewer at
each depth, the round limits, the UI server's command, the agent cap and the permission mode,
with the one decision that matters (an overlap, a risk, a spend) buried in the middle. A person
reading it to approve can't tell what is different about this run from any other. The question
should say in a line or two what the yes does, list only what needs the person's eye (a risk
signal, an overlap in the same code, a paid run, a hold), and offer a "show the details" answer
that prints the full terms and asks again, writing nothing. The script still words both the
short question and the details, so the yes still approves exactly what is recorded. It covers the
factory's build, seed and landing questions first, where the text is longest, and then every
other skill's WAIT. The person's words were "make the prompt shorter and easier to read. Quicker,
I mean quicker to read, but is already clear and understandable", with "an option to view more
details or explain to me further or elaborate before they make an approval."
Theme: ux
Raised 2026-12-20.

## [2026-12-20-38] [idea] Evaluate whether each test is useful, starting with tautological tests

The suite keeps growing (about 100 files and 107k lines, 2,248 tests on the last CI run), and
nobody can say which tests still earn their place. One clear measure of a test's worth is whether
it can fail: a tautological test passes even when the behaviour it names is broken. It asserts on
its own stand-in, computes its expected value with the code under test, asserts something that is
always true, or greps a function's source where its name claims behaviour. An audit on
2026-12-20 found about a dozen such tests, a gap in the gate (no test checks that ./check.sh runs
every step), and two rules the code breaks while a source-text test claims to pin them (release
reads the register, and retro-commit opens the git memo). The findings, method and coverage are
kept in .sdlc/reports/test-audit/2026-12-20-tautologies.md, ignored, to pass to this seed's spec
as context. The idea is a repeatable test evaluation, run offline or as part of the
retrospective's existing test-pruning pass (beside its slow and drifted tests), with "can it
fail?" as its first criterion, then the fixes for what it finds. The person's words: "One of our
challenges really is growing number of tests that we're not sure whether they are useful or not,
and evaluating if they are tautological tests would be one of those evaluation criteria that we
will incorporate. Maybe as part of an offline process, maybe through retrospective."
Theme: tests
Raised 2026-12-20.
