# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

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

## [2026-12-20-43] [idea] A seed's preview names the docs-only round its question names

Left undone by 502-tests-that-can-fail, carried forward when it landed: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names (210's question and preview agree). A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-46] [idea] Test that the docs reviewer's session prompt gets docs_prompt's text

Left undone by 502-tests-that-can-fail, carried forward when it landed: `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`).
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-50] [idea] Rewrite the board's page-text tests that pass when the behaviour breaks

Left undone by 502-tests-that-can-fail, carried forward when it landed: The ~38 board page-text tests the audit named as a softer pattern, left out by the intent.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-41] [idea] Merge the `KEPT_APART` record-reader pairs, one change per pair

Left undone by 495-one-record-reader, carried forward when it landed: The nine `KEPT_APART` pairs are candidates to merge, each a change of its own, since merging one changes a reader's fields (spec Boundaries: asks first).
See .sdlc/work/495-one-record-reader/notes.md in its commit.
Raised 2026-12-20.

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

## [2026-12-21-5] [idea] A host's deploy that hands the rest to the person reads as waiting on them, not as stopped with an error

When a host's `[commands] land_deploy` runs the session's own steps and hands the rest to the
person, the host's script exits with a code it reserves for that handover, and may print a JSON
line with the person's command (`"command": "! <runner> deploy -- <NNN>"`). Close's
`_step_deploy()` reads any nonzero exit as stopped, so the board's deploy card shows `deploy ·
stopped` with the task runner's own error line, which reads as a failure: a person took it for a
bug. A host lists its handover exit codes beside `land_deploy` in core config, `[commands]
land_deploy_handover = [77]` (core, since close runs `land_deploy`); a deploy exiting with one shows
as `deploy · waiting on you`, with the person's command when its script printed one, any other
nonzero exit stays stopped, and `sdlc.py deployed <NNN>` clears either. Never reuse `[park] exit`:
a park is a busy resource retried before a deadline, and a handover is the person's next step that
nothing retries, so one shared code would make each look like the other.
Theme: deploy
Origin: host
Raised 2026-12-21.

## [2026-12-21-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding main locally. A team that reviews through pull requests
would want ship to push the branch and open a PR (its body carrying Closes #N), close to wait for
the merge on GitHub and then fast-forward from the remote, and the PR's review to stand alongside
ship's. An opt-in way of landing, not a default.
Theme: landing
Priority: low
Raised 2026-12-21; first filed as 2026-10-24-6.

## [2026-12-21-7] [idea] A Horizon section in the product doc for long-term ideas

Big ideas that won't be built soon (a concept, a roadmap stage) have nowhere to live but the
register, where every entry reads as work pending: status lists it, the retrospective re-ranks
it, and a person who keeps the register near zero feels it as pressure it hasn't earned. Give
the product doc a `## Horizon` section after `## Bets`, in `defaults/PRODUCT.md` with its own
prompt: the long-term ideas, each a short paragraph, with no ids, priorities or themes. The
plugin never counts it, and status and the register never show it. The retrospective reads it
with the rest of the product doc and may propose a milestone or a seed for an idea's first
buildable piece, but never edits it, as with the users, problem and bets. Setup drafts none.
REFERENCE.md's *The product doc* says what it is for. This repo's own PRODUCT.md takes the
first entry: autopilot levels 2 to 4 (releases, retrospectives, direction), the concept retired
from the register as 2026-11-21-33.
Theme: retro
Raised 2026-12-21.

## [2026-12-21-8] [idea] Autopilot takes unranked seeds the person scoped in, under a provisional ranking they approve

Autopilot only builds seeds someone has ranked (high priority, a bug, a milestone, a series,
nits), so an unranked idea is never a candidate, even when the person names it in the run's seeds.
On 2026-12-21 that made a run scoped to nine named seeds find no candidates. Let the run's scope
bring a seed in whatever its rank: the seeds the person names, or those the supervisor judged in
scope from the person's instruction in their conversation. The ranking stays a requirement: for
each seed taken in that no one has ranked, the supervisor proposes a provisional ranking, its
order and a priority with a line on why, from its understanding of the instruction. Autopilot's
one question shows that ranking, and the person changes any of it before the yes. Only once they
approve does the run build, in the approved order. The ranking is the run's own, never written to
the register as the person's Priority: lines.
Theme: factory
Raised 2026-12-21.
