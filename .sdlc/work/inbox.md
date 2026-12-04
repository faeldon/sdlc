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

## [2026-11-20-58] [nit] `_vouch()` calls `closing._unlock` but `_try_lock` from the local module.

Raised by the code review of 199-landing-records-unforgeable, round 1: scripts/sdlc.py:3283: `_vouch()` calls `closing._unlock` but `_try_lock` from the local module. Both work, but a one-line comment would say why the pair is split.

Theme: docs
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 199-landing-records-unforgeable (correctness)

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

## [2026-11-21-38] [nit] `_hand_digests` runs `git hash-object` once per call and ignores its stderr.

Raised by the code review of 214-ci-green, round 1: scripts/sdlc.py:3076: `_hand_digests` runs `git hash-object` once per call and ignores its stderr. If it fails, the fallback silently hashes raw bytes, so a git failure could make a record read stale only on the next run. That is safe, but a one-line comment saying so would help.

Theme: docs
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 214-ci-green (correctness)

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

## [2026-11-22-23] [nit] `_park_deadline_at()` runs a `git show` for each build-stage change inside the status loop.

Raised by the code review of 229-park-hardening, round 1: scripts/sdlc.py:11036: `_park_deadline_at()` runs a `git show` for each build-stage change inside the status loop. Read it once before the loop, as `_gate_jobs_at()` is.

Theme: refactor
Paths: scripts/sdlc.py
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

## [2026-11-22-52] [bug] Build's report and overview still send a factory change to /sdlc:ship, though 103 made land do what ship does

Since 103 (closed 2026-11-17), `/sdlc-factory:land` does everything `/sdlc:ship` does for a factory change, an ESCALATE included as one of the signals its single question covers. But `skills/build/SKILL.md` still words the hand-off as ship's. Its overview says "ready to ship. The person ships it with `/sdlc:ship`, from that worktree", its decisions paragraph says "`/sdlc:ship` shows them all", and Step 4 has the supervisor say "NNN-slug is ready to ship". Land appears only lower down, as one of two equal options when the person asks what's ready. A supervisor following the text steers the person to ship by hand. Seen in a host on 2026-11-22: a supervisor told the person to `cd` into an escalated change's worktree and run `/sdlc:ship 123`, and the person had to ask whether land would do. Fix: build's overview, decisions paragraph and Step 4 report name `/sdlc-factory:land NNN` from the main checkout as the way on, and `/sdlc:ship` only for what land refuses: a change built by hand, or an irreversible path with no way back proposed. A test in `tests/test_skills.py` should fail if build's report names ship before land.

Severity: low
Paths: plugins/factory/skills/build/SKILL.md, tests/test_skills.py
Introduced by: 103-landing-does-what-ship-does
Origin: host

## [2026-12-04-4] [idea] Record a hash of spec.md at the end of /sdlc:spec so hand-written specs get drift figures

Left undone by 240-spec-failure-metrics, carried forward when it landed: A spec written with `/sdlc:spec` still has no drift: recording a hash of `spec.md` when design ends would give it one (the intent's resolved question names it as a possible follow-up).
See .sdlc/work/240-spec-failure-metrics/notes.md in its commit.
Raised 2026-12-04.
Theme: retro

## [2026-12-04-5] [idea] Stop a run when an agent edits decisions.md or spec.md

Left undone by 241-requirements-the-factory-checks, carried forward when it landed: pre-existing: plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it.
See .sdlc/work/241-requirements-the-factory-checks/notes.md in its commit.
Raised 2026-12-04.
Theme: factory

## [2026-12-04-7] [nit] brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Raised by the security review of 242-recover-items-as-written, round 1: plugins/factory/scripts/landing.py:384: brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 242-recover-items-as-written (contract)

## [2026-12-04-13] [idea] A person's direction reaches a running build, and an answered decision is never raised again

A person's words can't reach a build once it runs: a direction given after a restart's yes ("keep
the screen in this change, build it in mock mode") waited in decisions.md until the next step,
because `restart --words` only works before the restart, and the builder meanwhile split the spec
on the approver's suggestion. An approval given mid-review had no step to reach the builder. And a
builder resumed once per decision raised the same canvas question twice after it was answered. Keep
a direction file in the change's folder that the builder reads at the start of every step (build,
rework, fix, mend), so words given mid-run land at the next step without a restart; and answer a
decision the ledger already holds from the ledger, never raising it again.
Theme: factory
Priority: high
Origin: host
Raised 2026-12-04.

## [2026-12-04-14] [idea] A decision approving an artifact records the version approved

When a person approves an artifact a build depends on (a design, a board, a document kept outside
the repo), the ledger records only that they approved it, not which version. A builder then built
from a version from before the person's last two changes, and no reviewer could tell, since nothing
said which version was the approved one. Let a decided line carry the version approved
(`→ decided: approved @ <version>`), hand it to the builder with the decision, and have the
reviewers flag a build that names another version. What a version is, and how a build names the one
it used, stays the host's.
Theme: factory
Priority: high
Origin: host
Raised 2026-12-04.

## [2026-12-04-15] [idea] A round after a person's answer reviews what the answer changed

Each answer that departs from a default costs a whole round: a round whose only new work was one
decided answer reran every reviewer on the whole change at full depth. When a round's only new work
is a `decided` step or a restart's words, give its reviewers the delta since the last reviewed
round and the answer, and run only the reviewers its paths call for (security only when the delta
touches a sensitive or trust-boundary path); full depth returns only when the delta needs it. The
factory's counterpart of the idea that ship's re-review after fixes reads the fixes.
Theme: factory
Priority: high
Origin: host
Raised 2026-12-04.

## [2026-12-04-16] [idea] The landing's question lets the person change the impact

`/sdlc-factory:land` stamps the approver's impact. An approver said `major`, the person judged
`minor`, and the only way to land it with `minor` was to ship by hand. Let the landing's question
take a changed impact, as ship's "edit the message" does, recorded as the person's.
Theme: factory
Priority: high
Origin: host
Raised 2026-12-04.

## [2026-12-04-17] [idea] The build's hand-back is a step verdicts names

The supervisor forgot the build's hand-back (`stage NNN test` after `done`), leaving a finished
change at `stage: build`. Have `verdicts` return `next: handback` while a readable decision is in and
the stage hasn't moved, so the hand-back is a step the loop names rather than one to remember.
Theme: factory
Priority: high
Origin: host
Raised 2026-12-04.

## [2026-12-04-20] [idea] Retire read_evidence() and the old-rules evidence fallback

Left undone by 244-evidence-from-transcript, carried forward when it landed: Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244 (the spec's *Ask first*).
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.
Theme: factory

## [2026-12-04-21] [idea] Name a missing evidence record in evidence_problems() instead of falling back

Left undone by 244-evidence-from-transcript, carried forward when it landed: The agent being checked can force the old-rules fallback for its own reply: a directory at its record's path, or an edit to an earlier run's section, makes the next write fail, and then a typed `exit: 0` passes again (the security review's round-1 note, not kept as a change). `land` catches an edited record but not a missing one. Record a failed write under `runs/` and have `evidence_problems()` name the missing record.
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.
Theme: factory

## [2026-12-04-22] [idea] Narrow the evidence redaction's over-matching on names like max_tokens

Left undone by 244-evidence-from-transcript, carried forward when it landed: The credential redaction (round 1, security C1) errs wide: a line such as `max_tokens: 4096` in a call's output is redacted too. Narrow it if a record shows that costing a reader.
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.
Theme: factory

## [2026-12-04-28] [bug] A landing rerun after a failed commit drops "Changed since its last review"

Found by the review of 246-own-files-and-readable-escalations. `_unreviewed_at_test()` reads the paths changed since the last review only at `stage: test`; a rerun after a failed commit runs at `stage: shipped`, so the commit that lands omits the paths and `unreviewed=<n>` from `Sdlc-Landed`.

Severity: low
Paths: plugins/factory/scripts/landing.py
Theme: factory

## [2026-12-04-30] [bug] Shipping a stopped factory change by hand never shows its assumed decisions

`preflight`'s branches name `factory.md` only when the change has a `decision.md` (`scripts/sdlc.py`, `SHIP_BRANCHES`). A factory run that stops before the approver (an evidence stop, a third red gate, a stop the person ships around) leaves no `decision.md`, but can leave defaults the builder assumed in `decisions.md`, unticked. `/sdlc:ship` then neither shows nor confirms them, the change lands on defaults the person never saw, and its commit carries the lines unticked. Repro: a Tier 2 factory change whose builder raised three `default` decisions, stopped by `verdicts` at round 2 before `approve`, then shipped with `/sdlc:ship NNN`: ship's question and preview say nothing of the three, and `sdlc.py ship` doesn't refuse. Fix: name `factory.md` (or a part of it for decisions) whenever `decisions.md` has an open `- [ ]` line, and have ship show each assumed default with its options, the person's yes confirming each as shown or changing one, as the landing's question does; `sdlc.py ship` refuses while one is still open, as it does for an undone note.

Severity: med
Paths: scripts/sdlc.py, skills/ship/SKILL.md, skills/ship/factory.md
Introduced by: 056-ship-reads-rare-branches
Theme: factory
Origin: host

## [2026-12-04-32] [idea] A board card says in one line what a stop needs, and keeps the raw problems folded

A factory card that is mending, or stopped, prints every problem from `runs/stopped.md` in full,
in red, under the card (`scripts/board.py`, the card's `problems`, drawn by `scripts/board.html`).
An evidence stop on a builder that chained four commands with `;` filled a narrow column with
three paragraphs, each repeating the whole chained command, about a run the person had nothing to
do for: the supervisor was already mending it. A person learns to skip the red, and then misses
the one card that does need them.

What the card should show instead:
- One line for the state, in the person's words, from what the card already reads: mending,
  `mending the builder: re-running 3 commands it chained in one call` (not red: nothing is
  asked of the person); stopped, the way-on sentence `read_stop()` already gives
  (`needs you: rerun /sdlc-factory:build NNN`), the one line in red.
- The problems themselves folded, `3 problems ▸`, opening to the text as it is now, or a link to
  `runs/stopped.md`; a long command in a problem shortened to its first words, whole on hover.
- Red kept for what sits under Needs you, as status's `■ Needs you` does, so the colour means
  "act" on every card: mending, a gate running and a park are not red.

Theme: board
Origin: host
Raised 2026-12-04.

## [2026-12-04-33] [bug] Builders keep citing commands they chained with `;`, so each such report costs the run its one mend

`evidence_problems()` (`plugins/factory/scripts/factory.py`) is right to refuse a cited command
that ran only as a part of a `;` chain: the chain's exit is its last command's, so it doesn't tell
for the others ("it ran only as part of `…`, whose exit doesn't tell for it: run it on its own").
A `&&` chain that exited 0 does tell (`_part_exit()`). But the builder's prompt
(`plugins/factory/agents/builder.md`) never says so, and builders keep running their checks as one
`pytest …; ruff check …; ruff format --check …; pytest …` call and citing each part. Seen on three
changes in a day: each stopped after round 1's report with one problem a part, and the run spent
its one builder mend having the builder rerun each command alone; a second evidence problem in the
same run then had no mend left, and one change was shipped by hand. Repro: a builder report whose
`## Evidence` cites `pytest a` and `ruff check b`, with the session's record holding only
`pytest a; ruff check b` (exit 0): `verdicts` stops with two "run it on its own" problems, way
`mend`. Fix: tell the builder and the resolver, where their prompts ask for `## Evidence`, to run
each command they will cite as its own call, or to join them with `&&` and never `;`; and have the
problem itself say so ("run it on its own, or join it with `&&`"), so a mend fixes it on the
first try.

Severity: med
Paths: plugins/factory/agents/builder.md, plugins/factory/agents/resolver.md, plugins/factory/scripts/factory.py
Introduced by: 249-cited-part-of-a-command
Theme: factory
Origin: host

## [2026-12-04-34] [idea] Build from a seed in one answer: the intent, a Tier 2's spec and the run behind one yes

Today a seed takes three steps to start building: /sdlc:intent → yes → type /sdlc-factory:build
NNN → yes (and for a Tier 2 the spec is approved in that second question). The person mostly
accepts the intent as drafted; the spec is what they review. If /sdlc-factory:build accepted a
register id, it would draft the intent privately (as autopilot keeps its drafts in its report
folder), and for a Tier 2 run the spec-writer on that draft straight away, then ask one question
showing the intent (with its tier, serves: and origin:), the spec and the run. The yes creates the
change, its worktree and its issue through sdlc.py new, writes spec.md, and starts the build;
nothing public or committed happens before it. Its answers keep the parts separable: edit the
intent, revise a requirement, change the tier, no. For a Tier 1, whose Approach is its spec, it
is one answer from seed to build; for a Tier 2 the only spend before the yes is the spec-writer's
run, which the question says.
Theme: factory
Raised 2026-12-04.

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
Raised 2026-12-04.

## [2026-12-04-37] [idea] Have `_ship_args()` call `_untracked_outside()`

Left undone by 252-land-fix-untracked-strays, carried forward when it landed: `_ship_args()` builds the same "untracked outside the folder and `STATE_FILES`" list inline; it could call `_untracked_outside()`. Left alone: out of this change's scope, and 250 is editing nearby.
See .sdlc/work/252-land-fix-untracked-strays/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-38] [idea] Check that `closed`'s `refusals` is always a list before `_record_land()` iterates it

Left undone by 256-land-step-placeholders, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:1846: `plain` there is the `refusals` value from `closed`. If that value were ever a plain string rather than a list, `_record_land()` would iterate it character by character. I did not check what `closed` returns, so this is only a possible problem, and not part of this change.
See .sdlc/work/256-land-step-placeholders/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-39] [bug] An escalated factory change stays under Needs you after every decision is answered

`needs_of()` (`scripts/sdlc.py`, ~line 5562) adds "reconsider the approach" for any `decision.md` with a `## Reconsider the approach` section, and nothing clears it but landing or a rebuild: `/sdlc-factory:decide` answers every ledger item and reports `next: ship`, while `status` and the board still say "needs you: reconsider the approach". Seen on 258-build-report-names-land on 2026-12-04, whose approver's reconsider note itself said the approach was sound (only the scope too narrow). Fix: count the reconsider note as acknowledged once `decide` has answered every item, or have `decide` ask it as a look like the approver's other reasons, so `status` agrees with `decide`'s `next`.

Severity: low
Paths: scripts/sdlc.py, plugins/factory/skills/decide/SKILL.md, plugins/factory/scripts/factory.py
Introduced by: 107-board-needs-you
Theme: factory

## [2026-12-04-40] [bug] The evidence check can't read a cited command that spans lines

`evidence_problems()` (`plugins/factory/scripts/factory.py`) compares a cited command with the session's record, but a command holding a quoted multi-line argument (`python3 -I -c "…"` over several lines) is cut at its first newline when read from the reply's `## Evidence` (`cited_commands()`), so it never matches what the session ran: "the session never ran it; it ran <the same command>". The one mend can't fix it, since the agent cites it the same way again. On 2026-12-04 it ejected 254-stopped-run-assumed-decisions from a landing train after its landing behaviour check's mend, though nothing was wrong with the change. Fix: read a cited command whole across lines (to its closing fence or quote), or match a cited prefix that ends inside an open quote against the record; and/or tell the reviewers to put a multi-line script in a file and cite the file's run.

Severity: med
Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/reviewer-behaviour.md
Introduced by: 244-evidence-from-transcript
Theme: factory

## [2026-12-04-41] [bug] A cited command's earlier red run outranks the later green run of the same command inside an `&&` chain

`evidence_problems()` (`plugins/factory/scripts/factory.py`) looks up a cited command first as a whole call (`last[key]`). Only when no whole call matches does it fall back to a part of a chain (`_part_run()`). So a builder that ran `npm run check` alone, saw it fail, fixed the test, then ran `sed -i … && npm run check` (exit 0) is stopped with "its last run exited 2". The exact-match lookup finds the stale red run and never sees the later green one. Seen on one change in a host, costing its one builder mend. Repro: a session record with call 1 `X` (exit 2) and call 2 `fix && X` (exit 0), and a report citing `$ X`: `verdicts` stops on exit 2. Fix: take the latest run of the command, whole or as a part whose exit the call tells (`_part_exit`), and judge that one.

Severity: med
Paths: plugins/factory/scripts/factory.py
Introduced by: 249-cited-part-of-a-command
Theme: factory
Origin: host

## [2026-12-04-42] [bug] A stop whose one mend is spent tells the person to rerun the build, which reads the same reply and stops again

When a role's one mend has been used and its reply still fails the evidence check, `verdicts` names the stop's way `rerun`, and `runs/stopped.md` and the board say to "fix its cause, then /sdlc-factory:build NNN". A rerun reads the same reply file and stops on the same problems, so `rerun` can never move the run on. The only ways forward are to ship by hand or to edit a record no one should edit. This happened twice in a host: one change was shipped by hand, and another is stuck now. The same dead end ejected 254-stopped-run-assumed-decisions from a landing train on 2026-12-04, where the stop's way-on was to leave the change out. Fix: when the stop is an unreadable reply after its mend, name the way `ship` (or a new `reask`). Or let a rerun start a fresh session of that role for that round, once, writing over the reply, so that "rerun" means something.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/skills/build/SKILL.md
Theme: factory
Origin: host

## [2026-12-04-43] [bug] Autopilot leaves a held change at stage: build when its run ends

Autopilot holds a change that touches the code it runs or a guarded path (`hold_causes()`, `plugins/factory/scripts/autopilot.py`), but leaves it at `stage: build` even once its `decision.md` reads READY. When the run ends, nothing hands it back to `stage: test`, so `/sdlc-factory:land`'s `land-check` (which takes only `stage: test` changes) never sees it, and `status` lists it under Building. On 2026-12-04, run 20261204T074031Z held 250, 251 and 252, each with a READY decision and `verdicts` reading `done`; the landing couldn't take them until the supervisor ran `factory.py stage <NNN> test` by hand for each. Fix: when autopilot holds a change whose `verdicts` reads `done`, hand it back to `stage: test` (as a supervisor's Step 3 does), so the held change is ready to land; or have the run's end do it for every held change.

Severity: med
Paths: plugins/factory/scripts/autopilot.py
Introduced by: 216-autopilot
Theme: factory

## [2026-12-04-44] [bug] A cited command piped into another reads the pipe's last stage's exit, so its own pass or fail can't be told

`evidence_problems()` (`plugins/factory/scripts/factory.py`) judges a cited command by its exit in the session's record. A builder that runs `uv run pytest … 2>&1 | tail -3` and cites the `pytest` part gets `tail`'s exit, which is 0 whatever pytest did, so the check refuses it ("it ran only as part of `…`, whose exit doesn't tell for it: run it on its own"), costing the run its one mend. Seen on 261-build-from-a-seed's round 1 on 2026-12-04. Fix: tell the builder and resolver to run a cited check unpiped (or with `set -o pipefail`), and have the refusal say so; or read the pipeline's status when the record holds it. Change 263 lists this as an open question.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/builder.md, plugins/factory/agents/resolver.md
Introduced by: 249-cited-part-of-a-command
Theme: factory

## [2026-12-04-45] [bug] Ship's skill cases hit the environment the same way on two different changes

On 2026-12-04, `factory.py cases` for 251-ship-rereview-reads-fixes and for 254-stopped-run-assumed-decisions each ran ship's three cases: `ship-behaviour` passed on both, and `ship` and `ship-open-finding` both came back `environment` with the same graders failing: `asks-script` ("Bash called 0x") and `asks-the-question` ("pattern not found in last_message"). Two changes to different parts of ship landing on identical "environment" results suggests either the sandbox no longer lets ship's flow reach its first command, or a real regression in ship that the case classes as the environment. Either way a paid run that can't tell the two apart is weak evidence at the landing. Traces: `.sdlc/reports/cases-2026-12-04-6/` and `-7/`. Fix: find which it is; if the sandbox, fix the case's scaffold so `ship` runs; if ship, file the regression.

Severity: med
Paths: evals/ship/case.yaml, evals/ship/scaffold.sh, evals/ship-open-finding, skills/ship/SKILL.md
Theme: factory

## [2026-12-04-46] [bug] split_draft misreads a fence inside a spec draft's notes

`split_draft()` (`plugins/factory/scripts/factory.py`) splits the spec-writer's reply into the draft, its questions and any preamble. When the draft's notes or questions hold a fenced block, the split lands in the wrong place, so the draft or its questions come back cut or merged. Seen on 240-spec-failure-metrics and 246-own-files-and-readable-escalations; each needed `agent --task spec --recheck` to get a usable draft. Fix: track fences while splitting, so a ` ``` ` line inside a section never ends it, and test a reply whose notes hold a fenced block.

Severity: low
Paths: plugins/factory/scripts/factory.py
Introduced by: 105-factory-run-records
Theme: factory

## [2026-12-04-47] [bug] A transient git index.lock during a train's commit is recorded as a refusal the loop won't retry

When a landing train's `commit` step meets a transient `index.lock` held by another git process, `land` fails and the train records it as a refusal (`_land_refused()`, `plugins/factory/scripts/landing.py`): a stop whose next step is `eject`, which the loop never retries. Seen on 248's landing: the only way on was `train --stop` and a fresh landing. Fix: tell a lock git reports (`index.lock` / "Another git process") from a real refusal, and retry that step after a short wait, a bounded number of times, before calling it a refusal.

Severity: low
Paths: plugins/factory/scripts/landing.py
Theme: factory

## [2026-12-04-48] [bug] The landing's own landing.py and the change's own sdlc.py can disagree on ship's arguments

A landing runs `main`'s `landing.py`, which calls the change's own `sdlc.py ship` in this repo (`_own_script()`). When a change alters what `ship` requires (as 246 did: an unclaimed untracked file now refuses without `--add`/`--leave`), `main`'s `landing.py` passes the old arguments and the change's new `ship` refuses its own landing. 246's factory landing stopped this way and had to be shipped by hand. Fix: let the landing read what arguments the change's `ship` needs (or have `ship` accept the landing's old form for one release), or run the change's own `landing.py` too, so the two always agree.

Severity: low
Paths: plugins/factory/scripts/landing.py, scripts/sdlc.py, scripts/closing.py
Introduced by: 015-own-script-handoff
Theme: factory

## [2026-12-04-49] [idea] A landing train doesn't re-stack and re-gate when the base branch moved only by register commits

A train follows main moving under it (land.moves) by re-stacking every change and gating the tip again, but a commit that touches only .sdlc/work/inbox.md (File/Update/Retire) can't change what the gate tests. On 2026-12-04, register commits during 255's train cost it two extra gates and two landing review rounds. Treat a move whose new commits touch only the register as no move: rebase without a new gate or review.
Theme: landing
Raised 2026-12-04.

## [2026-12-04-50] [idea] A light run's last round can rework a doc-only kept change

At the light depth a run has 2 rounds, so a change the arbiter keeps in round 2 is never reworked: the run ends exhausted and the approver escalates. On 2026-12-04, 258 escalated over one README word ("ready to ship" → "ready to land"). When the last round's kept changes touch only docs, allow one small rework and a docs-only review instead of escalating.
Theme: factory
Raised 2026-12-04.
