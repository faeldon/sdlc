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

## [2026-12-20-7] [idea] Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause

The evidence check's "never ran" is still the commonest spurious stop: 47 of the window's 78, across 57 of 117 changes, 0.67 per change (down from 1.23). By role the behaviour check made 37 and the builder 29, but the figures give causes and roles apart, so it isn't known how much of never-ran falls on each. Split the never-ran stops by role and by what the cited command and the recorded call differed in, then fix the commonest shape the way 477 and 481 fixed theirs. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-8] [idea] The builder proves each new requirement's test can fail, and checks the lists its docs restate, before it hands back

Test and docs causes are more than half the window's rework: test $36.63 over 23 rounds and docs $21.94 over 25 rounds, 437 minutes, each paid as another Opus builder round. The test review's 74 important findings across 59 changes mostly say a requirement "has no test that would fail without it", and the docs review's mostly name a count or list the docs restate that the code changed (359 F14, F15). Have the builder break the code each new requirement's test covers and see the test fail, and compare each count or list its diff changes against the docs that restate it, before its report. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-9] [idea] The review names a new rule that misses an existing kind of line or state it reads

Escapes rose from 0.02 to 0.09 per change (11 of 117, all Tier 2 factory changes; 0.06 against 0.04 counted by close), and no finding in any escaping change's review names its bug. Most share one shape: a new rule over the ledger, a run's records or a change's stages, written for the kinds its change added and blind to one already there. 456 missed a patch round finished before the first landing (2026-12-20-4) and a `Before the slow gate:` line (2026-12-20-6); 378 numbered an added requirement over an existing one (2026-12-19-19); 377 read a command only in one position (2026-12-15-17). Add this bullet to `.sdlc/REVIEW.md`'s "The ways this repo's code fails":
- **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records or a change's stages that handles the kinds its change added and not the ones that already exist: a `Before the slow gate:` line, a patch round done before the first landing, an added requirement's number, a command in another position. Name every kind the reader can meet, and test the rule on each.
Raised by the retrospective of 2026-12-20.
Theme: review

## [2026-12-20-10] [idea] Split the escape rate and rework links by how each change was approved and by plugin version

This window answered faster and spent less at Tier 1 while escapes rose from 0.02 to 0.09 and rework links from 0.04 to 0.08, but Claude Code, the models and the plugin all changed underneath, and every change was factory-built, so nothing says whether lighter approval let escapes through. Give the retrospective's escape and rework figures a split by `Sdlc-Landed` (person, auto, autopilot) and by plugin version at close. Raised by the retrospective of 2026-12-20.
Theme: retro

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

## [2026-12-20-19] [idea] A landing reuses a change's green build gate when the base moved by the register alone

A lone change, or a train's tip, skips the landing gate when its last build gate passed on its tree as it stands, the base moved since that gate by the register alone (the `register_only()` rule the train already uses between closes), no conflict was resolved while stacking, and no `[commands] build` is due. When that gate ran `[commands] round_check` rather than `check`, the landing runs only what the round check left out (about 160 s of this repo's 400 s suite), so nothing lands less checked; with no `round_check`, the gate is skipped. The commit and the train's JSON say the gate was reused and cite the vouched record it rests on. Over the 124 changes closed from 2026-12-11 to 2026-12-20, 46 waited for train mates so a batch could share one gate (a median 36 minutes each, up to 12% of all lead time); landing each alone without reuse would cost about 30% more gate time, and 40 of the 124 would have qualified for reuse had each landed when ready. It makes landing one change about as cheap as landing a batch; it doesn't cut machine contention overall, where build-round gates cause about five times the slot waiting landing gates do.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-21] [bug] status names /sdlc:close for a change a stopped train put back at stage: shipped

When a landing train stops, it can leave changes committed on their branches at `stage: shipped`, put back to their pre-train commits. `status` (and the board) then list each under Needs you with `→ /sdlc:close NNN` (`_close_line()`), as for a change shipped by hand. Closing it by hand lands it without the train's tip gate. The right step is to land it again with `/sdlc-factory:land NNN`, which stacks and gates it. Seen in another repo: a supervisor had to tell the person to ignore status's advice for two put-back changes. To see it: stop a train after its first `commit` step, then run `sdlc.py status`.

Severity: med
Paths: scripts/sdlc.py, scripts/board.py
Theme: factory
Origin: host

## [2026-12-20-22] [bug] Notices that don't apply repeat: a stale installed version at session start, and the claude-version note on every agent exit

Two notices repeat where they don't apply. The session-start update hook says the installed plugin is 1.15.0 while the session runs 2.0.0 read from a clone. And the note that the running `claude` is newer than the one whose Bash rule matching was last rechecked is printed on every `factory.py agent` exit and in `status`, so a supervisor sees it dozens of times a day and filters it out of what it tells the person. Each should be said once and only where it holds: the version line not at all when the running copy is the one read in place, the claude note once per session or once per version. Seen in another repo.

Severity: low
Paths: scripts/updates.py, scripts/sdlc.py, plugins/factory/scripts/factory.py, scripts/factory_records.py
Theme: factory
Origin: host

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

## [2026-12-20-25] [idea] The landing's deploy reports facts only: deploying, or stopped with its exit and last lines

Close runs a host's `land_deploy` once after its push and reads meaning into it: an `SDLC-OWED: <command>` marker makes it `owed` with `steps`, any other non-zero exit is `failed`, and the record written at the `Close` commit is `pending`. Each reading is an assumption about the host's deploy, and each misleads where it's wrong. A host deploy that hands over to the person with its own lines (exit 77 and a JSON line naming the person's command) reads as `failed`, and its card says to fix it and run it by hand when nothing needed fixing, plus a hint paragraph meant for the deploy's author. And `pending` says the close stopped before its deploy ran, advising a rerun or a run by hand, while the deploy is still running: following it starts a second deploy beside the first.

Keep the record written at the `Close` commit, since it is what makes a crashed close visible and a rerun never deploy twice, and what holds the train behind an unfinished deploy. Drop every interpretation. Two states:
- deploying: from the `Close` commit until the command returns, shown with its command and since when. Close holds a lock in the git common dir for the deploy's life, which `status` and the board try read-only (as `train_run_held()` does): held is deploying; free with no outcome recorded says close stopped before the deploy finished, rerun `/sdlc:close NNN`. No clock decides it. A deploy past `DEPLOY_TIMEOUT` is killed with its whole process group, never its shell alone, and is stopped.
- stopped: a non-zero exit, a timeout, or never run (a refused push, with why), shown with its exit and its last lines verbatim, then `sdlc.py deployed NNN` once the person has done what it says.

Exit 0 removes the record, as now. A stop stops the train, as owed and failed both do now. Remove the `SDLC-OWED:` marker and its parsing (`deploy_outcome()`), `steps` and `deploy_steps()`, the `owed` and `failed` states, the board's `OWED_HINT` and guessed advice. The host decides what its exits mean and words its own next step in its output. No host is known to print the marker; it still lands in `.sdlc/deprecations.toml` and the release note, and its lines still show verbatim on a stopped card. Seen in another repo, where an exit-77 handoff read as failed and the pending card was briefly shown while the deploy ran. A host whose deploy may wait on a held resource keeps its own wait under `DEPLOY_TIMEOUT`.
Paths: scripts/closing.py, scripts/sdlc.py, scripts/board.html, plugins/factory/scripts/landing.py, docs/REFERENCE.md, plugins/factory/skills/land/SKILL.md
Theme: factory
Origin: host
Raised 2026-12-20.

## [2026-12-20-26] [idea] The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions

When the factory is enabled, the person works out what's next from status lines, agent exits and memory, and a supervisor's own account of the queue drifts from what the scripts would say. In another repo, a supervisor answering from conversation memory missed open bugs, a standing hold and stalled changes until it read status and sweep, and its hand-written progress lines drifted. That supervisor kept a practice the person relied on: after every turn that did work, two parts, where things stand and what's next for the person. This makes that practice the factory supervisor's, in prose, read from the repo's existing commands, with no new scripts.

The practice lives in plugins/factory/prompts/orienting.md, which the build and land skills name and the factory README describes as the first prompt a session reads rather than one factory.py hands an agent. It covers one of the supervisor's duties, keeping the person oriented, and says so at its top; running the agents stays in the build and land skills. Its first part, reading and judging, could later become an agent's instructions as it stands:
- What to read: status, sweep, train and instruct --list, and what each instruction's own words say to check. Status is an input, never the answer: the supervisor picks the next action on its own judgment and doesn't explain where it differs.
- The order of picks: an answer the person owes that blocks a running change, a step only the person can run, landing, a bug that blocks a lane, the next seed that serves a ranked instruction, outside work, releases.
- Landing now or waiting, a judgment weighing the host's deploy and cleanup, the change's nature, what waits on it, the changes in flight and where they really are, the host's landing gate time, the machine's load, and whether the person is leaving. The script supplies facts, never a forecast or a rule (this takes in 2026-12-20-20).
- Noise to filter: a repeated version note is said once a session, and a long preview is summarized as what changed, the full file named.
Its second part is the person's session: the update after an agent, gate, check or train ends, something is filed, decided or answered, or the person asks, never by polling, and one line when nothing changed; every write still behind its own question; instructions recorded only on the person's words; reread after a context summary.

The update: a focus block of the ranked instructions in rank order, each with where it stands, what was counted by a command kept apart from what the supervisor read elsewhere, with when; one ticked when the person marks it done, shown once and then gone. Then where things stand, three to six bullets, each naming the focus item it serves or none. Then next for you as a checklist, the person's steps written as exact commands, with a ! on those only the person can run, and items done since the last update shown ticked once.

Instructions, redesigned, staying local and uncommitted in the git common dir: the person's words, free form and of any length, with no kinds, no required names, no machine-read conditions and no checked pointers. An optional rank: a ranked one (1 at the top) is a focus item; an unranked one is a standing instruction, applied as written and named in an update only when it changes what the supervisor does. Optional how-to-check words, which the supervisor drafts from what the repo already has (a command to run, a file or plan to read), shows the person and follows at each update. Only the person marks one done; the supervisor proposes it when it looks met. Only the person, or the supervisor on the person's words, writes one, which instruct's existing refusal in an agent's session already covers. Old lines read as unranked, their words unchanged. The board and status show ranked lines first.

From Claude Code itself: a SessionStart hook with the compact matcher in the factory's own hooks file points the session back to orienting.md and the instructions after a summary; the reply's markdown checkboxes render next for you; /goal and a self-paced /loop stay optional for a stretch the person sets. The task list is left out: it is off on current models and isn't a record. Nothing else new: no brief command, no refs, no goals in the direction doc, no new guards.
After: 2026-12-20-19
Theme: factory
Origin: host
Raised 2026-12-20.

## [2026-12-20-27] [idea] The spec-writer reads the supervisor's design notes from the discussion, kept out of the repo

A seed is often designed in a long talk between the person and the supervisor: decisions and why, options rejected and why, examples such as a rendered output, the person's exact words. The spec-writer is a fresh session that reads only the intent and the repo, and an intent's shape holds conclusions, not reasoning or examples. So a spec can miss what was settled, or bring back an option the person already turned down. Seen designing 2026-12-20-26, whose first spec draft specified the script side in detail and the person-facing design barely at all, until the intent was rewritten to hold it.

Let the supervisor write the discussion down as design notes in the seed's folder (`.sdlc/reports/seeds/<lead>/notes.md`), in prose, before the spec-writer runs, and show them to the person at the seed's question beside the intent, since they are the supervisor's reading, not the person's words. The spec-writer's prompt names the file when it exists: each decision in it becomes a requirement, goes under Alternatives rejected, or is named in its questions as not taken and why, so a gap shows instead of passing silently.

The notes are never committed. They can be long and hold images, pasted documents, references to local files and other repos, which would add to what the repo's checks must keep safe for a public history, and the spec and intent already carry what lasts. `open-seed` moves them to an ignored place in the main checkout keyed by the change (`.sdlc/reports/notes/<NNN-slug>.md`, say) rather than into the change's folder, so a later spec revision of the same change (a restart, an upgrade, a released hold) still reads them; nothing else reads them, and close leaves or removes them. A change opened by `/sdlc:intent` can have them the same way. No new command: the build skill's seed steps, the spec prompt and `open-seed`'s list of what it moves.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-30] [idea] The board's card shows a patch round in progress

A change in a patch round shows no progress on its board card: the round track knows build rounds (B<n>) and landing rounds (L<n>) only, so while the builder, gate and reviewers work on a patch, the card has no `→ now:` line, and the only sign is the next-step text ("the factory is patching it, in patch round 1"). Seen on 484's patch round 1, which built D6, was gated and reviewed by four reviewers, with nothing on its card saying so.

The card should say `→ now: patching · <step>` (`P<k>` beside the B and L rows), with the patch round's steps as the build round's are shown (build, gate, review, done or stopped), and a short line of what is being patched: the answers and kept lines the round builds, by id (D6), not their full text. Kept concise: one row and one line, as a build round's.
Theme: factory
Raised 2026-12-20.
