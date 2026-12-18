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

## [2026-12-18-1] [idea] Setup commits what it wrote behind its one yes

I often keep forgetting to commit after a setup run where the setup has changed some files. Can we change the rule such that when the setup has run, it will ask to make those changes at the same time and also commit it to the repository? So just one yes and I don't have to type git commit when a setup is done.

Today `/sdlc:setup` writes after its one yes but never commits ("the pipeline can't ship its own setup, because it needs the setup first"): it ends by printing `git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"` (or "Refresh the sdlc setup for <version>") for the person to run, and a forgotten one leaves the main checkout dirty, which `inbox-commit`, `release` and other steps then refuse. The question would name the commit, and the yes would write and commit exactly the paths setup wrote (`.sdlc/setup.json` among them), nothing else in the checkout.
Theme: setup
Raised 2026-12-18.

## [2026-12-18-3] [idea] Keep the retro memo across `-c k=v`, `tag` and `for-each-ref` reads, in the factory's and core's pinned classifier together

Left undone by 429-escape-figures-read-fairly-and-records-read-once, carried forward when it landed: The 8 repeats a change left cross a read the classifier calls a write, which empties the memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v` prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept), and `_lookback()` rereading `_change_rows()` for changes the window already sized.
See .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md in its commit.
Raised 2026-12-18.

## [2026-12-18-6] [idea] Fetch host repos from GitHub before the retro scan

When the retrospective scans the repos in `.sdlc/hosts.local`, it should first bring each one up to date from GitHub, so the host figures come from the latest landed changes rather than whatever the local checkout last pulled. Fetch rather than pull: a `git fetch` updates only the host's remote-tracking refs and never touches its working tree or a branch someone is using, and the scan then reads the host's `origin/<base>`. Because a fetch writes the host's refs and reaches the network, which today's "git reads alone" scan never does, it needs its own approval, for instance a `--fetch` on `sdlc.py hosts` that the person runs, or a clause in the retro's question, rather than happening silently. A host with no remote, or one that can't be reached, falls back to its local copy, marked with a fixed word such as `unfetched`, and never stops the retro.
Theme: retro
Raised 2026-12-18.

## [2026-12-18-7] [nit] `words_path.unlink()` runs after the row is written.

Raised by the code review of 434-a-ledger-for-the-persons-queue-instructions, round 1: plugins/factory/scripts/factory.py:7512: `words_path.unlink()` runs after the row is written. If it raises, the command crashes and the line is already recorded, so the person resends and gets a duplicate. Wrap it in `suppress(OSError)`, which the spec's own "second line the person can close" trade-off already accepts.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 434-a-ledger-for-the-persons-queue-instructions (correctness)

## [2026-12-18-8] [nit] `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

Raised by the security review of 434-a-ledger-for-the-persons-queue-instructions, round 1: scripts/factory_records.py:397: `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

Theme: robustness
Paths: scripts/factory_records.py
Cost: S
Value: med
Raised by: 434-a-ledger-for-the-persons-queue-instructions (contract)

## [2026-12-18-9] [idea] Release units, each with its own paths and version

A repo that holds several libraries or Claude skills, each released on its own version, can't use /sdlc:release today: it keeps one version per repo (`release.version_files` must agree), one `tag` pattern, and adds up every change closed since that one tag into a single bump. Let `[release]` optionally hold a list of units, each with a `name`, `paths`, `version_files`, `tag` (such as `{name}/v{version}`) and `changelog`. A change belongs to every unit whose paths its landed diff touches, read from history so no new frontmatter is needed, and its one `impact:` applies to each (a per-unit override can come later if it's needed). Each unit has its own boundary tag, its own release-due rule and changelog; `status` names the due units, and `/sdlc:release` bumps the due ones in one commit with a tag each, or `/sdlc:release <unit>` one alone. Today's single version is one unit with `paths = ["."]`, so existing hosts see no change. Setup should refuse tag patterns that match each other's tags, a change touching no unit releases nothing and says so, and shims in `.sdlc/deprecations.toml` gain a `unit =`.
Theme: release
Raised 2026-12-18.

## [2026-12-18-10] [nit] `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading.

Raised by the code review of 435-flag-a-factory-change-idle-at-a-supervisor-step, round 1: scripts/sdlc.py:13043: `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading. A change with a `runs/` folder is not always read as a factory change, so the two outputs could disagree. A shared helper would remove the gap

Theme: refactor
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 435-flag-a-factory-change-idle-at-a-supervisor-step (correctness)

## [2026-12-18-11] [idea] Read a citation's leading cd into the agent's own worktree as the command it ran

A behaviour check's `## Evidence` often cites a command as `cd <path-to-clone>/.claude/worktrees/<change> && <command>`, when its shell was already in that worktree and it ran `<command>` alone. `evidence_problems()` matches a citation against the record word for word, so it reads the command as never run, and the change stops. The mend, and then the reask, end the same way, because the reviewer keeps citing the `cd`. That stopped 434's, 435's and 436's behaviour checks, and 436 ended at `ship it by hand` with a reply whose `VERDICT: PASS` and recorded runs were sound. A citation whose only difference from a recorded call is a leading `cd` into the session's own worktree (or its change folder) should match that call. Any other `cd`, and any other difference, should still fail.
Theme: factory
Raised 2026-12-18.
