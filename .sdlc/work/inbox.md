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

## [2026-11-21-24] [idea] Let ugrep's `-O EXT` pass the read-only grep check while BSD's `-O` stays refused

Left undone by 212-landing-gaps, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:816: `GREP_FOLLOWS` refuses `-O` (BSD's follow-links flag) for every grep, so ugrep's harmless `-O EXT` (search by file extension) is refused too. This is overly strict, not a hole.
See .sdlc/work/212-landing-gaps/notes.md in its commit.
Raised 2026-11-21.
Theme: permissions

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

## [2026-11-21-47] [idea] Let autopilot take `next_up`'s cheap-nits lines

Left undone by 216-autopilot, carried forward when it landed: `next_up`'s cheap-nits lines (`rule: nits`) carry no seed id, so autopilot never takes them, though `READY_RULES` lists them.
See .sdlc/work/216-autopilot/notes.md in its commit.
Raised 2026-11-21.
Theme: autonomy

## [2026-11-22-44] [idea] Review the six commands no record has used in three windows

`sdlc.py groups`, `lookup` and `next-entry`, and `factory.py stage`, `start` and `write-spec`, have been on the retirement list for three windows running. Several may run only from skills outside a change's sessions, which `surface` can't see. So check each against the skills and code that call it, and retire or fold in only those nothing needs. Leave `resolve` and `fresh`, which run only on a conflict.
Theme: refactor
Raised by the retrospective of 2026-11-22.

## [2026-12-07-6] [idea] Read why this window's escapes got through the review

20 escapes in 51 changes (0.39, against 0.09 over 34), 16 of them on factory changes. 216's and
244's reviews held findings on the escaped bugs' paths (7 and 5) that were let through, and 244
and 249, both evidence work, let three through each. Read each escape against its change's review:
which on-path findings were answered recorded or minor, and whether fewer questions (0.29 per
change, from 1.09) or the Claude Code and plugin versions that moved underneath explain the rise.
Name a class for the review doc's "The ways this repo's code fails" where one recurs.
Theme: retro
Raised by the retrospective of 2026-12-07.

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

## [2026-12-07-33] [idea] One read-if-file helper for factory_records.py's readers

Left undone by 299-module-tidy-up, carried forward when it landed: `factory_records.py` reads a file-or-empty in five more places (`reading()`, and the readers at lines ~587, ~617, ~672, ~1410), some without `errors="replace"`; one module-level helper could serve them all, but they differ in error handling, so it's left out of this change.
See .sdlc/work/299-module-tidy-up/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-08-10] [bug] The retrospective's accept stops count the train's own as-stacked accept runs, which stop nobody

Found by the review of 308-ready-wait-cleared.
pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count.

Severity: high
Paths: scripts/factory_records.py, docs/REFERENCE.md

## [2026-12-08-11] [idea] A person's landing rerun after a refused commit doesn't require unpassed checks to run

Left undone by 308-ready-wait-cleared, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case.
See .sdlc/work/308-ready-wait-cleared/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-12] [bug] The test helper `_git()` decodes git's output with the locale on Windows, so CI on main is red

`tests/test_sdlc.py`'s `_git()` runs `subprocess.run(text=True)` with no `encoding="utf-8"`, so on
Windows it decodes git's output with the locale's code page, against the repo's rule that every
text-mode `subprocess.run` names `encoding="utf-8"`. `test_mark_spec_records_the_blob_of_spec_md`
(portable) reads a spec holding "—" back through `git cat-file`, and on CI's Windows job the em
dash's UTF-8 bytes decode as cp1252, so the comparison fails; it should read the bytes as written.
`mark-spec` itself is right: the blob id matches. To see it: CI's Windows job on main, red since
bddbcc16 (Close 307-retro-figure-gaps). Fix: `encoding="utf-8"`, `errors="replace"` in `_git()`;
line 3256 also writes a spec without `newline="\n"`.

Severity: high
Paths: tests/test_sdlc.py
Introduced by: 307-retro-figure-gaps
Theme: tests

## [2026-12-08-17] [idea] A build round's gate runs only what the round's diff can affect

A build round's gate runs only what the round's diff can affect, so it finishes in under a
minute; the full suite stays where it guards main. Today every round gate runs ./check.sh in
full (ruff, 3,039 tests, two plugin validates): median 305s alone last window, 7-10 minutes
under today's load, and a builder may pay it up to three times a round. Split the base
branch's check in two: a fast round check (ruff on the changed files, the tests that import or
exercise what the diff changed, from the import graph, plus a small always-run set such as
test_skills and test_nothing_local, and the two validates) and the full check, which the
landing train's tip gate and CI keep running unchanged, so nothing reaches main less checked
than today. A test the map misses still fails at the landing tip, at a higher price; the
change says how often that happened. Target: a round gate under 60s on this repo.
Theme: gate
Raised 2026-12-08.

## [2026-12-08-13] [bug] _run_check()'s docstring says it is the only place a host's command runs

Found by the review of 314-docs-tell-the-truth.
pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build.

Severity: low
Paths: plugins/factory/scripts/factory.py

## [2026-12-08-14] [idea] Say in the process guide who reruns a factory change's checks, if it should

Left undone by 314-docs-tell-the-truth, carried forward when it landed: pre-existing: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept`
See .sdlc/work/314-docs-tell-the-truth/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-15] [bug] the checks.md entry leaves out the factory landing's rerun

Found by the review of 314-docs-tell-the-truth.
pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note.

Severity: low
Paths: docs/FEATURES.md

## [2026-12-08-16] [nit] reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

Raised by the security review of 314-docs-tell-the-truth, round 1: plugins/factory/scripts/factory.py:5528: reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

Theme: docs
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 314-docs-tell-the-truth (contract)

## [2026-12-08-18] [bug] The evidence check rejects a cited "cd <path-to-clone> && cmd" that the session ran from its worktree

The evidence check rejects a cited "cd <path-to-clone> && cmd" though the session ran cmd from its worktree. Agents write the placeholder because AGENTS.md forbids home paths, so a behaviour reviewer that works in a scratch host under /tmp and then cites its worktree commands this way fails its mend and its reask and goes to hand (313 round 3: every reviewer passed). Expected: a leading "cd <path-to-clone> &&", or the worktree's own path, matches the bare command run in the session's own checkout.

Severity: high
Paths: plugins/factory/scripts/evidence.py
Theme: factory

## [2026-12-08-19] [bug] A harness classifier "no verdict" on a cited command counts as a run with no exit and sends the change to hand

The evidence check reads a harness classifier "no verdict" on a cited command (Claude Code's auto mode: "another call in this response was changed after auto mode reviewed it") as a run with no exit, so a transient refusal spends the round's mend, then its reask, and sends the change to hand although the command passed when it ran. Seen in a host on a builder's long test command sent alongside other calls. Expected: a run the classifier refused is transient and doesn't count, so the latest run with an exit counts; or the builder and behaviour prompts tell the agent to run each command it will cite alone in its own response.

Severity: high
Paths: plugins/factory/scripts/evidence.py, plugins/factory/agents/builder.md, plugins/factory/agents/reviewer-behaviour.md
Theme: factory
Origin: host

## [2026-12-08-20] [idea] Test that gate --land refuses an unvouched landing gate record

No test drives `gate --land` into a landing gate record it didn't write (`factory.py`'s `_unvouched_refusal()` on `land_gate_path`); only the verdict's stop on one is pinned. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: tests

## [2026-12-08-21] [idea] Windows scans cover Popen calls too

`test_windows.py`'s encoding and `shell=` scans read `subprocess.run` calls alone, never `Popen`; both `Popen` calls keep the rules today, but a new one wouldn't be checked. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: tests

## [2026-12-08-22] [idea] Weigh a git memo for each landing step

The steps a train takes (`land`, `gate --land`, `land-verdicts`, `land --close`) still ask git the same questions within one call; 310's spec ruled a memo per step out of its scope ("no step of the landing opens one"). Weigh it, with 2026-12-08-23's fix first. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: gate

## [2026-12-08-23] [nit] landing.py's git writes bypass _git_call(), so they never empty an open memo

The commit, `rebase --onto`, `reset --keep` and `rebase --continue` in `landing.py` run git directly; while only a plain reading and `load_config()` open a memo nothing reads stale, but a memo per landing step would. Call `factory._git_forget()` beside each, or route them through `_git_call()`.
Theme: factory
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 310-gate-faster (correctness)

## [2026-12-08-24] [nit] A host's cases scope that times out is killed at sh only

On a timeout `_host_scope()` kills only the `sh -c` process; a child the scope started can outlive it, and on Windows `communicate()` waits for it, so the 60 s limit may not hold. Start it in its own process group or session and kill the group.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-25] [bug] The land skill's fullest question says "its build check" where the script says "its slow gate"

Found by the review of 313-host-skill-cases. plugins/factory/skills/land/SKILL.md:142's template is out of date with `land_question()` (also missing its failed/skipped cases clause); the skill asks the printed question, so nothing is asked wrong.

Severity: low
Paths: plugins/factory/skills/land/SKILL.md
Theme: docs

## [2026-12-08-26] [idea] Run a host's cases scope and runner from the base branch's own tree

A host's `[cases]` `scope` and `run` run from the change's own checkout, so code they reach indirectly (a module, a map, a Makefile target, a symlink) is the change's and can still decide its own scope or verdict; 313 guards only a file the command names. Running both from the base branch's own tree (a detached worktree of the merge base), with the change's checkout as an argument, closes it, and removes the unprompted change-written code spec 313 accepted. See .sdlc/work/313-host-skill-cases/findings.md F10 and F16 in 313's commit.
Theme: cases

## [2026-12-08-27] [nit] _scope_runner_edited()'s docstring still describes the scope guard alone

Since 313 F9 `_run_host_cases()` calls it for `run` too, and `_run_host_cases()`'s docstring doesn't list that skip.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 313-host-skill-cases (context)

## [2026-12-08-28] [nit] REFERENCE's run bullet doesn't say a runner's imported code can still decide its verdict

The guard's limit and the `[review] sensitive` advice are stated for `scope` only; a module the `run` script imports can still print its own pass.
Theme: cases
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-29] [nit] The host run's skip reasons put the runner's last line, uncut and unquoted, into the question

`_run_host_cases()`'s "printed no Skill evals note (exit N): <last>" and "exited N: <last>" should cut and quote it as `_host_scope()` does since 313 F12.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-30] [nit] The cases runner guard compares only the resolved path, so a changed symlink gets through

`_scope_runner_edited()` resolves each word and compares the target: a changed symlink to a file outside the checkout or an ignored one passes, and a word is resolved from the checkout's top whatever `cd` came first. Also test the unresolved path; 2026-12-08-26 would close it with the rest.
Theme: cases
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 313-host-skill-cases (contract)

## [2026-12-08-31] [idea] A retried land-fix commit still adds the Fixed while landing paragraph

Left undone by 311-kept-change-back-to-factory, carried forward when it landed: If `_say_fixed()` fails, or the process dies, after `_amend_record()` has amended the fix in, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the `Fixed while landing` paragraph is never added (the code and test reviewers' nit, round 1).
See .sdlc/work/311-kept-change-back-to-factory/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-33] [bug] An upgraded factory run's card says next: /sdlc:spec while the factory drafts the spec

Found by the review of 319-designing-card-spec-step.
pre-existing: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it

Severity: low
Paths: scripts/board.py

## [2026-12-08-34] [nit] D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't.

Raised by the docs review of 319-designing-card-spec-step, round 2: scripts/board.py:659: D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't. The docstring names a first draft and a revision as running, but doesn't say that a recheck reads `waiting on you: spec draft` while it runs. One sentence there would make D1's assumption true.

Theme: docs
Paths: scripts/board.py
Cost: S
Value: med
Raised by: 319-designing-card-spec-step (context)
