# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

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

A change at `stage: shipped` that a train put back shows not even the next-step text, which only `stage: test` gets, so its patch round leaves no sign on its card at all (seen on 495's patch round 2). The P rows also show a change collecting patch rounds, a hint that a rebuild may suit it better.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.

Left undone by 484-landing-reuses-a-green-build-gate, carried forward when it landed: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Folding them into one would keep their rules in step.
See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-39] [nit] Lead `instruct --hook`'s open lines with the instruction's name

Left undone by 494-instruction-names-and-panel, filed as a nit when it landed: `instruct --hook` (after a context summary) still prints each open line's words, not its name. The intent didn't name the hook, so it was left as it is; leading its lines with the name would match `status`.
See .sdlc/work/494-instruction-names-and-panel/notes.md in its commit.

Theme: instructions
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 494-instruction-names-and-panel

## [2026-12-20-42] [nit] Narrow `tell`'s next-id clash check to the start of a line

Left undone by 497-clarified-directions, filed as a nit when it landed: `cmd_tell()`'s clash check (`re.search(rf"\b{ident_r} \(", was)`) searches the whole ledger, so words that name the next id followed by ` (` (for example "R6 (the dashes)") make the next `tell --to direction` refuse. This was already true of a direction's own text. A `CLARIFIED FROM:` line holding the person's loose words makes it a little likelier. A narrower check would match only the start of a line. Left alone: it is outside this change's requirements.
See .sdlc/work/497-clarified-directions/notes.md in its commit.

Theme: factory
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 497-clarified-directions

## [2026-12-20-43] [idea] A seed's preview names the docs-only round its question names

Left undone by 502-tests-that-can-fail, carried forward when it landed: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names (210's question and preview agree). A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-44] [nit] drive_train's reask branch is never exercised and writes unrecorded

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/train_driver.py`: `drive_train`'s `reask=` parameter is never passed, and its default reask branch, reachable only with no `mend`, writes a reply without `_recorded()`.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/train_driver.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-45] [nit] pin the driver's steps to branches, not a hand list

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_train.py`'s `TRAIN_STEPS <= DRIVER_STEPS` compares two lists kept by hand: a step added to both with no branch in the driver passes.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py, tests/train_driver.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-46] [idea] Test that the docs reviewer's session prompt gets docs_prompt's text

Left undone by 502-tests-that-can-fail, carried forward when it landed: `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`).
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-47] [nit] test_start_routes_a_seed_to_its_form checks only the seed branch

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form` checks only the seed branch of `cli_start`.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_factory_seed.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-48] [nit] the unlisted half of the docs-round omission test can't fail

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_factory_depth.py`: the "unlisted" half of `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` asserts a question that can't name a docs round with no sensitive list.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_factory_depth.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-49] [nit] unit tests for repeat_runs, rework_chains, bullet_leads, prompt_keys

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_indicators.py`: `repeat_runs`, `rework_chains`, `bullet_leads` and `prompt_keys` have no unit test of their own.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_indicators.py
Cost: M
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-50] [idea] Rewrite the board's page-text tests that pass when the behaviour breaks

Left undone by 502-tests-that-can-fail, carried forward when it landed: The ~38 board page-text tests the audit named as a softer pattern, left out by the intent.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-40] [nit] Reword test docstrings that call a moved name "core's copy"

Left undone by 495-one-record-reader, filed as a nit when it landed: Some test docstrings still describe a moved name as "core's copy" of the factory's (for example in `tests/test_board.py` and `tests/test_gate_queue.py`'s module docstring). The tests are right; only their prose is stale. A sweep of those docstrings is its own small change.
See .sdlc/work/495-one-record-reader/notes.md in its commit.

Theme: docs
Paths: tests/test_board.py, tests/test_gate_queue.py, tests/test_modules.py
Cost: S
Value: low
Raised by: 495-one-record-reader

## [2026-12-20-41] [idea] Merge the `KEPT_APART` record-reader pairs, one change per pair

Left undone by 495-one-record-reader, carried forward when it landed: The nine `KEPT_APART` pairs are candidates to merge, each a change of its own, since merging one changes a reader's fields (spec Boundaries: asks first).
See .sdlc/work/495-one-record-reader/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-21-1] [bug] Status offers the nits an open change already takes

`status`'s Next up lists cost-S nits by theme under Ready to build, each with a `/sdlc:intent pay down the [<theme>] nits` command, even when an open change already takes those nits on its `Nits taken in:` line or a held `Retire` line. `next_up()` builds `taken_ids` (the nits `_nit_claims()` finds, and those a seed draft holds) and applies it to the theme groups and the `startable` count, but the `nits` rule summarises every open cost-S nit without it. So a second change can be opened for nits already being paid down. It should leave a taken nit out of the `nits` rule, as it leaves out an idea an open change builds, and count it with the seeds being built.

To see it: with 504 (`Nits taken in: 2026-12-20-39, 2026-12-20-42`) and 505 (the five [tests] nits) open, `sdlc.py status` still prints `[instructions] 1 open`, `[factory] 1 open` and `[tests] 4 open` under Ready to build. `sdlc.py nits --touching plugins/factory/scripts/factory.py` names 504 as `taken_by` for both of the first two.

Severity: low
Paths: scripts/sdlc.py
Theme: status

## [2026-12-21-2] [idea] Rewrite the supervisor's order of picks, and make orienting.md cheaper to load

`plugins/factory/prompts/orienting.md`'s order of picks is a flat list of seven that ends at
releases, ranks a finding (which stops nothing) first, never names a question the supervisor has
drafted and that waits on the person's yes, has no pick that starts work when no instruction is
ranked, and never grooms the register or settles a retrospective. Rewrite it in four groups, in
this order. To unblock: (1) the pipeline is broken (a red base branch, a `vet --strict` problem, a
deploy that stopped, a refused push); (2) a running change waits on the person (a blocking
decision, a stop the supervisor can't mend, or a drafted spec or build question awaiting its yes).
To finish: (3) land what is ready, now or with others, the defaults, findings, person's steps and
cases folded into the landing's one question; (4) a step only the person can run after a landing.
To start: (5) a high bug; (6) the ranked instructions, highest first, outside work the person named
included; (7) other bugs, then keeping the lanes full with the next ready seed or theme when fewer
changes build than the machine has room for. For upkeep: (8) landed work not on the remote, or a
release that is due; (9) a retrospective that is due, or milestones with nothing left in their
groups; (10) grooming the register (themes, retirements with reasons, `Priority:` lines the work
has overtaken, nits whose code has moved), only proposed, each edit through the person's yes in
`/sdlc:idea` or `/sdlc:bug`. Ranked instructions order the items within every rank and never lift
one into a higher rank; a standing instruction may change a pick at any rank; before the person
leaves, whatever would need them in the next hours goes first, in one dialog where it can; findings
and version notes are said once and are never a pick.

Make it cheaper to load as well: the factory's compact hook (`instruct --hook`) prints the file's
text itself rather than naming it for the supervisor to read, which saves a turn and puts it at the
start of the new prefix; and the file is trimmed of what repeats the build skill's *Words about the
queue* (*Recording instructions*, most of *How to check*) and of its long example update.
Theme: factory
Raised 2026-12-21.

## [2026-12-21-3] [idea] Split sdlc-factory:build and land into their core loop and side files

Every `/sdlc-factory:build` puts its whole `SKILL.md` into the supervisor's context, about 22.6k
tokens, and every `/sdlc-factory:land` about 9.7k, though most of each is branches a given run
never takes: the seed path (~2.2k), the patch round (~1.2k), holds and their release, restarts,
upgrades, Fable, reasks and parks (~4k), the answers that upgrade, move, amend or clarify (~1k),
*Words for a running change* and *Words about the queue* (~1.8k); in land, *Resuming* (~0.9k) and
the cases' run (~0.4k). Keep the core loop in `SKILL.md` (build: ~10-11k; land: ~6.5k) and move
each branch to a side file the skill names with the plain condition that reads it ("a change at
`stage: test` with a `patch`: read `patch.md`"), as `tests/test_skills.py` already allows. In a
session of about six builds and two landings, the skill text held in context drops from ~155k to
~80k tokens, so the supervisor's session summarizes about half as often and each later turn reads
~75k fewer cached tokens. The risk is a branch rule missed because its file wasn't read, so each
pointer states its condition exactly; the seed path is read often here (three of a session's five
builds), which keeps a seed's saving nearer ~8k. Measured by the retrospective's `prose` figures.
Theme: factory
Raised 2026-12-21.

## [2026-12-21-4] [bug] The approver escalates on a finding ledger line as if it were a blocking decision

A builder's or reviewer's `- FINDING:` line stops nothing: `ask` labels it `kind: finding`, and
the landing question lists it under Findings to read, its yes recording it as seen. But
`plugins/factory/agents/approver.md` names only two kinds of ledger line, a blocking decision
("still unticked" escalates) and an open default, so an approver can read an open finding line as
an unticked blocking decision and escalate on it alone. Seen on 2026-12-21: 505's approver
escalated only because of D1, a builder's finding, saying "The line is unticked and carries no
`default` marker, so I treat it as blocking". 505 then sat under Needs you until the person
answered `seen` in `/sdlc-factory:decide`, while 504's finding D3, in the same train, went
through the landing question as it should. It should be: an open finding line is never a reason
to escalate and never a look; the landing shows it and its yes records it seen. Possibly also a
script check in `verdicts` or `decisions` that refuses or mends an ESCALATE whose only reason is
an open finding line.

Severity: low
Paths: plugins/factory/agents/approver.md
Theme: factory
