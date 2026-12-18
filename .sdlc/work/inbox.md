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

## [2026-10-25-23] [idea] Setup refreshes template overrides the way it refreshes docs

A host's override in `.sdlc/templates/` drifts from the plugin's template just as a host doc drifts
from its default, but setup handles only the docs. `record` keeps one hash of each whole plugin
template, so `drift()` can only say `changed` and point at the plugin's file; a person diffs and
merges it by hand, and an override nobody revisits keeps an old shape while the plugin's moves on.
Treat overrides like docs: record a hash per block (`doc_units()`, a section or a `- **lead**`
bullet) of each plugin template, classify an override's blocks three ways against it, and put the
blocks the plugin changed and the host never touched under `refresh`, with the whole override as
`proposed` and every other block as the host wrote it; a block both sides changed is a
`conflict` in `report`. `breaking` (`_template_misses()`, `TEMPLATE_READS`) stays as it is.
Decide what a template's frontmatter counts as (it is keys, not a block), whether
`templates/issue.md`, whose text is every issue's body, splits into blocks at all, and what a
record from before this change reads as (`base: none`, so `differs`, never proposed). Raised
2026-10-25.
Theme: setup
Priority: low

## [2026-10-26-10] [idea] Setup fits the GitHub intake to a host's own issue templates

Setup offers the two issue forms whenever `archive.target` is GitHub, and counts one as the host's
only when a file already sits at its own path (`.github/ISSUE_TEMPLATE/sdlc-bug.yml`,
`sdlc-request.yml`). A host that designed its own bug and feature templates gets the plugin's
added beside them: two bug forms in the chooser, and the host's own never asked for the fields
`/sdlc:triage` reads. Read the host's `.github/ISSUE_TEMPLATE/` (forms and Markdown templates, and
`config.yml`) first, and ask per template: add the plugin's beside it, replace it, or extend it
with the fields triage needs (severity, the paths, a repro) and leave the rest as the host wrote
it. Then decide what triage does with an issue from a template that lacks them (ask for the
missing facts, as `needs-info` does), and what `drift` and `uninstall` make of a host template
setup extended rather than created. Raised 2026-10-26, after running setup on a host with its own
templates.
Theme: intake
Priority: low

## [2026-10-26-11] [idea] Uninstall offers to clean the plugin's mentions out of a host

Uninstall removes only what setup's record says setup wrote, and lists the mentions it finds
elsewhere without editing them: `work/`, `AGENTS.md`, `CLAUDE.md` and the rest are out of its
scope. On a host set up by a much older version, before setup kept a record, that leaves most of
the plugin behind: the policy doc still describes the plugin's stages and skills, and Markdown
files and code across the repo still name `/sdlc:*`, `.sdlc/`, `work/` and the process. Offer a
cleanup as part of the same approval, mention by mention: drafted edits to the policy doc and
the context docs that take out what only the plugin needed (its sections, its invariants, the
commands it runs) and keep what the host still relies on, and the other mentions in docs and code
listed with a proposed edit or left as they are, the host's call each time. Decide what happens
to `work/` and the inbox (removed, kept as the project's history, or left for the host), what
counts as a mention (a regex over paths and skill names, or the docs `context` already lists),
and how an old host with no record is told what can't be attributed to setup. Edits stay the
host's to commit, like the rest of uninstall. Raised 2026-10-26, after uninstalling from a host
set up by an early version.
Theme: setup
Priority: low

## [2026-11-13-1] [idea] Approve-path cases for the skill evals

053 landed the six stop-at-WAIT cases; the cases approved through a WAIT (its spec's R3, R5 and
R6: intent and ship continuing a stop case's transcript with `yes`) are left. The native
transcript is in a run kept with `run-cases --keep`, under its `config/projects/*/<session>.jsonl`,
and ends at the WAIT as needed, but it carries the machine's absolute paths (the plugin root in
every command), so it can't be committed or replayed elsewhere. The likely design: histories kept
out of git, captured per machine before a run, and approve cases skipped while theirs is missing.
See .sdlc/work/053-skill-evals/notes.md in 053's commit.
Theme: tests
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

## [2026-11-21-47] [idea] Let autopilot take `next_up`'s cheap-nits lines

Left undone by 216-autopilot, carried forward when it landed: `next_up`'s cheap-nits lines (`rule: nits`) carry no seed id, so autopilot never takes them, though `READY_RULES` lists them.
See .sdlc/work/216-autopilot/notes.md in its commit.
Raised 2026-11-21.
Theme: autonomy

## [2026-12-07-12] [idea] Split the factory's questions by stage and reason

2026-11-22-42 asked for the factory's questions and its spurious stops to be read by stage and
reason; 290-spurious-stops-by-cause takes the stops and retires that seed when it lands. The
questions are left: `retro`'s `autonomy.asked` counts blocking, default and look questions per
change (0.29 in the window to 2026-12-07, from 1.09) but not which stage or agent raised each, or
why (a spec gap, a policy call, scope), so no one can tell which kind of question is worth keeping.
Split `asked` by the raising role and round and by a reason the ledger line can carry.
Theme: autonomy
Raised 2026-12-07.

## [2026-12-07-13] [idea] The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it

Claude Code keeps adding built-ins that overlap what sdlc builds itself (on 2.1.332, `/code-review`
with parallel and cloud reviewers, `/security-review`, `/simplify`, the `Workflow` tool, worktree
isolation, Artifacts, `/ship` and `/steward`, scheduled agents), and their availability varies by
plan (Pro and Max against Team and Enterprise), admin policy, region, API provider (Anthropic,
Bedrock, Vertex) and cloud access. Nothing in the plugin notices either. (a) A read-only
`sdlc.py harness` records what this install actually offers (`claude --version`, its commands and
flags, the enabled plugins, and, through one small paid `claude -p` probe kept out of the gate, the
built-in skills and tools a session gets) to `.sdlc/reports/harness-<date>.json`, never committed;
the retrospective diffs it against the last snapshot to spot new built-ins. (b) For each overlap
with a feature in `docs/FEATURES.md`, the retrospective proposes one seed, "evaluate <built-in>
against <our feature>", never a swap. (c) That evaluation is an ordinary change that baselines both
on the same inputs: cost (tokens and dollars, from the figures the factory already records),
behaviour (whether it fits what sdlc's agents and skills rely on: evidence, verdict and decision
lines, worktrees) and availability. (d) Its decision: adopt when the built-in passes and is
available wherever hosts run (ours removed, the minimum Claude Code version pinned); wrap when it
passes but availability varies (the built-in where the install's snapshot shows it present, ours as
the fallback, chosen by presence and never by guessing plan or region, with both paths tested);
keep ours when the built-in doesn't earn the switch. (e) The retrospective revisits each wrap and
turns it into an adopt once every host's snapshot shows the built-in. The first audit, by hand, was
.sdlc/reports/harness-audit-2026-12-07.md, no longer on disk.
Theme: retro
Raised 2026-12-07.

## [2026-12-17-7] [nit] the page quotes the strip and `waiting for …` messages as the code prints them today.

Raised by the docs review of 417-machine-sharing-explained, round 1: plugins/factory/MACHINE.md: the page quotes the strip and `waiting for …` messages as the code prints them today. Change 411 is rewording the strip, so those quotes need checking when 411 lands.

Theme: docs
Paths: plugins/factory/MACHINE.md
Cost: S
Value: med
Raised by: 417-machine-sharing-explained (context)

## [2026-12-17-10] [idea] Redact autopilot's own replies and the seed path's spec draft with the host's evidence patterns

Left undone by 414-evidence-splits-blank-lines-and-redacts-replies, carried forward when it landed: Autopilot's own replies (`waves/`, `intents/` under `.sdlc/reports/autopilot/`) and the seed path's spec draft are filed through `_placeholders()` alone, not `_host_redacted()`; they owe no evidence record, so 414 left them as they were.
See .sdlc/work/414-evidence-splits-blank-lines-and-redacts-replies/notes.md in its commit.
Raised 2026-12-17.

## [2026-12-17-21] [nit] Drop the redundant `pre` half of `_train_stop()`'s `committed`

Left undone by 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews, filed as a nit when it landed: `_train_stop()`'s `committed = mine.get("pre") or _landing_commit(tree, name) is not None` (`plugins/factory/scripts/landing.py`): the `pre` half is redundant. A change with `pre` set is put back to `pre` (`_back_to()`), which is its landing commit, so `_landing_commit()` is already true there; no test can fail on deleting it. Drop it to `_landing_commit(...) is not None` alone, in a change that may touch production code (426 touched none).
See .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/notes.md in its commit.

Theme: simplify
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews

## [2026-12-18-1] [idea] Setup commits what it wrote behind its one yes

I often keep forgetting to commit after a setup run where the setup has changed some files. Can we change the rule such that when the setup has run, it will ask to make those changes at the same time and also commit it to the repository? So just one yes and I don't have to type git commit when a setup is done.

Today `/sdlc:setup` writes after its one yes but never commits ("the pipeline can't ship its own setup, because it needs the setup first"): it ends by printing `git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"` (or "Refresh the sdlc setup for <version>") for the person to run, and a forgotten one leaves the main checkout dirty, which `inbox-commit`, `release` and other steps then refuse. The question would name the commit, and the yes would write and commit exactly the paths setup wrote (`.sdlc/setup.json` among them), nothing else in the checkout.
Theme: setup
Raised 2026-12-18.

## [2026-12-18-2] [nit] reword "*Output checks*, below, say why" to "see *Output checks*, below"

Left undone by 428-output-checks-replace-the-user-only-guard, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose. The section below explains why checks replace a hook only by implication. This is wording from this change, not a false statement, so I raised no CHANGE.
See .sdlc/work/428-output-checks-replace-the-user-only-guard/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 428-output-checks-replace-the-user-only-guard

## [2026-12-18-3] [idea] Keep the retro memo across `-c k=v`, `tag` and `for-each-ref` reads, in the factory's and core's pinned classifier together

Left undone by 429-escape-figures-read-fairly-and-records-read-once, carried forward when it landed: The 8 repeats a change left cross a read the classifier calls a write, which empties the memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v` prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept), and `_lookback()` rereading `_change_rows()` for changes the window already sized.
See .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md in its commit.
Raised 2026-12-18.

## [2026-12-18-4] [idea] Flag a factory change left idle at a supervisor step

A factory supervisor runs every agent, gate and check in the background and takes the next step when one exits. When it misses an exit (the context is summarized around then, or it reads a decision and forgets the follow-up), the change sits at a step only the supervisor takes, with nothing running and nothing saying so. Seen: two changes waited at `gate` and `mend` for hours after their first build, and a READY change was never handed back to `stage: test`, so the next landing left it out; `/sdlc:status` showed each only as "touched N ago". Wanted: a sweep (`factory.py sweep`, or a field on `ready`/`status`) listing each open change at `stage: build` with its `next`, whether anything runs on it now, and since when it has been idle; a **Stalled** section in `/sdlc:status` and the board for a change whose `next` is a supervisor step with nothing running for more than a few minutes; and the build and land skills running the sweep after a context summary and starting any stalled step.
Issue: #432
Theme: factory
Origin: host
Raised 2026-12-18.

## [2026-12-18-5] [idea] A durable home for the person's instructions about the factory's queue

An instruction about one change has a home (its ledger: `tell`, a direction, `hold`), and a standing preference has the session's memory, but an instruction about the queue, across changes or before a change exists ("hold B until we've read A's design", "land A alone first", "seed X waits for Y"), lives only in the conversation, and survives a context summary only as well as the summary keeps it. Seen: a change held by word alone was released when its dependency landed, stopped only by an unrelated wait. Wanted: a supervisor ledger (such as `.sdlc/work/supervisor.md`), written by a script command and never by hand, each line the person's words, the ids it names and the condition that ends it; an instruction that maps onto a `hold`, a `depends_on:` or a direction recorded there instead, the line pointing at it; `/sdlc:status` and the board showing open lines; the build and land skills reading it after a context summary and before a step on a change it names; and each line closing when its condition is met, as a hold releases.
Issue: #433
Theme: factory
Origin: host
Raised 2026-12-18.
