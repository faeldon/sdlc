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

## [2026-12-10-9] [nit] `_joined()`'s guard can still lose a path no single part of which names a script

Past 256 combinations, `.sdlc/round-tests.py`'s `_joined()` returns the product so far and each
side's strings unjoined, so `ROOT / "scripts" / "app.py"` with a many-valued `ROOT` gives
`"scripts"` and `"app.py"` but never `"scripts/app.py"`, and the test isn't picked; return
`out | {"--script"}` instead, which `_names_script()` reads as starting a script.

Theme: robustness
Paths: .sdlc/round-tests.py
Cost: S
Value: low
Raised by: 327-round-selector-runs-script (correctness)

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

## [2026-12-10-14] [nit] R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

Raised by the test review of 330-agents-shell-on-windows, round 1: tests/test_factory_agent.py:1634: R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

Theme: tests
Paths: tests/test_factory_agent.py
Cost: S
Value: med
Raised by: 330-agents-shell-on-windows (correctness)

## [2026-12-11-14] [idea] Cache the round selector's parsed graph for the tests that run it on the whole checkout

Left undone by 336-round-selector-reach, carried forward when it landed: The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call, ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must not go stale on the scratch repos that change between calls.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.
Theme: round-selector

## [2026-12-11-15] [idea] Apply the round selector's entry-point rule to modules loaded by path

Left undone by 336-round-selector-reach, carried forward when it landed: Rule (e) keeps every process-starting test on any change to a module loaded by path (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own rounds touch those most. The name graph does reach them from `factory.py`'s `main()`.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.
Theme: round-selector

## [2026-12-11-16] [idea] Keep failed round gate attempts so the selector's misses can be measured

Left undone by 336-round-selector-reach, carried forward when it landed: No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.
Theme: round-selector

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

## [2026-12-12-3] [idea] Faster landing step so the train step-memo test fits under 10 s

Left undone by 339-tests-pruned-1-14, carried forward when it landed: A train test costs ~7 s per change landed, most of it `factory._sdlc()`'s `sdlc.py` calls and each reading's git calls: a faster landing step would bring `test_the_step_memos_change_no_step` under the line (code, so not this change).
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.
Theme: tests

## [2026-12-12-5] [idea] Fix the github tracker's refusal text that names a retired `ids` key

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `scripts/trackers/github.py`'s refusal of an issue number a local folder holds says "Keep `ids = "local"`", a key `[archive]` no longer has.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.
Theme: docs

## [2026-12-12-9] [bug] A model can run a user-only skill's write steps by hand

`disable-model-invocation: true` stops only the Skill tool. A model can read a user-only skill's
`SKILL.md` and run its `sdlc.py` writes itself (`new`, `sync`, `ship`, `close`, `drop`,
`upgrade`), and a session in `auto` mode runs them unprompted. A change opened that way skips the
skill's later steps (its `serves:`, `origin:` and issue fields) and its WAIT, so only the person
should start one. Possible fixes: `/sdlc:setup` writes `ask` rules for the write commands, the write
commands refuse without a marker their skill passes, or the guide says plainly that a user-only
skill's steps aren't run by hand.

Severity: med
Paths: scripts/sdlc.py, skills/setup/SKILL.md, guide/process.md
Issue: #236
Theme: permissions

## [2026-12-12-13] [bug] The no-tracker adoption test reads the person's global git config and fails when commit signing is on

Found by the review of 343-idle-and-rest-causes.
pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails, as in round 1's first gate attempt. Point `GIT_CONFIG_GLOBAL` at an empty file for the test, or set `commit.gpgsign=false` in the scratch repo.

Severity: med
Paths: tests/test_adoption.py
Theme: tests

## [2026-12-12-14] [idea] Round selector matches a shared file name by its path

Left undone by 348-round-gate-narrower, carried forward when it landed: `plugins/factory/README.md` still picks 53 of 74 test files: its file name, `README.md`, is also the core README's, which many tests name. R1 drops the `factory` folder word as the spec asks, but the file-name needle stays. A file name shared across folders could match on its path below the top level instead (`factory/README.md`); out of this change's scope.
See .sdlc/work/348-round-gate-narrower/notes.md in its commit.
Raised 2026-12-12.
Theme: round-selector

## [2026-12-12-15] [idea] Round selector reads parameters across modules and in rule (e)

Left undone by 348-round-gate-narrower, carried forward when it landed: A parameter is read as what calls in the same module pass it (round 1), but not across modules: a function in a `tests/` helper taking a path reads nothing for its callers in a test file. Rule (e)'s `_starts()` still reads no parameter at all; reading them with `_arguments()` would widen it the same way.
See .sdlc/work/348-round-gate-narrower/notes.md in its commit.
Raised 2026-12-12.
Theme: round-selector

## [2026-12-12-16] [idea] Round selector treats an unreadable listed folder as the checkout, not scratch

Left undone by 348-round-gate-narrower, carried forward when it landed: code: [correctness] .sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals unresolved, so the folder still reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in these cases: `skills = ROOT / "skills"; for d in skills.iterdir(): _f(d)`; `base = ROOT / "skills"; d = base / "ship"; _f(d)`; `base = ROOT / "skills"; _f(base / "ship")`; and `r = ROOT; _f(r / "skills" / "ship")`. The same loop with `d.glob` written inline returns True. This drops a test the diff can affect, against R3, although no test in this repo has the shape today. Fix: for every name a passed expression reads (not only when the expression is that name), resolve the caller's `_assigned()` values or passed parameter, recursively and guarded by `seen`, and make them readable where the callee evaluates the expression (adding to the values, so it only widens). Add the loop-over-a-local case and one local-inside-an-expression case to `WIDE_LISTERS`.
See .sdlc/work/348-round-gate-narrower/notes.md in its commit.
Raised 2026-12-12.
Theme: round-selector

## [2026-12-13-3] [nit] no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Raised by the test review of 350-landing-fix-in-own-folder, round 1: tests/test_land.py:5528: no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Theme: tests
Paths: tests/test_land.py
Cost: S
Value: med
Raised by: 350-landing-fix-in-own-folder (correctness)

## [2026-12-13-6] [idea] Narrow the round gate's test pick for evidence.py changes

352's round gate changed command_parts() in evidence.py and .sdlc/round-tests.py picked nearly every test file (adoption, autopilot, board, ...), so a "round" gate took as long as ./check.sh. Measure which caller chain widened it (evidence_problems → agent → every command?) and tighten the rule, e.g. stop following callers through the agent/verdicts hubs for a pure module like evidence.py, so a change there runs test_evidence*.py and the factory tests that read evidence. Follows the picker's earlier narrowing in 336-round-selector-reach and 348-round-gate-narrower.
Theme: tests
Raised 2026-12-13.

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

## [2026-12-13-17] [idea] Count the hand gate's slots and wait cause on the board

Left undone by 359-board-machine-waits, carried forward when it landed: The hand gate (`sdlc.py`'s `_hand_slot()`) still takes slots with no hold and writes no cause into its ticket (D-default in the round's report), so the board's strip leaves its slots out of `used` and shows its wait as `cause unknown`. Giving it a hold and a cause would mean copies of `_take_hold()`/`_note_cause()` in core, pinned to the factory's.
See .sdlc/work/359-board-machine-waits/notes.md in its commit.
Raised 2026-12-13.
Theme: machine

## [2026-12-13-18] [nit] `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held.

Raised by the code review of 359-board-machine-waits, round 2: tests/test_gate_queue.py:816: `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held. On a loaded machine it could miss the `slots` wait and fail `noted == [...]`. Release the holder once the ticket reads `slots` instead of on a timer

Theme: tests
Paths: tests/test_gate_queue.py
Cost: S
Value: med
Raised by: 359-board-machine-waits (correctness)

## [2026-12-13-22] [bug] A check on a hand-built change that waits for slots creates runs/, so the hand gate refuses it as a factory run

Found by the review of 360-measure-step-cores.
pre-existing: plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`.

Severity: med
Paths: plugins/factory/scripts/factory.py
Theme: machine

## [2026-12-13-23] [bug] A record append follows a symlink in the change's tree and can write outside it

Found by the review of 360-measure-step-cores.
pre-existing: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink.

Severity: low
Paths: plugins/factory/scripts/factory.py
Theme: robustness

## [2026-12-14-1] [bug] reviewer-code can ask for a suite test for a requirement that checks.md already proves

Found by the review of 362-revert-only-to-checks.
pre-existing: plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause.

Severity: med
Paths: plugins/factory/agents/reviewer-code.md
Theme: factory

## [2026-12-14-2] [bug] the approver escalates a requirement that checks.md proves as one with no test

Found by the review of 362-revert-only-to-checks.
pre-existing: plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered.

Severity: low
Paths: plugins/factory/agents/approver.md
Theme: factory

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

## [2026-12-14-7] [idea] Turn per-command holds on by default after a green trial

Left undone by 363-agent-command-slots, carried forward when it landed: Once the person's trial run (Verification 1) is green, flip per-command holds on by default in a change of its own: drop `COMMAND_SLOTS_TRIAL` and its fallback, and say so in the docs.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-8] [idea] Test BASH_TOOL_RE against a real captured prefix script

Left undone by 363-agent-command-slots, carried forward when it landed: Save one real script Claude Code hands `CLAUDE_CODE_SHELL_PREFIX` from that run as a test fixture (Verification 2), so `BASH_TOOL_RE` and `_tool()` in `tests/test_machine.py` read the harness's real shape, not the one seen on 2.1.346 in a scratch session.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-9] [idea] A held command's own timeout includes its slot wait

Left undone by 363-agent-command-slots, carried forward when it landed: A Bash call whose own `timeout` the model sets still counts a slot's wait against it. The session's `BASH_*_TIMEOUT_MS` are raised by `COMMAND_WAIT`, but an explicit per-call timeout can't be. Watch the trial for a held command cut short this way.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-10] [idea] Hold a slot for heredoc and stdin-redirect Bash calls

Left undone by 363-agent-command-slots, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…' && pwd -P >| /tmp/claude-xxxx-cwd`. Such a command goes to `_run_unheld()`, so it runs with no slot (the session holds none either) and isn't logged, and the audit then turns per-command holds off for that version. Make the redirect optional (`\beval .* && pwd -P >\| \S+\s*$`). Add `command-run` tests with both captured shapes (heredoc and `< file`) that assert the hold and the log line, since `_tool()` in `tests/test_machine.py` always adds the redirect.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-11] [idea] Read the main checkout's settings for Bash rules

Left undone by 363-agent-command-slots, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout's project config, and "always allow" rules are saved at the repository root. `settings.local.json` is gitignored, so the worktree has no copy, and a `Bash` allow or deny rule there doesn't trigger D6's decided fallback. Add the main checkout's `.claude/settings.local.json` (and `settings.json`) to the sources, with a test that runs from a linked worktree. I did not confirm the sharing in a live session.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-12] [idea] Test every settings source bash_rules reads

Left undone by 363-agent-command-slots, carried forward when it landed: test: tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default. The fallback cases cover only the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. Add a test parametrized over all of those sources that puts a Bash rule in each and asserts `bash_rules()` names it, plus one case with `CLAUDE_CONFIG_DIR` unset and `Path.home` pointed at `tmp_path`.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-13] [idea] Fall back when a settings env sets a shell prefix

Left undone by 363-agent-command-slots, carried forward when it landed: behaviour: plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds, the host's prefix replaces the factory's, the command runs unheld, and the audit turns holds off only afterwards.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.
Theme: machine

## [2026-12-14-14] [nit] [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

Raised by the test review of 363-agent-command-slots, round 2: plugins/factory/scripts/factory.py:7061: [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 363-agent-command-slots (correctness)

## [2026-12-14-15] [bug] `sdlc.py context` run from a worktree takes its default base from that worktree's config

Found by the review of 367-base-from-main-checkout.
pre-existing: scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it.

Severity: low
Paths: scripts/sdlc.py
Theme: robustness

## [2026-12-14-17] [idea] Keep barely-run blocks out of the machine history

Left undone by 366-admit-by-measured-fit, carried forward when it landed: A block that barely ran (a gate that never started its command, an instant failure) adds a near-zero cores row to the history, and several in a row pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time (code review's nit).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-18] [idea] Announce the fallback to fixed weight during a wait

Left undone by 366-admit-by-measured-fit, carried forward when it landed: A reading that fails mid-wait switches to the fixed weight without announcing the new slot count (UX review's nit 2).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-19] [idea] Say the admission split counts slots

Left undone by 366-admit-by-measured-fit, carried forward when it landed: `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-20] [idea] The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths

A factory landing files every undone note in the approver's `decision.md` as an `[idea]` seed, so the register grows by 3 to 7 entries a landing, most of them nit-sized follow-ups that will never be built as a change of their own (it reached 70, 35 of them carried forward from landings). Two parts, built together: (1) the approver gets a fourth disposition, `→ nit`, for a nit-sized undone note (a small, local fix on named paths), which landing files as a `[nit]` entry with its `Paths:`, `Cost:` and `Value:` lines instead of an `[idea]` seed; today `UNDONE_RE` allows only `seed`, `dropped` and `bug`, and the approver's prompt says when to use `nit` rather than `seed`. (2) The factory offers the open nits touching a change's paths, as `/sdlc:intent` and `/sdlc:spec` already do for a change built by hand: today nothing in the factory path runs `sdlc.py nits --touching` (the seed path's intent drafting takes "no nit but the group's", the spec-writer only those the intent names), so a nit on a file is never offered to the next factory change that edits it; those taken go on its `Nits taken in:` line and leave the register when it lands. Part 1 without part 2 only moves the pile from ideas to nits. Related: 2026-11-21-47 (let autopilot take `next_up`'s cheap-nits lines), which drains them another way.
Theme: factory
Raised 2026-12-14.

## [2026-12-14-21] [idea] Record the machine each change ran on, so the retrospective compares durations like with like

The retrospective reads stage and step times (gates, builds, reviews, waits) as wall-clock seconds pooled across every change, but nothing records which machine a change ran on: a change built on a machine with fewer cores looks slower, and a trend can come from a change in machine mix rather than from the process. `Sdlc-Use`'s CPU seconds are the work done, not the time waited, but nothing names the machine's cores or memory, and `[machine] slots` is only what the base branch's config said. Two parts: (1) close writes an `Sdlc-Machine:` trailer on each change's `Close` commit, e.g. `Sdlc-Machine: cores=<n> mem_gb=<n> class=<hash>`, the class a hash of the machine's facts, never its name or path, added beside the existing trailers per the metrics contract (extend, never redefine); (2) the retrospective compares like with like: each duration broken down by machine class, a per-core figure (CPU seconds, or wall × cores) beside wall time, and a note when a trend comes only from a change of machine mix ("gates 40% slower, all on the 8-core class"). A `Close` commit from before the trailer is "machine unknown", never guessed, as `unmeasured` already works.
Theme: machine
Raised 2026-12-14.

## [2026-12-14-22] [idea] Qualify the factory README's "never starts ahead" claim to the default gate_jobs

Left undone by 370-gates-share-the-turn, carried forward when it landed: docs: [context] plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".
See .sdlc/work/370-gates-share-the-turn/notes.md in its commit.
Raised 2026-12-14.
