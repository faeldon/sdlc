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

## [2026-11-18-99] [idea] Clear the eval workspaces left in /tmp by earlier case runs

Left undone by 156-cases-that-tell, carried forward when it landed: 26 `e-*` workspaces from earlier case runs sit in `/private/tmp` (made before runs removed their own); a one-off `run-cases --prune` or a line in CONTRIBUTING could clear them, behind the same `_workspace_of()` guard
See .sdlc/work/156-cases-that-tell/notes.md in its commit.
Raised 2026-11-18.
Theme: tests

## [2026-11-20-11] [idea] Show a spec step and its elapsed time on a Designing card

Left undone by 195-designing-while-specified, carried forward when it landed: The board's step track (`_progress()`) shows nothing for a first spec draft, which records no `runs/step.md`; a card under Designing could show a `spec` step with its elapsed time.
See .sdlc/work/195-designing-while-specified/notes.md in its commit.
Raised 2026-11-20.
Theme: board

## [2026-11-20-37] [idea] See whether fewer changes at once shortens lead time

A factory change's lead time (median 166 minutes, n=33) is a quarter queued (0.25) and a fifth
waiting at ready (0.22), against 0.21 in agents. A median of 3.5 changes ran at once (most 6), and
the 32 that ran beside three or more others took a median 68.5 minutes elapsed, against 20 for the
4 that ran alone. Four is anecdote. Try one wave built with at most three changes open, and compare
its queued and ready-wait shares with this window's. Raised by the retrospective of 2026-11-20.
Theme: autonomy
Priority: low

## [2026-11-20-50] [idea] The train's reading runs about 1,500 git calls for a driven train of three (723 `rev-parse`, 418 `show`), which is most of each train test's time and of a real landing's bookkeeping.

Left undone by 200-tests-pruned-again, carried forward when it landed: The train's reading runs about 1,500 git calls for a driven train of three (723 `rev-parse`, 418 `show`), which is most of each train test's time and of a real landing's bookkeeping. Caching what doesn't change within one reading would speed both.
See .sdlc/work/200-tests-pruned-again/notes.md in its commit.
Raised 2026-11-20.
Theme: landing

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

## [2026-11-22-39] [idea] A change the landing review kept goes back to the factory, not to ship by hand

A change the landing review kept is pointed back to the factory, not to ship by hand: its ejection reason (landing.py:3220) and the land skill's resume and report steps say "rerun /sdlc-factory:land NNN and answer yes, with a fix", offering the kept CHANGE lines from verified.md as the fix's words; "ship it by hand" stays only for what the factory can't land (excluded, a second conflict, an unvouched record). Seen on 233: a two-sentence docs gap was sent to ship by hand.
Theme: factory
Raised 2026-11-22.

## [2026-11-22-44] [idea] Review the six commands no record has used in three windows

`sdlc.py groups`, `lookup` and `next-entry`, and `factory.py stage`, `start` and `write-spec`, have been on the retirement list for three windows running. Several may run only from skills outside a change's sessions, which `surface` can't see. So check each against the skills and code that call it, and retire or fold in only those nothing needs. Leave `resolve` and `fresh`, which run only on a conflict.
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

## [2026-12-07-34] [idea] Drop control characters from a park's NOTE lines on read

Left undone by 299-module-tidy-up, carried forward when it landed: A park's `- NOTE:` lines keep their control characters in both readers; nothing in core shows them today, but whatever does later should drop them as `read_park()` now does for the resource and holder.
See .sdlc/work/299-module-tidy-up/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-07-35] [bug] landing.py's docstring misses two places the factory runs a host command

Found by the review of 299-module-tidy-up.
pre-existing: [contract] plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too

Severity: low
Paths: plugins/factory/scripts/landing.py

## [2026-12-07-36] [bug] The factory README leaves shots out of where host commands run

Found by the review of 299-module-tidy-up.
pre-existing: [context] plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only.

Severity: low
Paths: plugins/factory/README.md

## [2026-12-07-37] [bug] REFERENCE.md's list of the factory's host commands is incomplete

Found by the review of 299-module-tidy-up.
pre-existing: [context] docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it.

Severity: low
Paths: docs/REFERENCE.md

## [2026-12-07-38] [nit] the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

Raised by the code review of 299-module-tidy-up, round 1: .sdlc/config.toml:60: the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

Theme: docs
Paths: .sdlc/config.toml
Cost: S
Value: med
Raised by: 299-module-tidy-up (correctness)

## [2026-12-08-1] [idea] AGENTS.md's list of state files `verdicts` reads leaves out runs/unrecorded

Left undone by 298-landing-hardening, carried forward when it landed: pre-existing: [context] AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change.
See .sdlc/work/298-landing-hardening/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-2] [nit] no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

Raised by the test review of 298-landing-hardening, round 2: tests/test_evidence_record.py:446: no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

Theme: tests
Paths: tests/test_evidence_record.py
Cost: S
Value: med
Raised by: 298-landing-hardening (correctness)

## [2026-12-08-3] [idea] Name the factory's landing in the checks.md template note

Left undone by 304-docs-followups, carried forward when it landed: `plugins/factory/agents/builder.md` still quotes `templates/checks.md`'s note, which says `/sdlc:ship` reruns the checks; a factory change's checks are rerun by `/sdlc-factory:land`'s `factory.py accept`. The note is the template's own text, so a rewording belongs in the template (and the builder's copy beside it), not here.
See .sdlc/work/304-docs-followups/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-6] [idea] A host declares its own skills' cases for ship and the landing

Today the skills' cases exist only in the plugin's own repo. A host with skills of its own
can't have `run-cases`, ship or the factory's landing run them. A host can declare them in a
`[cases]` table in `.sdlc/config.toml`:
- `scope`: a command, offline and free, `{base}` filled in, printing JSON
  `{skills, cases: [{name, suite, allowance}], cap_usd}`.
- `run`: a command, `{base}` and `{out}` filled in, writing into run-cases' own folder. Its
  last printed line, `Skill evals: ran, X of N; failed: …; environment: …`, is the note
  findings.md takes. It exits 1 on a failed or inconclusive case, and 2 on a reused `--out`.
`_cases_report()` reads the table, `run-cases` calls `run`, and `sdlc.py config` stops warning
about an unknown `[cases]` section. The key names are the host's proposal, waiting on sdlc.
Theme: tests
Origin: host
Raised 2026-12-08.

## [2026-12-08-4] [idea] Mark only the leading part of a path that reaches the checkout through a symlink

Left undone by 305-evidence-leftovers, carried forward when it landed: behaviour: plugins/factory/scripts/factory.py:4383: `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout. When the checkout is reached through a symlink and the file is itself a link out of it (as `.venv/bin/python` usually is), the path is left unmarked. Citing `<path-to-clone>/venv-python -V` after running `<link>/repo/venv-python -V` is refused with "the session never ran it", while the same citation after the direct run is accepted. Outcome 2 says the checkout is marked whether it is reached directly or through a symlink. Mark only the leading part of the path that resolves to the main checkout and keep the rest as written, in this and the copy in `scripts/factory_records.py:1410`, and test a linked path to an in-checkout symlink that points outside.
See .sdlc/work/305-evidence-leftovers/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-5] [bug] Ship's factory brief says agents' evidence holds output and exits, which it doesn't

Found by the review of 305-evidence-leftovers.
pre-existing: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

Severity: low
Paths: skills/ship/factory.md

## [2026-12-08-7] [idea] Make the POSIX unlock in closing.py and board.py a real LOCK_UN

Left undone by 309-gate-slot-queue, carried forward when it landed: `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving a flock to the descriptor's close. That is right for every caller today, since each closes at once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next time `closing.py` is touched for a reason of its own.
See .sdlc/work/309-gate-slot-queue/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-8] [idea] Test the gate queue's SLOT_GRACE retry in both slot functions

Left undone by 309-gate-slot-queue, carried forward when it landed: test: tests/test_gate_queue.py: the rework's `SLOT_GRACE` wait, which keeps R12 when the gate ahead has taken its slot but not yet removed its ticket, has no test that reliably fails without it (in `gate_slot()` or `_hand_slot()`). The only test naming it pins the two constants, and `test_an_uncontested_gate_starts_as_before` leaves both slots free, so it never reaches the grace. Add one for each function: `jobs=2`, one slot lock held by the test, a live ticket ahead that a thread drops shortly after the waiter's ticket appears, and `SLOT_GRACE` monkeypatched large so load can't outrun it. Assert `waited == 0.0` and nothing on stderr.
See .sdlc/work/309-gate-slot-queue/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-9] [nit] under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free.

Raised by the code review of 309-gate-slot-queue, round 1: plugins/factory/scripts/factory.py:4846: under memory pressure only the head reads memory, so the gates behind it expire as `SlotWaitExpired` and report busy slots while a slot was free. The README says a build round's gate parks on `memory`.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: M
Value: med
Raised by: 309-gate-slot-queue (correctness)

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
