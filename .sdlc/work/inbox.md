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

## [2026-12-08-31] [idea] A retried land-fix commit still adds the Fixed while landing paragraph

Left undone by 311-kept-change-back-to-factory, carried forward when it landed: If `_say_fixed()` fails, or the process dies, after `_amend_record()` has amended the fix in, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the `Fixed while landing` paragraph is never added (the code and test reviewers' nit, round 1).
See .sdlc/work/311-kept-change-back-to-factory/notes.md in its commit.
Raised 2026-12-08.
Theme: landing

## [2026-12-08-33] [bug] An upgraded factory run's card says next: /sdlc:spec while the factory drafts the spec

Found by the review of 319-designing-card-spec-step.
pre-existing: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it

Severity: low
Paths: scripts/board.py
Theme: factory

## [2026-12-08-34] [nit] D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't.

Raised by the docs review of 319-designing-card-spec-step, round 2: scripts/board.py:659: D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't. The docstring names a first draft and a revision as running, but doesn't say that a recheck reads `waiting on you: spec draft` while it runs. One sentence there would make D1's assumption true.

Theme: docs
Paths: scripts/board.py
Cost: S
Value: med
Raised by: 319-designing-card-spec-step (context)

## [2026-12-08-36] [nit] only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of its four call sites would pass, and a held build would then read as a changed run

Raised by the test review of 321-fast-round-gate, round 2: tests/test_factory.py:357: only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so dropping the argument at one of its four call sites would pass, and a held build would then read as a changed run

Theme: tests
Paths: tests/test_factory.py
Cost: S
Value: med
Raised by: 321-fast-round-gate (correctness)

## [2026-12-08-32] [bug] A byte that won't decode in runs/costs.jsonl raises out of card_reading()

Found by the review of 315-encoding-on-windows.
pre-existing: [correctness] scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too.

Severity: low
Paths: scripts/factory_records.py
Theme: robustness

## [2026-12-08-37] [bug] The checks.md note doesn't say when a factory landing reruns the checks

Found by the review of 323-checks-rerun-docs.
pre-existing: [correctness] templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked.

Severity: low
Paths: templates/checks.md
Theme: docs

## [2026-12-10-1] [idea] Retro shows escapes by the window the introducing change closed in

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Retro: report the escape rate by the window the introducing change closed in, beside the window the bug was reported in, and how many escapes came from changes older than the window. The 0.39 counted 13 escapes from changes closed before it, and read as a fourfold rise.
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: retro

## [2026-12-10-2] [idea] Retro compares versions' escape rates over an equal horizon

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Retro: give the escape rate by plugin version over an equal horizon past each change's close, shown only once every version's row has had it, so a version's rate is never its changes' first days against another's weeks (answer 3 could not set age aside).
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: retro

## [2026-12-10-3] [idea] Retro counts a finding against an escape only when it names it

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Retro: count a finding "on an escape's paths" only when it names the bug or its rule, not when it shares a file; 216's 7 and 244's 5 such findings named 1 of their 6 escapes.
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: retro

## [2026-12-10-4] [idea] A nit that predicts a stopped run is never answered minor

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Approver or arbiter rule: a nit that says the run would stop on it (a mend that can't fix the reply) is not `minor`. Carry it as a seed at least. 2026-12-04-40 was named twice that way.
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: factory

## [2026-12-10-5] [idea] Code and test reviewers ask for real-reply tests of agent-text readers

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Reviewer prompt (code, test): a change that adds or narrows a reader of agent-written text (evidence, a decision's lines, a draft's split) needs tests built from real replies, several shapes each, and every refusal it adds says how to fix the reply in one mend.
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: tests

## [2026-12-10-6] [idea] Ask before building on a default that leaves agents untold of a refusal

Left undone by 328-escapes-read-against-reviews, carried forward when it landed: Question rule: a builder default that declines to tell agents of a new refusal they must satisfy (249's D2) is asked before the build goes on, not left to the landing's yes.
See .sdlc/work/328-escapes-read-against-reviews/notes.md in its commit.
Raised 2026-12-10.
Theme: autonomy

## [2026-12-10-10] [nit] 327's notes.md rule (e) counts predate its F1 fix

327's notes.md gives rule (e)'s count as 15 and names five files it newly picks, measured before
its F1 fix, which also picks `test_autopilot` and `test_records_ledger` (17 on this repo).

Theme: docs
Paths: .sdlc/work/327-round-selector-runs-script/notes.md
Cost: S
Value: low
Raised by: 327-round-selector-runs-script (context)

## [2026-12-10-12] [idea] Count PowerShell's file-writing cmdlets in shell_edits

Left undone by 330-agents-shell-on-windows, carried forward when it landed: `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`, `Out-File`, `New-Item`, `Add-Content`): `shell_edits=` stays a lower bound on a Windows host. Worth teaching it once a retrospective shows `PowerShell:` calls on hosts (spec, Alternatives).
See .sdlc/work/330-agents-shell-on-windows/notes.md in its commit.
Raised 2026-12-10.
Theme: factory

## [2026-12-10-13] [idea] Replace the assumed PowerShell stream fixture with a real Windows capture

Left undone by 330-agents-shell-on-windows, carried forward when it landed: `tests/fixtures/stream-powershell-calls.jsonl` is the assumed shape; replace it with a real Windows capture when the person runs the spec's Verification.
See .sdlc/work/330-agents-shell-on-windows/notes.md in its commit.
Raised 2026-12-10.
Theme: tests

## [2026-12-11-17] [bug] Reading a held change with start spends its approving hold while it still waits

`factory.py start <NNN> --for build` on a change held by an approving hold (`hold --approves`)
spends the hold's yes whenever `released.starts` is false, even when the only reason is
`still waits on <n>`, the hold's own condition. It stamps `RELEASED:` into `runs/held.md`, so the
build no longer starts by itself when the changes it waits on land, and the next
`/sdlc-factory:build NNN` asks again. Spending the yes is right when something changed since it was
given (the run, the base branch's factory config or gate, a new wait, a dropped dependency), as
303's D5 meant. It should not happen for "not yet". The build skill's Step 0 also says `start`
"writes nothing", which led a supervisor to run it as a read-only check of a held change.

To see it: hold a change with `hold <NNN> --on <open change> --approves build --run <digest>`,
run `start <NNN> --for build` while that change is still open, and `runs/held.md` gains
`RELEASED:`, with `released.voided` set and `why` holding only `still waits on <n>`.

Severity: low
Paths: plugins/factory/scripts/factory.py, plugins/factory/skills/build/SKILL.md
Introduced by: 303-held-build-continues
Theme: factory

## [2026-12-12-2] [idea] Remove the duplicate SINCE_RE and FENCE_RE bindings in factory.py

Left undone by 338-holding-module, carried forward when it landed: `factory.py` binds `SINCE_RE` and `FENCE_RE` twice each; the later binding is the one in force, which `held_record()` and `_md_spans()` read as `factory.<name>`. Unchanged here (spec, *Never*); worth a seed of its own.
See .sdlc/work/338-holding-module/notes.md in its commit.
Raised 2026-12-12.
Theme: robustness

## [2026-12-12-5] [idea] Fix the github tracker's refusal text that names a retired `ids` key

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `scripts/trackers/github.py`'s refusal of an issue number a local folder holds says "Keep `ids = "local"`", a key `[archive]` no longer has.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.
Theme: docs

## [2026-12-13-3] [nit] no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Raised by the test review of 350-landing-fix-in-own-folder, round 1: tests/test_land.py:5528: no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Theme: tests
Paths: tests/test_land.py
Cost: S
Value: med
Raised by: 350-landing-fix-in-own-folder (correctness)

## [2026-12-13-9] [nit] git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off.

Raised by the code review of 353-tests-ignore-global-git-config, round 1: tests/conftest.py:28: git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off. A person's global ignore could still change a test's `git status` or `git add`, and the intent's open question names "a global ignore". Fix by setting `core.excludesFile` and `core.attributesFile` to empty files in the config the fixture writes. This rests on git's documented defaults; I didn't run it.

Theme: robustness
Paths: tests/conftest.py
Cost: S
Value: med
Raised by: 353-tests-ignore-global-git-config (correctness)

## [2026-12-13-11] [idea] Redact a host's [evidence] redact patterns in filed replies too

Left undone by 354-evidence-redact-host-patterns, carried forward when it landed: A reply (`build/round-N.md`, a behaviour check) is filed through `_placeholders()` but not `[evidence] redact`, so a citation holding a host's pattern stays in the committed reply; it can be edited by hand, unlike the record. Redacting filed replies too (in `_defused()`'s path, with `forbidden_lines()` naming the host's matches before approve) would close it; see the build's `[default]` decision.
See .sdlc/work/354-evidence-redact-host-patterns/notes.md in its commit.
Raised 2026-12-13.
Theme: evidence

## [2026-12-13-13] [idea] Update the stale `gate_jobs` share comment in tests/test_modules.py

Left undone by 355-machine-budget, carried forward when it landed: `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged and passes.
See .sdlc/work/355-machine-budget/notes.md in its commit.
Raised 2026-12-13.
Theme: tests

## [2026-12-13-15] [bug] Factory README's config block puts `mode` (and the commented `gate_jobs`) under `[light]`, so a copied block's setting is ignored

Found by the review of 355-machine-budget.
pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`.

Severity: low
Paths: plugins/factory/README.md
Theme: docs

## [2026-12-13-16] [idea] A blank line keeps a call whole, so a command that ran reads as never run

Left undone by 356-evidence-comment-ends-at-newline, carried forward when it landed: A blank line in a call (`cd wt\n\npython3 x`) still keeps the whole call as one part, so a citation of `python3 x` reads as never run. Agents often put a blank line between steps. A line holding only whitespace could add no part, as a comment-only line now does.
See .sdlc/work/356-evidence-comment-ends-at-newline/notes.md in its commit.
Raised 2026-12-13.
Theme: evidence

## [2026-12-13-18] [nit] `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held.

Raised by the code review of 359-board-machine-waits, round 2: tests/test_gate_queue.py:816: `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held. On a loaded machine it could miss the `slots` wait and fail `noted == [...]`. Release the holder once the ticket reads `slots` instead of on a timer

Theme: tests
Paths: tests/test_gate_queue.py
Cost: S
Value: med
Raised by: 359-board-machine-waits (correctness)

## [2026-12-13-23] [bug] A record append follows a symlink in the change's tree and can write outside it

Found by the review of 360-measure-step-cores.
pre-existing: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink.

Severity: low
Paths: plugins/factory/scripts/factory.py
Theme: robustness

## [2026-12-14-3] [nit] the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements.

Raised by the code review of 362-revert-only-to-checks, round 1: plugins/factory/agents/spec-writer.md:41: the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements. Say "the test or check that would fail without it".

Theme: docs
Paths: plugins/factory/agents/spec-writer.md
Cost: S
Value: med
Raised by: 362-revert-only-to-checks (correctness)

## [2026-12-14-4] [bug] REFERENCE.md still calls the `vet` audit `check`

Found by the review of 364-ci-machine-free-tests.
pre-existing: [context] docs/REFERENCE.md:658: lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`). Line 577 says it was renamed to `sdlc.py vet` with no alias, so each of these should say `vet`. The `[commands] check` mentions elsewhere are correct and stay.

Severity: low
Paths: docs/REFERENCE.md
Theme: docs

## [2026-12-14-6] [bug] The factory README's risk-signal list leaves out behind and a person's step

Found by the review of 365-land-probe.
pre-existing: [context] plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages).

Severity: low
Paths: plugins/factory/README.md
Theme: docs

## [2026-12-14-15] [bug] `sdlc.py context` run from a worktree takes its default base from that worktree's config

Found by the review of 367-base-from-main-checkout.
pre-existing: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it.

Severity: low
Paths: scripts/sdlc.py
Theme: robustness

## [2026-12-14-18] [idea] Announce the fallback to fixed weight during a wait

Left undone by 366-admit-by-measured-fit, carried forward when it landed: A reading that fails mid-wait switches to the fixed weight without announcing the new slot count (UX review's nit 2).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-19] [idea] Say the admission split counts slots

Left undone by 366-admit-by-measured-fit, carried forward when it landed: `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-22] [idea] Qualify the factory README's "never starts ahead" claim to the default gate_jobs

Left undone by 370-gates-share-the-turn, carried forward when it landed: docs: [context] plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".
See .sdlc/work/370-gates-share-the-turn/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-23] [idea] Have open-seed recheck that nits taken in beyond the group are still free

Left undone by 371-undone-notes-as-nits, carried forward when it landed: `open-seed` doesn't check again that a nit the drafts take in beyond the group is still free at the yes: `start` refuses one claimed when it asks (R14), but a change opened between the question and the yes could claim it, and both would then retire it.
See .sdlc/work/371-undone-notes-as-nits/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-27] [idea] Catch Bash rule matcher drift when `claude` updates

Left undone by 376-bash-rules-keep-holds, carried forward when it landed: Matcher drift on a later `claude`: since D1, `deny` and `ask` rules always fall back, so drift can no longer unbind one; a later release that matched the wrapper could still make a host's narrow `allow` rule stop matching under `auto`, sending a call to the classifier. A follow-up could rerun the capture's recipe as a person's step on each `claude` update. Not in this change's scope.
See .sdlc/work/376-bash-rules-keep-holds/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-29] [nit] no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

Raised by the test review of 376-bash-rules-keep-holds, round 1: tests/test_machine.py:1786: no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (correctness)

## [2026-12-14-30] [nit] every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

Raised by the test review of 376-bash-rules-keep-holds, round 1: tests/test_machine.py:2136: every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (correctness)

## [2026-12-14-31] [nit] "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command.

Raised by the docs review of 376-bash-rules-keep-holds, round 1: plugins/factory/README.md:372: "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command. Say that they are taken to match the same way until the capture is rerun with the recipe in the fixture's `how`. The `factory.py` comment only calls the version a lower bound, and `notes.md` already records the drift risk for `allow` rules under `auto`.

Theme: docs
Paths: plugins/factory/README.md
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (context)

## [2026-12-14-32] [nit] Let the arbiter count a checks.md check as a requirement's proof, as the code reviewer and approver do

Left undone by 375-checks-count-and-quiet-history, filed as a nit when it landed: pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back.
See .sdlc/work/375-checks-count-and-quiet-history/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/agents/arbiter.md
Cost: S
Value: med
Raised by: 375-checks-count-and-quiet-history

## [2026-12-15-1] [nit] COMMAND_RE misses a typed command recorded with command-message first

Left undone by 377-user-only-writes-ask, filed as a nit when it landed: pre-existing: scripts/metrics.py:292: `COMMAND_RE` only matches an entry that starts with `<command-name>`. A non-`sdlc` command written `<command-message>` first is therefore not counted as a command, and its tags may be counted as the person's words.
See .sdlc/work/377-user-only-writes-ask/notes.md in its commit.

Theme: metrics
Paths: scripts/metrics.py
Cost: S
Value: med
Raised by: 377-user-only-writes-ask

## [2026-12-15-2] [nit] Clear inherited Bash timeout variables in the sessions timeout test

Left undone by 377-user-only-writes-ask, filed as a nit when it landed: pre-existing: tests/test_machine.py:2402: `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it).
See .sdlc/work/377-user-only-writes-ask/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 377-user-only-writes-ask

## [2026-12-15-3] [idea] Stop when an agent removes a direction told during its session

Left undone by 378-mid-run-findings, carried forward when it landed: `session_edits()` compares each watched file's text as the session started with its text as it ended. A builder that removed a direction `tell` wrote mid-session, putting back exactly the text its session started with, reads as no change at all, so the direction is lost without a stop. Closing it needs the records ledger's length (or the newest person's-write row for the change) noted when the session starts, and a stop when a row was added during the session but the ledger ends where it began. Out of R3's scope; follow-up.
See .sdlc/work/378-mid-run-findings/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-4] [nit] Clear BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test before it runs

Left undone by 378-mid-run-findings, filed as a nit when it landed: pre-existing: tests/test_machine.py:2414: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first.
See .sdlc/work/378-mid-run-findings/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 378-mid-run-findings

## [2026-12-15-5] [idea] Bring a far-behind change up to date before the train stacks it

A change past `[land] behind` gets only the `behind` signal from `land-check`; `train --begin` stacks it as it is, so each train resolves the same conflicts again through the resolver and meets the base's newer rules (a test the base added, an ignore line it added) for the first time at the gate. `train --begin`, or `land-check` past the threshold, could run `fresh` before the first stack, so the conflict is resolved once. The resolver should also read a side that deletes lines as a deletion, never "keep both": one resolution kept a test the base had deliberately deleted, caught only by a later review.

Paths: plugins/factory/scripts/landing.py, plugins/factory/agents/resolver.md
Issue: #384
Theme: landing

## [2026-12-15-6] [bug] A refusal stays an eject after its cause is gone

A train stopped on a refusal (untracked files outside the change's folder). With the cause removed by hand, rerunning `/sdlc-factory:land` still reads `next: eject`, cause `refusal`, so the only way on is to eject or stop and begin a new train, with a new question for the same batch. `_train_cleared()` forgets a refusal only when a `resolve --continue` or a commit finishes on a rerun. Expected: a rerun re-checks a `refusal` stop, and when the condition no longer holds resumes at the step it refused (`stack`), with no eject and no new question.

Severity: med
Paths: plugins/factory/scripts/landing.py
Issue: #383
Theme: landing

## [2026-12-15-7] [bug] The landing gate's own untracked output refuses the next stack

A slow gate wrote generated output into the worktree (about 54 MB). The base branch's `.gitignore` ignores that folder, but the change's branch predates the line, so the next `stack` refused: "uncommitted outside the change's folder". The landing's own gate made the files that blocked it. Expected: the untracked check before `stack` and `commit` honours the base branch's ignore rules too, or the train cleans what its gate wrote; a file the base would ignore can never land anyway.

Severity: med
Paths: plugins/factory/scripts/landing.py
Issue: #382
Theme: landing

## [2026-12-15-8] [idea] Reuse a green slow gate when a landing fix touches no build_when path

Every train runs `[commands] build` at the tip when `build_due()` says so, whatever changed since the last green run: a one-line docs fix kept by a landing review re-ran a 12-minute slow gate. When the only difference from a tip whose slow gate passed (same base, same change) is a landing fix touching no `build_when` path, reuse that green build and say so (`build: reused from land-<n>`). `check` still runs; a sensitive path in the fix, or any base movement, still runs the build in full.

Paths: plugins/factory/scripts/landing.py
Issue: #381
Theme: landing

## [2026-12-15-9] [bug] A landing fix is lost when the train ejects or stops the change

A fix given at landing (`yes, with a change`, an `R<n> (person, fix)` line) is made by `land-fix` on the stacked commit. When that train then ejects or stops the change (a red slow gate, a kept landing review, a refusal), `train --eject`/`--stop` resets the branch to its pre-train commit and the fix is gone; only the change's own records (a new `checks.md` section) survive, so the next landing's acceptance check fails until the fix is resent. One landing needed four resends, each longer. Expected: an approved landing fix survives a failed landing, either committed on the change's branch so an eject keeps it, or stored and replayed on the next landing as a resolved conflict is.

Severity: high
Paths: plugins/factory/scripts/landing.py
Issue: #380, #397
Theme: landing

## [2026-12-15-10] [bug] A train the loop stopped stays under Landing, not Needs you

When `train --run` stops on its own (a red build at the tip, a refusal, `accept` not cleared, `reask`), its card stays under Landing showing the last `runs/land-step.md` step, the same as a train in flight. The stop lives in the train's state in the git common dir, which the board never reads; `_mark_unattended()` only adds `unattended` while the run lock is held. Expected: a train card with no run lock whose `train` reading names a person's step goes under Needs you with the reading's `reason` and `way_on`, as a factory build does with `runs/stopped.md`. Test: one live change, no lock, a `next: stop` reading after a red build is under Needs you; the same with the lock held stays under Landing, unattended.

Severity: med
Paths: scripts/board.py, scripts/sdlc.py
Issue: #379
Theme: landing

## [2026-12-15-11] [bug] A default decided after the approver's decision skips review

The approver wrote `DECISION: READY` while a builder default was open; the person then answered it, and `agent --task decided` resumed the builder, whose report went to `build/round-2.md` and changed the build. `verdicts` then named `handback` with no gate and no reviewer for that round, since `decision.md` reads as decided. Expected: a builder report after the decision either voids it (kept as `decision-<n>.md`, as `restart` does) and goes through gate, review and approve again, or `--task decided` refuses once a decision is in and points to `/sdlc-factory:decide`.

Severity: med
Paths: plugins/factory/scripts/factory.py, plugins/factory/skills/build/SKILL.md
Issue: #369
Theme: factory

## [2026-12-15-12] [idea] Move the suite's costliest tests to the slow check, so most landings skip them

Every landing's tip gate, `/sdlc:ship` and CI run `./check.sh`, the whole suite: 695 s on 10 cores in the 2026-12-15 profile. This repo sets no `[commands] build`/`build_when`, so the landing's slow check, which runs only when a change calls for it, goes unused. The costliest sets could move there: `real_processes` (the landing's real child processes), `browser` (Playwright), and `test_adoption.py`'s bare-repo run through `uv run --script`. `build_when` would then match the paths each set guards (`plugins/factory/scripts/landing.py`, `scripts/closing.py`, `scripts/board.py`, the PEP 723 header of `scripts/sdlc.py`), so most landings skip them, while CI's Linux job still runs everything. Config, `check.sh` and a new `build.sh` only; no plugin script changes. Open: whether `check.sh` drops those sets or `round-check.sh` alone does; what `build_when` must match so a change that breaks one of them can never land without running it; and whether CI then runs `check.sh` plus `build.sh`. To be decided once the re-profile after 385 shows what it leaves behind.
After: 2026-12-12-3
Theme: tests
Raised 2026-12-15.

## [2026-12-15-13] [nit] Read the git common dir through sdlc.git_common_dir() in closing.py and board.py

Left undone by 385-git-reads-memo, filed as a nit when it landed: `closing.py`'s `_lock_path()` and `board.py` read `--git-common-dir` themselves rather than through `sdlc.git_common_dir()`; R9 named `sdlc.py` alone. Cheap to route through it.
See .sdlc/work/385-git-reads-memo/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py, scripts/board.py
Cost: S
Value: low
Raised by: 385-git-reads-memo

## [2026-12-15-14] [idea] Re-measure xdist load vs worksteal on an idle machine, with repeat runs and at a gate's share

Left undone by 387-xdist-worksteal, carried forward when it landed: Rerun the comparison on an idle machine, `uv run --group dev pytest -q -n auto --dist load` then `... --dist worksteal`, and record both wall times here (the intent's open question on noise across runs, and the one on a gate's share, would want two or three runs each).
See .sdlc/work/387-xdist-worksteal/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-15] [nit] Clear BASH_*_TIMEOUT_MS in the bash-timeouts test

Left undone by 387-xdist-worksteal, filed as a nit when it landed: pre-existing: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0` and `host2` cases) fails when the caller's `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set; it should `monkeypatch.delenv(..., raising=False)` both first.
See .sdlc/work/387-xdist-worksteal/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 387-xdist-worksteal

## [2026-12-15-18] [bug] A missing serves: line reads as "serving no outcome" in start's question but as a problem in status

With a product doc, an intent with no `serves:` line is worded "serving no outcome" by `factory.py`'s `serving_clause()`, the same as `serves: none`, so the person approves that. Then `sdlc.py`'s `serves_errors()` reports "serves: missing" for the open change, under both Problems and Needs you, and the board moves a running change to Needs you. Read a missing line as `none` everywhere: `serves_errors()` stops reporting it, keeping the empty, mixed, unknown-outcome and no-product-doc checks; intent and the build skill keep proposing outcomes but stop requiring the line. If it recurs, Needs you should list decisions only, not format problems.

Severity: low
Paths: scripts/sdlc.py, plugins/factory/scripts/factory.py
Introduced by: 069-intent-proposes-serves
Issue: #389
Theme: setup

## [2026-12-15-19] [idea] Ask what a change could remove, not only what it adds

Nothing in the loop asks "what could we remove?". The intent has no prompt for whether removing or changing something underneath would do instead of adding a rule, field, check or special case; the spec's Alternatives rejected weighs a subtraction only by chance; and retro's passes all lean toward adding (review bullets, skill rules, tighter review). Proposed: one intent-template prompt (what this adds or patches, and whether a removal does it instead); the spec names the subtraction option when the intent names an addition; one retro Process question from countable figures — repeat patches (a run of changes editing the same rule, file or theme, disposition a "rethink <X>" seed) and added-against-removed (review bullets, required fields, start refusals and host rules at both ends of the window, naming each rule that caused stops); and the principle stated once in `guide/process.md`, which a host's SDLC.md may add hotspots to without restating.

Issue: #390
Theme: retro

## [2026-12-15-20] [idea] Guard: scan a quoted heredoc body fed to a shell line by line

Left undone by 392-guard-command-position, carried forward when it landed: `bash <<'EOF'` whose body holds an unmatched apostrophe (`don't`) can't be scanned as commands, so the whole call falls back to `RUN_RE`: a plain-form run in a command position is still refused, while a run `RUN_RE` doesn't cover (behind `sudo`, say) passes. Following a quoted body line by line, as bash's own reading of the script does, would close that.
See .sdlc/work/392-guard-command-position/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-21] [nit] Reword the guard's refusal advice so it doesn't send the model to ask for a skill when it only mentioned a step

Left undone by 392-guard-command-position, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:~574: the refusal text tells the model to ask the person to start the owning skill. That is correct for a real run, but it is the wrong advice for a mention. The new matching makes this case rarer, so it is not this change's to fix.
See .sdlc/work/392-guard-command-position/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 392-guard-command-position

## [2026-12-16-2] [idea] Stop paying for the same setup twice in tests/test_train.py

Stop paying for the same setup twice in tests/test_train.py. The file is 35% of the suite's serial time (1,334 s of 3,805 s in the 2026-12-15 one-worker run), all of it in tests that build a scratch repo and drive a train. A read of every test on 2026-12-16, each claim checked by a second reader, found repeated setup, not repeated assertions: about 289 s serial, about 50 s of a 7-worker gate. (1) Four tests drive the identical green train of three with check="true" and only read it: test_a_green_train_of_three_gates_once, test_each_landed_change_records_its_place_in_the_train, test_a_driven_train_reads_git_within_its_bound, test_a_driven_trains_steps_read_git_within_their_bound; one drive serves all four, about 58 s. (2) Four share "three changes, begin, drive to the first close" and then read or stop: test_a_train_stacks_each_change_on_the_one_before, test_a_reading_asks_git_each_question_once, test_a_stopped_train_puts_every_unlanded_change_back, test_a_stopped_trains_rows_name_it; about 38 s. (3) The red-tip train of three is driven three times: test_an_ejection_is_recorded_and_amended_in can ride on test_a_red_tip_ejects_the_change_at_fault, and test_an_ejection_that_cant_be_recorded_still_ejects needs only two changes; about 30 s. (4) Refusals of resolve --continue that leave the rebase untouched each pay a fresh 7 s walk to the conflict and can run in sequence in one repo, as test_a_resolution_outside_its_files_is_refused already does: the four cases of test_a_staged_path_the_replayed_commit_doesnt_own_is_refused and the two sed suffixes; about 28 s. (5) Tests that build more changes than they assert about: the two land-it-again tests (test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh, test_a_kept_change_lands_through_a_fix_at_its_next_landing) and test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change need two changes, not three; test_no_build_runs_unless_a_change_calls_for_it needs one a case, not two; about 40 s. (6) Folds: test_a_train_of_three_lands_as_three_closes into test_a_rerun_resumes_the_train_and_a_second_refuses; test_train_run_makes_the_stored_fix_once with test_a_fix_the_gate_needs_is_made_before_the_gate, keeping the red-until-fixed check; the gate half of test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it into the replay test; the count of test_a_driven_train_of_two_starts_few_git_processes onto test_the_step_memos_change_no_step's memo-on run; in test_a_staged_modify_delete_resolution_lands keep one case's drive to done and assert a clean status in the others; about 95 s. Rules: every assertion survives, and every requirement id a docstring cites stays named in the test that now holds it; no fixture is shared between tests, each still builds its own repo, so this is independent of 386; at least one train of several changes still lands to done on a base with no [commands] check; a renamed or removed test is updated wherever it is named (tests/in_process.py's REAL_PROCESS_TESTS, tests/test_records_ledger.py, docs). Left out on purpose: the walk to a stack conflict is built 43 times (about 305 s), but copying a snapshot of that repo is unproven, since the records ledger in the git common dir must vouch for a copy. Measure the file's summed durations with one worker and the whole suite's wall, before and after, in notes.md.
Theme: tests
Raised 2026-12-16.

## [2026-12-16-3] [idea] Read each change's records once in retro()

Read each change's records once in retro(). scripts/retro.py's report_figures() reads every change in the window separately for autonomy, specs, cost and the pipeline, each through _records_at(), whose every file read is one `git show` with no cache. Within one retro() a change's decision.md is read three times (scripts/factory_records.py and scripts/retro.py), its Close message twice (scripts/sdlc.py), runs/ejections.jsonl twice and its build listing twice. Core has no read memo; the factory got git_memo() in 385 and 388. From tests/test_retro.py's durations (2026-12-15, one worker): retro() costs about 0.37 s on an empty repo, each hand-built change in the window adds 0.4 to 0.5 s and each factory change about 0.7 s, so the cost grows with every change a retrospective covers, and the file's 216 full calls are about four-fifths of its 450 s. None of this is profiled yet, so profile first: count git processes per retro() by caller on a window of about ten factory changes and record it in notes.md. Then remove the repeats where the count says they are: read a change's records once per retro() and hand them to each section, or batch the reads. retro() writes nothing within a call, so a per-call cache has no write to go stale on; retro-commit and the host commands retro runs stay outside it. Pin a bound on git processes for a window of N changes, as tests/test_git_reads.py does for the factory, and that the report is byte-identical before and after on the same repo. Record the count and tests/test_retro.py's summed durations, before and after, in notes.md.
Theme: retro
Raised 2026-12-16.

## [2026-12-16-4] [idea] Cut what the train's plain reading asks git

Cut what the train's plain reading asks git. `factory.py train` with no flags (cmd_train() into _train_reading(), plugins/factory/scripts/landing.py) is taken before every step, by the unattended loop and by tests/train_driver.py. 310's notes measured 352 git calls for the 12 readings of a green train of three, against 142 for all of its land, gate --land and land --close steps in 388's notes, and tests/test_train.py bounds a train of two at 559 git processes with 508 measured. 310, 385 and 388 removed repeats within one command; what is left is that every reading starts from nothing. Profile first: git processes per reading by caller, at each step of a train of three, in notes.md. Then cut where the count says. Two candidates to check, not findings: questions a reading asks about every change when only the next step's change needs them, and answers that cannot change while no step runs between two readings (a landed change's commits, the batch's order). No answer may outlive a write: the memo's rule holds (385 R1 to R4: a write, a child process, a lock or a wait empties it), and nothing is kept on disk between processes. Lower READING_GIT_BOUND, TRAIN_GIT_BOUND and STEP_GIT_BOUND in tests/test_train.py to the new figures, and record tests/test_train.py's summed durations before and after in notes.md. landing.py is on [review] sensitive.
Theme: landing
Raised 2026-12-16.

## [2026-12-16-6] [nit] Unset BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test's `{}` and `x` cases

Left undone by 396-spawn-git-in-tests, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `{}` and `x` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment the suite runs in, never unsetting them, so they fail when the gate is run from an agent session that exports them (as `factory.py check` from a builder does). They fail the same with the switch set, so they are not this change's; a `monkeypatch.delenv` of both would fix them.
See .sdlc/work/396-spawn-git-in-tests/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 396-spawn-git-in-tests

## [2026-12-16-9] [nit] Clear BASH_*_TIMEOUT_MS in the bash-timeouts test

Left undone by 398-delete-round-selector, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: its `host0` and `host2` cases fail when the suite runs inside a factory builder session, which sets both (420000, 900000). They pass with both unset. The test should `monkeypatch.delenv` both before setting its own.
See .sdlc/work/398-delete-round-selector/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 398-delete-round-selector

## [2026-12-16-10] [nit] `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, so its `host0` and `host2` cases fail inside a builder session.

Raised by the test review of 398-delete-round-selector, round 1: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, so its `host0` and `host2` cases fail inside a builder session. It should `monkeypatch.delenv` both first. `notes.md` already records this.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 398-delete-round-selector (correctness)

## [2026-12-16-11] [nit] delenv the session's bash timeout vars in test_a_sessions_bash_timeouts_make_room_for_the_wait

Left undone by 399-delete-round-check-stub, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `host={}` and `BASH_DEFAULT_TIMEOUT_MS=x` cases don't `monkeypatch.delenv` `BASH_DEFAULT_TIMEOUT_MS` / `BASH_MAX_TIMEOUT_MS`, so run from inside a factory agent's session (which sets them to 420000/900000) they read the session's values and fail (720000/1200000). They pass with both unset. Out of this change's scope; a one-line `delenv` for each in the test fixes it.
See .sdlc/work/399-delete-round-check-stub/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 399-delete-round-check-stub

## [2026-12-16-12] [idea] Refuse a round whose build edits the register

A change's branch never edits `.sdlc/work/inbox.md`, but the rule is checked only at the landing's `commit`, after the build, every review round and the approver have read a diff that can never land. Seen in one host on one day: the base's check went red over a new register entry, and two of three changes built meanwhile "fixed" it by editing the register on their branch; each reached ready and was refused at `commit`, and one cost an escalation and a paid reask. Proposed: `gate` (or `verdicts`) refuses a round whose working tree touches the register, naming the file and the way out (entries go in the change's `entries.md`, which close files), so the builder restores it at its next fix in round 1; the builder's task can also say the rule beside "never commit", but the check is what holds. The issue's second half, a refused `commit` that stays `eject` after its cause is gone, is 2026-12-15-6.

Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/builder.md
Issue: #394
Theme: factory

## [2026-12-16-13] [bug] The evidence check rejects a backslash-escaped citation and a hook-refused run

`evidence_problems()` matches a cited command to the session's run of "that exact command, runs of whitespace aside". A reviewer that ran `… {} \;` and cited it in inline code as `… {} \;` is told "the session never ran it", and its mend and reask double the backslashes again, so the change goes to `way: hand` though every reviewer passed. A Bash call a PreToolUse hook blocked is also never a run, so a reviewer proving "the hook refuses this" can't cite the refusal it saw. Expected: a citation is compared after undoing Markdown escaping (or a fenced citation, which keeps backslashes as typed, is accepted and the agents are told to cite in fences), and a hook-blocked call counts as run with the hook's refusal as its result, or the problem says "refused by the hook" and a claim that it is refused accepts it. Seen once: one paid reask, and a change that passed gate, code, security, test and behaviour shipped by hand.

Severity: med
Paths: plugins/factory/scripts/evidence.py
Issue: #395
Theme: evidence
