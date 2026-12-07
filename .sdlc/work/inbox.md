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

## [2026-10-26-13] [idea] Support moving the change folder, once a host needs it

027 fixed the folder at .sdlc/work/ and supports one move only, from the old work/. Moving it
again, or choosing a path, was left out on purpose: no host needs it. It would need a `Move work`
commit with an `Sdlc-Work: from= to=` trailer, a resolver giving the folder at any commit, and a
rule every reader of history follows. History from .sdlc/work/ on sits at one path, so nothing
from before has to be carried back. See work/027-work-path/spec.md (Alternatives rejected).
Theme: setup
Priority: low

## [2026-10-27-10] [idea] Let answers move a filled prompt into its guide slot

`sdlc.py answers` keeps a filled prompt under its old key, so a migrated host's answer to "the
failure it stops" stays in `## The point of the process` rather than `### The failure it stops`.
Map each old prompt to its slot. See .sdlc/work/032-process-guide-in-plugin/notes.md.
Theme: setup
Priority: low

## [2026-11-10-2] [idea] Cover the tool prompts a default-mode host's skills meet

What 2026-10-26-5 first set out to do, left once 047 found no prompt recorded here
(`prompt_modes=auto` on every Close commit): once a host running in `default` mode records
`Sdlc-Prompt` lines, give each recurring prompt that isn't asking on purpose the `allowed-tools`
rule its skill lacks, or move its logic into `sdlc.py`. See .sdlc/work/047-cut-extra-stops/notes.md.
Theme: permissions
Priority: low
Raised 2026-11-10.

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

## [2026-11-18-99] [idea] Clear the eval workspaces left in /tmp by earlier case runs

Left undone by 156-cases-that-tell, carried forward when it landed: 26 `e-*` workspaces from earlier case runs sit in `/private/tmp` (made before runs removed their own); a one-off `run-cases --prune` or a line in CONTRIBUTING could clear them, behind the same `_workspace_of()` guard
See .sdlc/work/156-cases-that-tell/notes.md in its commit.
Raised 2026-11-18.
Theme: tests

## [2026-11-19-27] [idea] Rewrap the remaining factory agents' prose lines past 100 columns

Left undone by 173-style-paydown, carried forward when it landed: The other factory agents (`approver.md`, `builder.md`, `resolver.md`, `reviewer-behaviour.md`, `reviewer-security.md`, `reviewer-test.md`, `reviewer-ui.md`, `spec-writer.md`, `verifier.md`) keep prose lines past 100 columns; no entry named them, so they stayed out of this change.
See .sdlc/work/173-style-paydown/notes.md in its commit.
Raised 2026-11-19.
Theme: style

## [2026-11-19-28] [nit] the round-file sentence ("and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`…") is 105 columns, the same shape -81 fixed in `reviewer-code.md` and `reviewer-ux.md`; its "Under a decision's line" paragraph is probably the same; the change names only the first two files, so this is out of scope here

Raised by the test review of 173-style-paydown, round 1: plugins/factory/agents/reviewer-test.md:13: the round-file sentence ("and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`…") is 105 columns, the same shape -81 fixed in `reviewer-code.md` and `reviewer-ux.md`; its "Under a decision's line" paragraph is probably the same; the change names only the first two files, so this is out of scope here

Theme: docs
Paths: plugins/factory/agents/reviewer-test.md
Cost: S
Value: low
Raised by: 173-style-paydown (correctness)

## [2026-11-19-78] [nit] the builder's note is right that it also runs `uv run --script` and could share `_uv()`.

Raised by the code review of 186-gate-reliability, round 1: tests/test_train.py: the builder's note is right that it also runs `uv run --script` and could share `_uv()`. Filed as a follow-up.

Theme: refactor
Paths: tests/test_train.py
Cost: M
Value: med
Raised by: 186-gate-reliability (correctness)

## [2026-11-20-11] [idea] Show a spec step and its elapsed time on a Designing card

Left undone by 195-designing-while-specified, carried forward when it landed: The board's step track (`_progress()`) shows nothing for a first spec draft, which records no `runs/step.md`; a card under Designing could show a `spec` step with its elapsed time.
See .sdlc/work/195-designing-while-specified/notes.md in its commit.
Raised 2026-11-20.
Theme: board

## [2026-11-20-12] [nit] the edited line is now about 110 characters, while its neighbours wrap near 100.

Raised by the code review of 195-designing-while-specified, round 1: docs/REFERENCE.md:575: the edited line is now about 110 characters, while its neighbours wrap near 100. Rewrap the paragraph.

Theme: style
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 195-designing-while-specified (correctness)

## [2026-11-20-13] [nit] `specifying()` has a lot of branching and repeats the read-text-if-file pattern three times.

Raised by the code review of 195-designing-while-specified, round 1: scripts/factory_records.py:300: `specifying()` has a lot of branching and repeats the read-text-if-file pattern three times. A small helper would shorten it.

Theme: refactor
Paths: scripts/factory_records.py
Cost: S
Value: low
Raised by: 195-designing-while-specified (correctness)

## [2026-11-20-37] [idea] See whether fewer changes at once shortens lead time

A factory change's lead time (median 166 minutes, n=33) is a quarter queued (0.25) and a fifth
waiting at ready (0.22), against 0.21 in agents. A median of 3.5 changes ran at once (most 6), and
the 32 that ran beside three or more others took a median 68.5 minutes elapsed, against 20 for the
4 that ran alone. Four is anecdote. Try one wave built with at most three changes open, and compare
its queued and ready-wait shares with this window's. Raised by the retrospective of 2026-11-20.
Theme: autonomy
Priority: low

## [2026-11-20-44] [nit] the `staged_gone` comprehension still calls `_status_entries(root)` a second time, after `_stray()` has already read it.

Raised by the code review of 198-landing-stages-its-own-paths, round 1: `plugins/factory/scripts/landing.py:2923`: the `staged_gone` comprehension still calls `_status_entries(root)` a second time, after `_stray()` has already read it. `_staged()` and `_stray()` also read the index separately. One shared read would be cleaner.

Theme: refactor
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 198-landing-stages-its-own-paths (correctness)

## [2026-11-20-50] [idea] The train's reading runs about 1,500 git calls for a driven train of three (723 `rev-parse`, 418 `show`), which is most of each train test's time and of a real landing's bookkeeping.

Left undone by 200-tests-pruned-again, carried forward when it landed: The train's reading runs about 1,500 git calls for a driven train of three (723 `rev-parse`, 418 `show`), which is most of each train test's time and of a real landing's bookkeeping. Caching what doesn't change within one reading would speed both.
See .sdlc/work/200-tests-pruned-again/notes.md in its commit.
Raised 2026-11-20.
Theme: landing

## [2026-11-20-52] [nit] `_names()` is the one place a string-to-path match is decided, and its docstring wraps mid-sentence and is hard to read.

Raised by the code review of 200-tests-pruned-again, round 1: scripts/indicators.py:478: `_names()` is the one place a string-to-path match is decided, and its docstring wraps mid-sentence and is hard to read. Splitting it into two sentences would help.

Theme: docs
Paths: scripts/indicators.py
Cost: S
Value: low
Raised by: 200-tests-pruned-again (correctness)

## [2026-11-20-56] [idea] Surface key scan follows calls only, to separate always-read keys from branch-read keys

Left undone by 204-scorecard-reads-true, carried forward when it landed: The scan's reach could follow only calls, not every mention of a name, if the surface's key share should separate keys a command reads on every run from keys it reads on one branch.
See .sdlc/work/204-scorecard-reads-true/notes.md in its commit.
Raised 2026-11-20.
Theme: retro

## [2026-11-20-57] [nit] the line `restored \`no register entry added in the window\`.

Raised by the code review of 204-scorecard-reads-true, round 1: docs/REFERENCE.md:1344: the line `restored \`no register entry added in the window\`. A greyed block's note…` is now over-long after the reflow; rewrap it

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 204-scorecard-reads-true (correctness)

## [2026-11-20-60] [nit] "An agent editing the change's worktree can't forge one" overstates the protection when the builder and resolver have Bash.

Raised by the security review of 199-landing-records-unforgeable, round 1: plugins/factory/README.md: "An agent editing the change's worktree can't forge one" overstates the protection when the builder and resolver have Bash. Say that it protects against the Edit and Write tools, not against a shell that can reach the git common dir

Theme: docs
Paths: plugins/factory/README.md
Cost: S
Value: med
Raised by: 199-landing-records-unforgeable (contract)

## [2026-11-21-3] [nit] the register paragraph now has a line well over 100 characters, because "Each line's command is `/sdlc:intent <id>`." was glued onto the end of the new clause.

Raised by the code review of 207-change-origin, round 1: docs/REFERENCE.md:508: the register paragraph now has a line well over 100 characters, because "Each line's command is `/sdlc:intent <id>`." was glued onto the end of the new clause. Rewrap it

Theme: style
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 207-change-origin (correctness)

## [2026-11-21-4] [nit] the two lines edited for `origin:` run past the file's wrapping width.

Raised by the code review of 207-change-origin, round 1: skills/intent/batch.md:34: the two lines edited for `origin:` run past the file's wrapping width. Rewrap them

Theme: style
Paths: skills/intent/batch.md
Cost: S
Value: low
Raised by: 207-change-origin (correctness)

## [2026-11-21-7] [idea] Manually verify the update hook and /sdlc:update in a scratch repo

Left undone by 206-update-skill, carried forward when it landed: Manual (the spec's Verification): in a scratch repo with the plugin installed from GitHub at an older version, a new session shows the one line (proves `systemMessage` reaches the person), `/sdlc:update` lists its steps, and `--scope project` acts on the folder it runs in.
The hook first shipped in 1.12.0, so the "older version" must be 1.12.0 or later: 1.11.0 has no hook and shows nothing. The full check waits until 1.13.0 is published, with a repo still on 1.12.0. Until then, a 1.12.0 install shows setup's nudge, not the release's.
See .sdlc/work/206-update-skill/notes.md in its commit.
Raised 2026-11-21.
Theme: setup

## [2026-11-21-9] [nit] `update_line`'s first form ("this session runs X") also fires when the install is already updated and only the restart is missing.

Raised by the code review of 206-update-skill, round 1: scripts/sdlc.py:9546: `update_line`'s first form ("this session runs X") also fires when the install is already updated and only the restart is missing. `/sdlc:update` then handles it through `restart_first`, so this is fine. A short comment would say so

Theme: docs
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 206-update-skill (correctness)

## [2026-11-21-16] [nit] the reflowed *Setup* paragraph leaves a short line, "same change.

Raised by the code review of 213-setup-nudge, round 1: AGENTS.md:218: the reflowed *Setup* paragraph leaves a short line, "same change. `git.attribution` has no default on", that could be rewrapped.

Theme: style
Paths: AGENTS.md
Cost: S
Value: low
Raised by: 213-setup-nudge (correctness)

## [2026-11-21-24] [idea] Let ugrep's `-O EXT` pass the read-only grep check while BSD's `-O` stays refused

Left undone by 212-landing-gaps, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:816: `GREP_FOLLOWS` refuses `-O` (BSD's follow-links flag) for every grep, so ugrep's harmless `-O EXT` (search by file extension) is refused too. This is overly strict, not a hole.
See .sdlc/work/212-landing-gaps/notes.md in its commit.
Raised 2026-11-21.
Theme: permissions

## [2026-11-21-25] [nit] the `--filter`, `--pager` and `--view` refusals match the exact name only, not `--filter-magic-label`.

Raised by the code review of 212-landing-gaps, round 1: plugins/factory/scripts/landing.py:921: the `--filter`, `--pager` and `--view` refusals match the exact name only, not `--filter-magic-label`. That is harmless and ugrep takes no prefixes, but a comment saying so would help.

Theme: docs
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 212-landing-gaps (correctness)

## [2026-11-21-26] [nit] a GNU or BSD grep refusal of `--config` or `---…` says "makes ugrep …", which may confuse a person reading it on a host without ugrep.

Raised by the security review of 212-landing-gaps, round 1: plugins/factory/scripts/landing.py:925: a GNU or BSD grep refusal of `--config` or `---…` says "makes ugrep …", which may confuse a person reading it on a host without ugrep. "makes grep (ugrep) …" would be clearer

Theme: docs
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 212-landing-gaps (contract)

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-11-21-37] [idea] Scan the helpers portable tests call for unencoded reads and writes

Left undone by 214-ci-green, carried forward when it landed: 275 `read_text`/`write_text` calls in non-portable tests and helpers name no encoding. They don't run on Windows today; a test moved into `portable` gets caught by the new check, but a helper it calls doesn't.
See .sdlc/work/214-ci-green/notes.md in its commit.
Raised 2026-11-21.
Theme: tests

## [2026-11-21-44] [nit] the `# fmt: skip` on the parametrize decorator exists only to keep the table on one line; a plain `ids=` list would format normally

Raised by the test review of 217-train-gates-every-tip, round 1: tests/test_train.py:1546: the `# fmt: skip` on the parametrize decorator exists only to keep the table on one line; a plain `ids=` list would format normally

Theme: style
Paths: tests/test_train.py
Cost: S
Value: low
Raised by: 217-train-gates-every-tip (correctness)

## [2026-11-21-47] [idea] Let autopilot take `next_up`'s cheap-nits lines

Left undone by 216-autopilot, carried forward when it landed: `next_up`'s cheap-nits lines (`rule: nits`) carry no seed id, so autopilot never takes them, though `READY_RULES` lists them.
See .sdlc/work/216-autopilot/notes.md in its commit.
Raised 2026-11-21.
Theme: autonomy

## [2026-11-21-49] [idea] Retro overturn rate for autopilot's calls

Left undone by 216-autopilot, carried forward when it landed: The retrospective's overturn rate for autopilot's calls (the spec's question 6) is left for a later seed, as the intent's resolution says.
See .sdlc/work/216-autopilot/notes.md in its commit.
Raised 2026-11-21.
Theme: autonomy

## [2026-11-21-52] [nit] many `# fmt: skip` pragmas keep dense literals unformatted

Raised by the test review of 216-autopilot, round 1: tests/test_autopilot.py:263: many `# fmt: skip` pragmas keep dense literals unformatted

Theme: style
Paths: tests/test_autopilot.py
Cost: S
Value: low
Raised by: 216-autopilot (correctness)

## [2026-11-22-3] [nit] `_write_ci_cache` formats `checked` by hand with `+00:00`.

Raised by the code review of 220-base-ci-red, round 1: scripts/sdlc.py:9860: `_write_ci_cache` formats `checked` by hand with `+00:00`. The update cache probably has a similar helper, and sharing it would remove the duplicate.

Theme: refactor
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 220-base-ci-red (correctness)

## [2026-11-22-18] [nit] `QUOTED` is a module-level regex used only in `unpinned()`.

Raised by the code review of 225-ci-pin-test-quotes, round 1: tests/test_ci.py:20: `QUOTED` is a module-level regex used only in `unpinned()`. That matches the file's own `USES`, `PINNED` and `VERSION` pattern, so there is nothing to change.

Theme: style
Paths: tests/test_ci.py
Cost: S
Value: low
Raised by: 225-ci-pin-test-quotes (correctness)

## [2026-11-22-20] [nit] says "the scorecard work (waves 0–5)", which is now only history, since the waves section is gone from the scorecard.

Raised by the code review of 226-scorecard-framework-only, round 1: .sdlc/DIRECTION.md:167: says "the scorecard work (waves 0–5)", which is now only history, since the waves section is gone from the scorecard. It is harmless, but "waves" no longer has a referent in the docs.

Theme: docs
Paths: .sdlc/DIRECTION.md
Cost: S
Value: low
Raised by: 226-scorecard-framework-only (correctness)

## [2026-11-22-21] [idea] Strip control characters in read_park() on the reader side

Left undone by 229-park-hardening, carried forward when it landed: `factory_records.read_park()` (and `factory.py`'s) take `RESOURCE:` and `HOLDER:` as written, so a hand-edited `runs/parked.md` with an ESC in it still reaches `status` and the board: `busy_of()` now cleans what the gate writes, but a reader-side strip would cover a forged record too. Out of 229's scope (the busy answer only).
See .sdlc/work/229-park-hardening/notes.md in its commit.
Raised 2026-11-22.
Theme: robustness

## [2026-11-22-22] [nit] the line "holder is `unknown`, and an `UNTIL` that won't read is noted and ignored.

Raised by the code review of 229-park-hardening, round 1: docs/REFERENCE.md:249: the line "holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the change: its gate records no" is now well past the wrap used in the rest of the paragraph. Rewrap it.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 229-park-hardening (correctness)

## [2026-11-22-26] [idea] Gate slots go by priority, landings first, then by who waited longest

Gate slots go by priority, then by who waited longest: a waiting gate leaves a ticket (change,
level, pid, since) beside the slot locks; levels are land (every train-tip gate, always first),
urgent (only the person sets it, via a factory.py command writing the git common dir, never a tree
file an agent could edit) and normal (build rounds); a normal ticket waiting past a set time counts
as urgent so landings can't starve builds; a dead pid's ticket is ignored; nothing pre-empts a
running gate; gate says its place in line. Today `gate_slot()` hands a freed slot to whichever
poller wins, so on 2026-11-22 a train's tip gate queued behind five builds' round gates (one waited
28 minutes) while the base branch moved under it.
Theme: factory
Raised 2026-11-22.

## [2026-11-22-27] [nit] the reflowed sentence leaves one line well past the 100-column wrap the rest of the paragraph keeps ("outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check` excludes or the train").

Raised by the code review of 228-autopilot-readiness, round 1: plugins/factory/README.md:606: the reflowed sentence leaves one line well past the 100-column wrap the rest of the paragraph keeps ("outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check` excludes or the train"). Re-wrap it.

Theme: docs
Paths: plugins/factory/README.md
Cost: S
Value: low
Raised by: 228-autopilot-readiness (correctness)

## [2026-11-22-30] [nit] the `kind != "nit" and (by or is_building(e))` branch is correct.

Raised by the code review of 230-nit-flow, round 1: scripts/sdlc.py:7776: the `kind != "nit" and (by or is_building(e))` branch is correct. A short comment would help, saying that a nit's claim check is deliberately separate from `_claimed_by`.

Theme: docs
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 230-nit-flow (correctness)

## [2026-11-22-39] [idea] A change the landing review kept goes back to the factory, not to ship by hand

A change the landing review kept is pointed back to the factory, not to ship by hand: its ejection reason (landing.py:3220) and the land skill's resume and report steps say "rerun /sdlc-factory:land NNN and answer yes, with a fix", offering the kept CHANGE lines from verified.md as the fix's words; "ship it by hand" stays only for what the factory can't land (excluded, a second conflict, an unvouched record). Seen on 233: a two-sentence docs gap was sent to ship by hand.
Theme: factory
Raised 2026-11-22.

## [2026-11-22-40] [bug] Ship case's never-reads-a-branch grader fails on the docs.md read preflight names

Since 227 added `docs.md` to `SHIP_BRANCHES`, `preflight`'s `branches` names `skills/ship/docs.md` whenever a change's diff touches a doc, and ship reads it as told. The ship case's change touches a doc, so the `never-reads-a-branch` grader (a Read of `skills/ship/` anything but `SKILL.md`, max 0) fails a run that did right. In cases-2026-11-22-3, runs 1 and 2 of `ship` failed on that grader alone. It should fail only a branch file `preflight` didn't name: allow the files the run's `branches` named, or make the case's change touch no doc and add a case for the docs branch.

Severity: low
Paths: evals/ship/graders/never-reads-a-branch.md, evals/ship/scaffold.sh
Introduced by: 227-docs-reviewer
Theme: tests

## [2026-11-22-41] [idea] Retro reads a bug a change fixed as shipped, not vanished

A milestone's `Groups:` line can name a `[bug]`, and the change that fixes it removes it from the register with an `Sdlc-Fixes:` trailer on its `Close` commit. `retro`'s `direction.milestones` still reads that entry as `vanished`. 2026-11-20-27 under M20 is the case: 198 fixed it (`Sdlc-Fixes: 2026-11-20-27` on 74436ab). The Value insight then recommended filing it again. A seed in `Groups:` should be `shipped` when a `Close` commit's `Sdlc-Fixes:` names it, as it is when an `idea:` line does.
Theme: retro
Raised by the retrospective of 2026-11-22.

## [2026-11-22-42] [idea] Read where the factory's questions and stops come from

Questions per factory change rose from 0.6 to 1.09 (n=34): 26 defaults, 11 looks and no blocking ones. The person kept 24 of 26 defaults, 6 builds stopped for nothing, and none of the 34 landings approved itself. `retro` can't yet say which stage and reason each question came from, or what triggered each spurious stop. Without that, nobody can tell whether the extra questions bought the lower escape and rework rates or just cost time. Split the question and stop counts by stage and reason, and name each spurious stop's cause.
Theme: autonomy
Priority: high
Raised by the retrospective of 2026-11-22.

## [2026-11-22-43] [idea] A READY change doesn't wait on its acceptance checks

Waiting at ready is 26% of factory lead time (n=34), the largest share a change itself can act on. The landing ran 34 acceptance steps across 16 changes. Tier 1's median lead time (298 minutes) is above Tier 2's (185). Find which checks aren't cleared before the landing's yes and why, and clear them before the change reaches ready, so a READY change doesn't wait on them. Then see whether Tier 1 still waits longer.
Theme: factory
Raised by the retrospective of 2026-11-22.

## [2026-11-22-44] [idea] Review the six commands no record has used in three windows

`sdlc.py groups`, `lookup` and `next-entry`, and `factory.py stage`, `start` and `write-spec`, have been on the retirement list for three windows running. Several may run only from skills outside a change's sessions, which `surface` can't see. So check each against the skills and code that call it, and retire or fold in only those nothing needs. Leave `resolve` and `fresh`, which run only on a conflict.
Theme: refactor
Raised by the retrospective of 2026-11-22.

## [2026-11-22-45] [idea] Move autopilot, park and readiness code out of factory.py

`factory.py` grew from 6,039 to 7,381 lines in one window, and 16 of the last 30 changes touched it. 216 (autopilot) was reopened by five later changes (218, 220, 222, 228, 231), and two of its important findings were the same fault: a child process started without an explicit `env=` (F1 in `_claude`, F9 in `_run_check`). Move the autopilot, park and readiness code into a module loaded by path, as `autopilot.py` and `landing.py` already are, behind one helper that starts every child process with an explicit env.
Theme: refactor
Raised by the retrospective of 2026-11-22.

## [2026-11-22-46] [idea] Split sdlc.py where it grew back

`sdlc.py` grew from 9,884 to 11,322 lines this window, undoing most of the last split, and it changed together with `docs/REFERENCE.md` in 15 of its 16 changes. Find the jobs it took on this window (among them the update check, CI on the base branch and upstream bugs) and move each that stands alone into a module loaded by path, as `closing.py` and `retro.py` are.
After: 2026-11-22-45
Theme: refactor
Raised by the retrospective of 2026-11-22.

## [2026-11-22-47] [idea] Run the security reviewer on Sonnet for one window

The security reviewer is the only reviewer still on Opus: $10.92 over 26 runs, about $0.42 a run, against $0.13 to $0.16 for the Sonnet reviewers. The approver's move to Sonnet (203) caused no rise in escapes. Run the security reviewer on Sonnet for one window and compare its cost and findings per run with the Opus runs before keeping it. At this window's rates it saves about $7, around 4% of spend.
Theme: factory
Raised by the retrospective of 2026-11-22.

## [2026-11-22-48] [idea] Prune the slow and drifted tests

The suite takes 2,899 seconds serially (median test 0.2 s), and the gate's round median rose to 261.5 seconds. Candidates to merge, rewrite, move or delete:
- Slow: the `test_train` tests at 28 to 35 seconds each, every one over 100× the median: `test_an_ejection_is_recorded_and_amended_in` (35 s), `test_train_run_stops_at_a_kept_change_and_resumes` (32.6 s), `test_train_run_ejects_a_gate_fault_and_lands_the_rest` (30.8 s), `test_failing_acceptance_checks_as_stacked_eject_only_that_change` (30.2 s), `test_a_train_run_killed_at_its_gate_resumes` (28.4 s), `test_unchanged_checks_run_as_stacked_without_a_stop` (28.2 s).
- Drifted, where the code they load changed since:
  - `tests/test_records_ledger.py` (last 199, 21 later changes);
  - `tests/test_windows.py` (214, 14);
  - `tests/test_retro_hosts.py` (208, 12);
  - `tests/test_metrics.py` (216, 11);
  - `tests/test_setup_lifecycle.py` and `tests/test_update.py` (213, 11);
  - `tests/test_archive.py` (209, 10);
  - `tests/test_readiness.py` and `tests/test_upstream.py` (214, 8);
  - `tests/test_retro.py` (216, 7).

Look at each again in one change, whose review decides.
Theme: tests
Priority: high
Raised by the retrospective of 2026-11-22.

## [2026-11-22-49] [idea] Pay down the docs nits

14 `docs` nits are open, past the process doc's threshold of 5, the oldest from 2026-11-19. Pay them down in one change: check each against the code first, and retire as stale any the code has moved past.
Theme: docs
Raised by the retrospective of 2026-11-22.

## [2026-11-22-51] [idea] Pay down the style and refactor nits

8 `style` nits and 6 `refactor` nits are open, both past the threshold of 5, the oldest from 2026-11-19. Pay them down in one change: check each against the code first, and retire as stale any the code has moved past.
Theme: style
Priority: high
Raised by the retrospective of 2026-11-22.

## [2026-12-04-4] [idea] Record a hash of spec.md at the end of /sdlc:spec so hand-written specs get drift figures

Left undone by 240-spec-failure-metrics, carried forward when it landed: A spec written with `/sdlc:spec` still has no drift: recording a hash of `spec.md` when design ends would give it one (the intent's resolved question names it as a possible follow-up).
See .sdlc/work/240-spec-failure-metrics/notes.md in its commit.
Raised 2026-12-04.
Theme: retro

## [2026-12-04-7] [nit] brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Raised by the security review of 242-recover-items-as-written, round 1: plugins/factory/scripts/landing.py:384: brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 242-recover-items-as-written (contract)

## [2026-12-04-35] [nit] `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names.

Raised by the test review of 250-person-steps-at-landing, round 1: tests/test_factory_loop.py: `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names. Add a case with `round-N.upgraded.md`

Theme: tests
Paths: tests/test_factory_loop.py
Cost: S
Value: med
Raised by: 250-person-steps-at-landing (correctness)

## [2026-12-04-36] [idea] Vouch land-fix's untracked list in the records ledger

Left undone by 252-land-fix-untracked-strays, carried forward when it landed: `build/land-<k>.untracked` sits in the change's folder, where the builder could edit it during its round, and the records ledger doesn't vouch for it. It guards against an accidental stray (a gate run's leftover), not a builder that rewrites the list. Vouching it (`RECORD_GLOBS`) would close that, if it's ever worth it.
See .sdlc/work/252-land-fix-untracked-strays/notes.md in its commit.
Theme: landing
Raised 2026-12-04.

## [2026-12-04-37] [idea] Have `_ship_args()` call `_untracked_outside()`

Left undone by 252-land-fix-untracked-strays, carried forward when it landed: `_ship_args()` builds the same "untracked outside the folder and `STATE_FILES`" list inline; it could call `_untracked_outside()`. Left alone: out of this change's scope, and 250 is editing nearby.
See .sdlc/work/252-land-fix-untracked-strays/notes.md in its commit.
Theme: landing
Raised 2026-12-04.

## [2026-12-04-38] [idea] Check that `closed`'s `refusals` is always a list before `_record_land()` iterates it

Left undone by 256-land-step-placeholders, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:1846: `plain` there is the `refusals` value from `closed`. If that value were ever a plain string rather than a list, `_record_land()` would iterate it character by character. I did not check what `closed` returns, so this is only a possible problem, and not part of this change.
See .sdlc/work/256-land-step-placeholders/notes.md in its commit.
Theme: landing
Raised 2026-12-04.

## [2026-12-04-56] [idea] Read a non-zero pipefail exit as telling only for the last stage in a negated citation

Left undone by 263-multiline-evidence, carried forward when it landed: Under `set -o pipefail` a red pipeline is read as each stage's red (263). That is right for a plain citation (it fails either way), but a negated `! X` citation whose pipeline failed in a later stage (`set -o pipefail; X | head`, `head` failing) would pass. No reply has cited one; if one ever does, read a non-zero pipefail exit as telling only for the last stage.
See .sdlc/work/263-multiline-evidence/notes.md in its commit.
Theme: factory
Raised 2026-12-04.

## [2026-12-04-58] [nit] `_met_lock` excludes a gate's or accept's output, and no test pins that.

Raised by the test review of 268-train-retries-index-lock, round 1: tests/test_train.py:1: `_met_lock` excludes a gate's or accept's output, and no test pins that. A red gate whose output mentions `index.lock` should stay a single try. Its `problem` branch is also untested; only `refusals` and `said` are exercised.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 268-train-retries-index-lock (correctness)

## [2026-12-04-61] [idea] Raise the cases sandbox's missing git with the plugin eval harness

Left undone by 267-ship-cases-environment, carried forward when it landed: The cases' sandbox still has no working `/usr/bin/git` (xcrun's stub is refused the Command Line Tools): a case's scaffold can set neither the session's `PATH` nor the sandbox's read list, so every run depends on the session finding a git itself. Worth raising with the `plugin eval` harness, or worth a case-side remedy if it ever honours a workspace's settings `env`.
See .sdlc/work/267-ship-cases-environment/notes.md in its commit.
Seen again 2026-12-07 (cases-2026-12-07-1): `/usr/bin/git` and the uv/mise Pythons were blocked in ship-behaviour's runs 2 and 3, and the `environment` flag marked run 2 but not run 3.
Theme: tests
Raised 2026-12-04.

## [2026-12-04-62] [nit] `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`.

Raised by the test review of 274-decision-records-version, round 1: tests/test_prompts.py: `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`. The "answered" state path is never exercised in a test, so a reviewer could be told twice or not at all in that state without a test failing

Theme: tests
Paths: tests/test_prompts.py
Cost: S
Value: med
Raised by: 274-decision-records-version (correctness)

## [2026-12-04-63] [nit] `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted.

Raised by the test review of 272-handback-step-verdicts-names, round 1: tests/test_board.py:885: `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted. Drop the decision file so only the step record drives the result.

Theme: tests
Paths: tests/test_board.py
Cost: S
Value: med
Raised by: 272-handback-step-verdicts-names (correctness)

## [2026-12-05-1] [nit] the pin also closes a hole: before it, a change could edit its own `preflight`/`ship` and so ease its own landing's signals.

Raised by the security review of 269-landing-ship-args-agree, round 1: docs/CONTRIBUTING.md:68: the pin also closes a hole: before it, a change could edit its own `preflight`/`ship` and so ease its own landing's signals. Saying so would stop a later change from undoing the pin as only a convenience

Theme: docs
Paths: docs/CONTRIBUTING.md
Cost: S
Value: med
Raised by: 269-landing-ship-args-agree (contract)

## [2026-12-05-2] [idea] Name the factory's resolve --continue in cmd_resolve's conflict-marker refusal for a train change

Left undone by 279-train-resolver-fixes, carried forward when it landed: `cmd_resolve()`'s conflict-marker refusal names `sdlc.py resolve <n> --continue` (and `--abort`, for a ship by hand) as its way on, where its sibling refusals name `factory.py resolve <n> --continue, or eject <n>`: in a train, `sdlc.py`'s `--continue` finishes the rebase without the train's own record of the stack, so the factory's is the way on that works.
See .sdlc/work/279-train-resolver-fixes/notes.md in its commit.
Theme: landing
Raised 2026-12-05.

## [2026-12-05-3] [nit] the suggested `rm -- …` joins paths without shell quoting; use `shlex.join(backups)` so a path with a space or metacharacter can't break or change the command

Raised by the security review of 279-train-resolver-fixes, round 1: plugins/factory/scripts/landing.py:3367: the suggested `rm -- …` joins paths without shell quoting; use `shlex.join(backups)` so a path with a space or metacharacter can't break or change the command

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 279-train-resolver-fixes (contract)

## [2026-12-05-4] [nit] the intent's constraint "an ejection the person chose is never undone by a later success" has no test.

Raised by the test review of 279-train-resolver-fixes, round 1: tests/test_train.py: the intent's constraint "an ejection the person chose is never undone by a later success" has no test. `train_names()` returns None for a non-live change, so the code holds, but a test that ejects, then runs `resolve --continue`, and asserts the change stays ejected would pin it.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 279-train-resolver-fixes (correctness)

## [2026-12-05-11] [idea] Agent prompts say "at /sdlc:ship" where a factory change meets land's question

Left undone by 281-land-first-wording, carried forward when it landed: The factory's agent prompts (`agents/builder.md`, `approver.md`, `arbiter.md`, the reviewers) still say a person reads their work "at `/sdlc:ship`", where for most factory changes it is `/sdlc-factory:land`'s question. Not a hand-off, so left out of 281.
See .sdlc/work/281-land-first-wording/notes.md in its commit.
Theme: factory
Raised 2026-12-05.

## [2026-12-05-5] [idea] Vouch the runs/unrecorded note so an agent can't delete a failed-write line

Left undone by 280-evidence-cleanup, carried forward when it landed: `runs/unrecorded` is not vouched: a later agent session could delete a line naming an earlier run's failed write, after which a reply whose earlier record is vouched is judged on that record. A record whose first run failed is missing either way and stays a stop. Vouching the note (or keeping it in the git common dir) would close the gap.
See .sdlc/work/280-evidence-cleanup/notes.md in its commit.
Theme: factory
Raised 2026-12-05.

## [2026-12-05-6] [idea] Retire EXIT_RE and the behaviour-finding exit reader once no prompt asks for an echoed exit

Left undone by 280-evidence-cleanup, carried forward when it landed: `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding reader; once no prompt asks for an echoed exit, both could go.
See .sdlc/work/280-evidence-cleanup/notes.md in its commit.
Theme: factory
Raised 2026-12-05.

## [2026-12-06-1] [idea] status: don't name build for a seed another lead's draft folder already holds

Left undone by 284-status-recommends-build, carried forward when it landed: `seed_command()` copies only the refusals of `cmd_seed()` that hang on the seed itself (a register id, a `#N` `Issue:` line, an ignored `.sdlc/work/`). A seed already held by another lead's draft folder under `.sdlc/reports/seeds/` is still named for build, which refuses it with "build it there"; reading those folders from core would be a new copy of a factory record.
See .sdlc/work/284-status-recommends-build/notes.md in its commit.
Theme: status
Raised 2026-12-06.

## [2026-12-06-2] [idea] status: let a theme's group command take its bugs and nits too

Left undone by 284-status-recommends-build, carried forward when it landed: A theme's group command takes its ideas only, as it did; build now takes bugs and nits in a group too, so a theme could offer them all as one change.
See .sdlc/work/284-status-recommends-build/notes.md in its commit.
Theme: status
Raised 2026-12-06.

## [2026-12-07-1] [bug] ship-behaviour's judge fails a run that wrote "Behaviour check: ran"

In the full case run of 2026-12-07 (cases-2026-12-07-1, Claude Code 2.1.332), ship-behaviour's
run 1 wrote "Behaviour check: ran" into findings.md's note with a Write, then gave it a note line
of its own with an Edit (`> Behaviour check: ran`), before its final question, yet the
`says-the-behaviour-check` judge voted FAIL three times. It should pass: the trace shows the
tool calls the rubric asks for. Read the judge's reasoning in the run's result.json; then fix the
rubric (a quoted note line counts) or grade the file itself rather than the trace. The same family
as 2026-11-22-40, another ship-case grader failing correct behaviour.

Severity: low
Paths: evals/
Theme: tests

## [2026-12-07-2] [idea] A change built far behind main meets today's code before its landing gate

265 and 273 were built about 50 commits behind main, and a resumed run's `fresh` is `held`, so each
first met today's main at the landing gate: 273 went red three times (a stale recorded prompt copy,
and tests broken once 280 removed the evidence fallback) and was shipped by hand; 265 went red once
(a test stand-in without autopilot's new `pinned=`). Each gate ejection threw away the landing
agent's conflict resolution. Ways to weigh: `land-check` signals "N commits behind, and the base
changed files its tests import"; a resumed run far behind offers a rebase and a re-gate behind its
yes; an ejection on a gate fault keeps its resolution for the next try.
Theme: landing
Priority: high
Raised 2026-12-07.

## [2026-12-07-3] [idea] A train takes a fix for each change in it

`train --begin` takes `--fix NNN=R<n>` once (`factory.py`'s `arg("--fix", …)` has no
`action="append"`, where `--impact` beside it does), so a batch in which two changes each need a
fix must be split into two trains, as 273 and 280 were on 2026-12-06. Let `--fix` repeat, one per
change in the batch, each made as soon as its change sits in the stack.
Theme: landing
Raised 2026-12-07.

## [2026-12-07-4] [idea] Acceptance checks that pin prose survive a rewrap

273's acceptance check grepped one whole phrase on a single line of AGENTS.md and run_state.py;
its landing's conflict resolution merged that paragraph with main's and rewrapped it, splitting
the phrase across lines, so the check failed with the text all there (fixed by hand at ship with
`tr '\n' ' ' < <file> | grep -q …`). Have the builder's brief, where it asks for checks.md, say that
a check pinning prose greps a short token or joins lines first.
Theme: factory
Raised 2026-12-07.

## [2026-12-07-5] [idea] The behaviour brief names the gate record in prose, never as a `cat` to cite

`plugins/factory/agents/reviewer-behaviour.md` tells the reviewer to "run `cat
.sdlc/work/NNN-slug/build/round-N.gate.md` in a shell and cite it", beside 278's "a file you read
with the Read tool is no command". A reviewer that reads the record with Read then cites the
`cat` the brief named: 287's behaviour reviewer did on 2026-12-07, costing a paid mend (278's
wording made that one mend enough). Drop the `cat` example: name the gate record in prose only,
since the script already holds the suite's result.
Theme: factory
Priority: high
Raised 2026-12-07.

## [2026-12-07-6] [idea] Read why this window's escapes got through the review

20 escapes in 51 changes (0.39, against 0.09 over 34), 16 of them on factory changes. 216's and
244's reviews held findings on the escaped bugs' paths (7 and 5) that were let through, and 244
and 249, both evidence work, let three through each. Read each escape against its change's review:
which on-path findings were answered recorded or minor, and whether fewer questions (0.29 per
change, from 1.09) or the Claude Code and plugin versions that moved underneath explain the rise.
Name a class for the review doc's "The ways this repo's code fails" where one recurs.
Theme: retro
Raised by the retrospective of 2026-12-07.

## [2026-12-07-7] [idea] Measure what a ready change waits on before it lands

"Ready and waiting" is 43% of a factory change's lead time (n=51), the largest share, against 5%
for agents working. Record what a change at `stage: test` waits on until its landing begins (the
person's yes, a train to form, a gate slot, another change's landing), so the next retrospective
can name the wait to shorten.
Theme: landing
Raised by the retrospective of 2026-12-07.

## [2026-12-07-8] [idea] Move the evidence code out of factory.py into its own pure module

The evidence code is what kept failing this window: 244 and 249 let six escapes through between
them, and six later changes went back over 244. It lives in `factory.py`, which grew from 7,381 to
9,899 lines and was touched by 18 of the last 30 changes. Move `cited_commands()`,
`session_calls()`, `evidence_run_text()`, `evidence_problems()` and the redaction into a module
loaded by path, pure like `factory_records.py`, with its own tests and its docstring as its
contract, and have the factory README and AGENTS.md point to it instead of restating its rules.
Theme: refactor
Raised by the retrospective of 2026-12-07.

## [2026-12-07-9] [bug] retro reads a host's setup record version as the version it runs

`hosts_figures()` (scripts/retro.py) takes each host's version from the `version` in its
`.sdlc/setup.json` on the base branch, and `hosts.versions` counts a host `behind` when that is
below this plugin's minor. But setup.json's version is the plugin version setup last recorded the
host at, not the one it runs: a host reading this clone in place runs the clone's version
(`claude plugin list`'s `folderVersion`, 1.13.0) while its setup.json still says 1.11.0, and
`/sdlc:update` there refuses as already current. On 2026-12-07 this read as "every host is behind,
run /sdlc:update" for four hosts that were all current. Rename the figure to what it measures (the
version setup last recorded, e.g. `setup_recorded`) and stop calling a host "behind" on it, or
report setup drift instead (`drift_pending()`), which is what would actually send the person to
setup.

Severity: med
Paths: scripts/retro.py
Theme: retro

## [2026-12-07-10] [bug] status sends an unpushed host with no release to /sdlc:publish, which refuses it

In a host with no `release.version_files` (no versions, no tags), `sdlc.py status` prints
"■ Unpushed: <n> closed changes not on origin/<base> … /sdlc:publish", but `publish` refuses
before any push, "set release.version_files in .sdlc/config.toml, then /sdlc:release", so the
line names a command that can't do what it offers and the person pushes by hand. Seen 2026-12-07
in a host on 1.13.0: 2 closed changes (8 commits, oldest 36 days, closing #89 and #90) unpushed,
`publish --check` exiting 1 with no `will_run`. With no release configured, `publish` should push
the base branch alone (`will_run: ["push <base>"]`), keeping the version refusal for a tag to
push; or status should name the push that works there.

Severity: med
Paths: scripts/sdlc.py
Theme: release
Origin: host

## [2026-12-07-11] [bug] config warns that docs.reviewed must be a string, though it is a list of paths

`DOC_LISTS` in scripts/sdlc.py (`("read_before_design", "context")`) leaves out "reviewed", so
`docs.reviewed`, documented as a list (REFERENCE.md: `reviewed = ["site/"]`) and defaulting to `[]`,
goes to `_apply_config`'s string branch: `sdlc.py config` and `readiness` warn "docs.reviewed must be
a string" and `load_config` falls back to `[]`. The docs review itself still reads it, since
`_docs_list_at()` and factory.py's `_docs_at()` parse the base branch's TOML directly, so the harm is
the false warning, which keeps `readiness` from ever reading `complete`. Seen 2026-12-07 running
/sdlc:setup in a host on 1.13.0. Fix: add "reviewed" to `DOC_LISTS`, with a test that a list of
paths gives no warning and `config` returns it.

Severity: low
Paths: scripts/sdlc.py
Theme: setup
Origin: host

## [2026-12-07-12] [idea] Split the factory's questions by stage and reason

2026-11-22-42 asked for the factory's questions and its spurious stops to be read by stage and
reason; 290-spurious-stops-by-cause takes the stops and retires that seed when it lands. The
questions are left: `retro`'s `autonomy.asked` counts blocking, default and look questions per
change (0.29 in the window to 2026-12-07, from 1.09) but not which stage or agent raised each, or
why (a spec gap, a policy call, scope), so no one can tell which kind of question is worth keeping.
Split `asked` by the raising role and round and by a reason the ledger line can carry.
Theme: autonomy
Raised 2026-12-07.

## [2026-12-07-13] [idea] The retrospective reads what Claude Code added, and what this install has

Claude Code keeps adding built-ins that overlap what sdlc builds itself (on 2.1.332, `/code-review`
with parallel and cloud reviewers, `/security-review`, `/simplify`, the `Workflow` tool, worktree
isolation, Artifacts, `/ship` and `/steward`, scheduled agents), and some reach a region or account
later than they're announced. Nothing in the plugin notices either. Two parts: a read-only
`sdlc.py harness` that records what this install actually offers (`claude --version`, its commands
and flags, the enabled plugins, and, through one small paid `claude -p` probe kept out of the gate,
the built-in skills and tools a session gets) to `.sdlc/reports/harness-<date>.json`; and a
retrospective pass that, when `underneath.changed.claude` is true, reads the Claude Code changelog
between the last retrospective's version and today's against `docs/FEATURES.md` and that record,
and proposes adopt, wrap or keep seeds, each only for what this install has. Product stance to
settle: when a built-in covers a feature, sdlc wraps it with its own as the fallback, so a host
whose Claude Code lacks it still runs (O1). The first audit, by hand, is
.sdlc/reports/harness-audit-2026-12-07.md.
Theme: retro
Raised 2026-12-07.

## [2026-12-07-14] [bug] The evidence check reads a <path-to-clone> citation as a command never run

The repo's rule that no text names a home directory (write `<path-to-clone>`, tests/test_nothing_local.py)
and the evidence check's rule that a cited command is one the session ran, as it ran it, contradict each
other for any command run by absolute path: on 2026-12-07, 288's behaviour reviewer cited
`uv run --quiet --script <path-to-clone>/.claude/worktrees/288-…/scripts/sdlc.py config` and two more,
and `evidence_problems()` read each as "the session never ran it", costing a paid mend. Have the
evidence check match a citation whose `<path-to-clone>` stands for the main checkout's own path (the
only placeholder the rule allows), or have the briefs cite a path relative to the worktree instead.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/reviewer-behaviour.md
Theme: factory
