---
name: build
description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it in parallel rounds at a depth its diff's risk sets, an arbiter weighs what they ask for, the builder reworks what it keeps, and the approver writes a READY or ESCALATE decision — every agent in the background, so the supervisor stays free for the next change, and each ends uncommitted at stage test, ready for the person to land with /sdlc-factory:land. Given one or more register ids instead of a change, it also opens those seeds as one change behind the same one question, as /sdlc:intent <id> <id> does (ideas, bugs and a theme's nits alike), drafting the intent (and a Tier 2's spec) privately first, so nothing is created, filed or committed before the yes. Use from the main checkout (or the change's worktree) once its intent is written, with sdlc-factory installed, as many times as there are changes to build. Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc:spec), and never to merge or push.
argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"
allowed-tools:
  - Read
  - Write
  - Edit
  - AskUserQuestion
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py carry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py upgrade *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'
  - 'Bash(git diff *)'
disable-model-invocation: true
---

# Factory build — the supervisor runs a change's agents

Stages 2 to 4 of the change loop, handed to the factory's agents: the spec-writer drafts a Tier 2's
spec, the builder plans and implements, the script runs the repo's gate on each build before any
reviewer sees it, specialist reviewers check the work in rounds, an arbiter
weighs each change they ask for against the code, the builder reworks what it keeps, and the
approver recommends. One approval starts it; after that it runs without the person until it
reaches a decision, runs out of rounds, or hits a problem.

**This session is the supervisor.** It is the person's own session, usually a long-running one in
the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
reviews or edits code: every agent runs as a session of its own in the change's worktree, started
by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
folder. So the supervisor never waits on an agent. It replies to the person in the turn they
asked (`070: spec-writer started`), takes their next request, a second change included, and picks
each change up again when its agent's command exits. Every message and every question it puts to
the person names the change it is about.

**It ends before anything is committed.** Each change stays uncommitted in its worktree at
`stage: test`, with every review and the decision in its folder, and the supervisor says it is
ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
(an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or
ships anything. No agent commits, pushes or merges, and a change stops if its
`HEAD` moves.

**Decisions that are the person's go through the supervisor.** When an agent reaches a call that
is the person's (a trade-off the spec leaves open, a policy, scope), it raises a `- DECISION:`
line instead of guessing, and `factory.py decisions` gathers every one into the change's ledger,
`.sdlc/work/NNN-slug/decisions.md`. A **blocking** one pauses that change alone: the supervisor
asks the person, writes the answer into the ledger, and the builder carries on with it. A
**default** one lets the run go on with the agent's stated default, recorded as assumed, with
the alternatives the agent weighed under its line. The approver weighs each open default: one the
spec, the code or a round settles it marks `SETTLED`, and `decisions` ticks it `→ settled by the
approver:`, its call and never the person's word; one the person can weigh from the landing's
question it carries there (`- CONFIRM:`), left open for the landing's yes to confirm, so a READY
needn't stop for it, unless the change touches a sensitive path or closes an issue; one it can't,
it escalates, and with it the change. The landing's question shows them all, and
`/sdlc-factory:decide NNN` walks the person through what is left, one at a time.

**Under the factory, the plan is accepted by approving this run.** The builder writes `plan.md` and
builds on it without a person reading it first, which plan mode would otherwise require; it may
start read-only `Explore` and `Plan` sub-agents of its own to read the code while it plans. That
is the trade this layer makes, and the reviewers check the build against the plan as well as the
spec.

**This skill's side files.** What only some runs need lives in files beside this one,
`${CLAUDE_PLUGIN_ROOT}/skills/build/<file>`, each named below with the condition that reads it. When
a condition holds, `Read` that file whole before the step it names: what it says is part of this
skill, as binding as what is written here. A file read before a context summary is read again when
its condition holds after the summary.

**What the person said about the queue is in the repo, not this session's memory.** After a
context summary, and before a step on a change or seed, read the open lines of the supervisor
ledger (*Words about the queue*, in `words.md`) with `instruct --list`, and act on what they say:
a hold through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines
naming the change it reads.

**When the person gives words for a change at `stage: build` that answer no question asked, answers
a finding, or says something about the queue (an instruction, its rank, name or check, or that it is
done),** read `words.md`: it says how each is recorded.

**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
summary the factory's hook prints it, so no `Read` is needed then. Give the update it describes
after every turn that did work: where things stand and what's next for the person, led by their
ranked instructions. It says how to read and judge; this skill still says what to run.

**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the
change after its yes.

## Step 0 — The change and the run (mechanical, no confirmation needed)

**With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask`
or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step
3.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
```

Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
`config` and `start` give the run's shape from `.sdlc/factory.toml`: the full depth's reviewers
(`factory.reviewers`, default code, security, test and behaviour, the one that runs the spec's
end-to-end path) and round limit (`factory.rounds`,
default 3), the light depth's (`factory.light`, default the code reviewer for 2 rounds, with
the behaviour reviewer, and the test reviewer for a Tier 2, each when the full depth runs it,
unless the repo sets `[light] reviewers`, so name `start`'s
`light.reviewers`, which says this change's), the
permission mode the agent sessions run in (`mode`, from the base branch's file, default `auto`),
each role's model at either depth (`models_at`: `factory.models` where the repo sets one, else
opus for the spec-writer, builder, security reviewer and approver, sonnet for the arbiter and
the resolver, and for the other reviewers sonnet at either depth), each role's effort at either
depth (`efforts_at`: the base branch's `[effort]`, by default `high` for the spec-writer, the
security reviewer, the builder of a Tier 2 touching a sensitive path and any session on Fable,
`medium` for the rest), the base
branch's `[ui]` (`ui`: the dev server `serve` starts, the screenshot command `shoot`, the `paths`
that count as UI, and the `fixture` data the server is given a fresh copy of), and `max_runs`, the
most agent runs this can take, counted at the full depth.

**The UI reviewers join on their own.** With `[ui]`'s `serve`, `shoot` and `paths` all set, a round
whose diff touches one of those paths adds the `ui` and `ux` reviewers at either depth, and keeps
them in later rounds; `verdicts` lists them in `missing` like any reviewer. Before each of them
runs, `agent` starts the declared server, screenshots each page at each width under
`.sdlc/reports/shots/`, and stops the server; a shot that fails refuses that review, so neither
ever judges a page it couldn't see. Without `[ui]` they never run. So does `docs`, which joins on
its own whatever the reviewer lists say, in a round whose diff could make a doc false
(`docs_review()`): a doc the base branch's `[docs] context` or `[docs] reviewed` lists, a path one
names, a path under a `CLAUDE.md` or `AGENTS.md`, any path outside `tests/`, or a run that already
ran it.

**The depth is set by the diff, after the first build.** With no `[review] sensitive` list in
the base branch's `.sdlc/config.toml`, every run is full, as it always was. With one, a diff that
touches none of its paths runs light; one that touches any, or that a round already reviewed at
the full depth, runs full, and a run never lightens. `verdicts` reports it each time (`depth`,
`why`, `sensitive`), and the reviewers it calls for follow it.

**The gate is the script's, at either depth.** Before any reviewer reads a build, `factory.py gate`
runs the base branch's `[commands] check` (never the change's own copy of the config) in the
change's worktree, or its `commands.round_check` when it names one, a check of what the round
changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
stops the change. Every heavy step from every worktree, gates and agent sessions (agents'
commands, per command) alike, takes its
weight from the base branch's pool of machine slots (`config` and `start` show it as `machine`,
by default the usable cores), so a step may print that it is waiting for slots; its wait is not
in its time. `verdicts` reports it (`gate`: its command, this round's fails, and the verdict on
the build as it stands; null, with `gate_why`, when the base branch names no check, and then no
build is gated). `start` also gives `head`, the commit
the run starts from, `spec`, true for a Tier 2 at `stage: plan`, whose spec the spec-writer drafts
before the gate, and every refusal: no worktree for the change, or a stage this can't start from
(Tier 2 needs `stage: plan` or `design`; Tier 1, `stage: plan`). A run that stopped part way left
the change at `stage: build`, and starts again from where its files say. It
writes only two things: with no refusal, what the change closes, in the records ledger; and on a
change held by an approving hold that no longer starts for a reason other than still waiting, the
hold's `RELEASED:` line, spending its yes (`hold.md`). Reading a change whose hold only still waits
on its changes writes nothing and spends nothing.

**A change at `stage: test` whose decision stands gets a patch round** rather than a `restart`:
`start` gives `patch`, for a READY always, and for an ESCALATE whose only open matter is
answers the build doesn't follow yet, nothing still open and no `## Reconsider the approach`; so
too a change at `stage: shipped` a train put back. **Once `start` gives `patch`,** read
`patch-round.md`: it says how the patch round is shown, asked and run. **If there are
refusals, show them and stop.** Show each of `start`'s `warnings`, one line each. `start` also
gives `base`, the branch the change lands on, and
`behind`, how many of its commits the change lacks, and `question`, Step 2's question in its
short form, `details`, the full terms its yes approves, `typed`, the answers the dialog leaves
out, and `preview`, the run it approves (the gate, each depth's rounds, every role's model, a `restart`'s
archive or an `upgraded` run's spec), each worded by the script in the form
this run takes (a spec draft, none, a `restart` or `upgraded`), with the base branch's gate, its
`[review] sensitive` list and its `[ui]` already read into it.

**What the change waits on.** `start` also gives `waits_on`: each open change this one should land
after, as `change` and `why`. `why` is `depends_on` for a change its `depends_on:` names that has
no `Close` commit yet, and `edits <paths>` for an open change whose diff touches a path its intent
or spec names. The second kind is the script's proposal, for the person to confirm, and carries
`overlap`: each shared path's measure (its lines changed, and whether the overlap is the same
code, layout only, mentioned only, or names symbols the open change leaves untouched). Each wait
also has `hold`, the script's rule from `waits_on()`'s docstring: true for `depends_on` alone,
or for an `edits` wait on a path git couldn't read. An `edits` wait in the same code (a symbol
the intent or spec names whose lines the open change edits) is measured and shown, and holds
nothing: the landing train absorbs it. A `depends_on:` id that names a dropped change, or no change at all, is a `warnings`
line, never a wait. Show
each wait with its measure, as the question and preview word it.

**Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers
`hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and
what runs on its answer.

**Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
`verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park
is waited on, cleared and reported.

With no refusals, bring the change up to date before any agent reads it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
```

`fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
changed what the change's uncommitted work changes, so the spec-writer drafts and the builder
builds on current code. It is a write before this skill's WAIT, by a named exception to
confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
`fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run
that stopped part way at `stage: build`, one upgraded to Tier 2 at any stage, or a change `start`
gave a `patch`, which moves
nothing, since its rounds were gated and reviewed on
the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
**If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

## Step 1 — Show it

**What the person sees first is the change itself, then the run.** Every time this step shows
the run, open with the change's own words, quoted from its `intent.md`, never summarised or
shortened: its `# ` title, then its `## Problem` and `## Outcome` sections as written, and for a
Tier 1 its `## Approach` too, which is the spec its builder builds to. With a `restart` or
`upgraded`, show the title alone, since the approver's reasons or the spec draft that follow say
what it is for. The machinery comes after it, so a run is approved for its purpose.

**The design notes.** When the change was designed in discussion with the person beyond what its
intent says, `Write` the notes to `start`'s `notes.path` (the worktree's ignored
`.sdlc/reports/notes.md`) after `fresh` and before the spec-writer starts, in prose: the decisions
and why, the options turned down and why, examples, and the person's words where they matter, under
a heading and `> From a discussion with the person on <today's date>.`. Show them in the same turn,
each part named by its source line. They stay in the worktree for its later spec runs (a revision,
a restart, an upgrade, a released hold), never committed, and close removes them with it. With
`notes.exists`, they are there already, perhaps filed with the seeds: show them, add what was
discussed since after them, never in their place, and correct them only as the person says. Writing
them before this skill's WAIT is a named exception to confirm-before-writing, as the
`decisions.md` revise line is: an ignored file that decides nothing. A change with nothing
discussed has none.

With `spec` true, first draft the spec, in the background:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec
```

Say `NNN-slug: spec-writer started`, and end the turn. When it exits, read its JSON: `to`, the
complete draft, `.sdlc/work/NNN-slug/runs/spec-draft.md`; `questions`, the open questions it
resolved and left, `.sdlc/work/NNN-slug/runs/spec-questions.md` (null when it gave none);
`preamble`, anything written before the draft, no part of it; `preview`, the draft's
`## Requirements`, cut to 40 lines, for Step 2's dialog; `notes`, the design notes' path when the
prompt named them, else null: when it is set, show the notes' path and line count beside the
draft at the WAIT. Read both files. Check the draft
against `intent.md` before showing it: every `<...>` prompt replaced, requirements numbered and
each checkable, a **Contracts touched** line for each invariant the change comes near, and no
requirement whose only check is one only a person runs (a paid run, a deploy, a manual pass,
"review checks it", or what the process doc's *Checks only a person runs* lists): that check
belongs in **Verification**. If one of those four is missing, send it back once, to the same
spec-writer, which keeps its draft in context, and say so if the second draft still lacks it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
```

`spec.md` is not written yet: the draft is only in `runs/`, an uncommitted run record.

Then show the person, naming the change, after its intent as above: the spec draft and its
questions, when there is one; the change and its tier; how far it was behind `base` (`behind`) and
what `fresh` did, its state, `from` → `head` and its `undo`, or, when it `held`, that the run
resumes `<behind>` commits behind `<base>`; the gate command the script will run, from the base
branch's `.sdlc/config.toml`, or that there is none; the agents that will run (builder, each
reviewer at each depth, the arbiter, approver) with each one's model from `models_at`; the round
limits; the depth rule above; the permission mode; with `[ui]` set, its `serve` and `paths`, since
the dev server runs unasked once they agree; and `max_runs`, the factory's own runs, the builder's
fixes of a red gate included and its sub-agents not, so the cost is in front of them before they
agree to it. Name the files the run will write, all by `factory.py` in the change's folder: code and
`plan.md` by the builder; `build/round-<N>.md`, `reviews/round-<N>/<role>.md`,
`reviews/round-<N>/verified.md` and `decision.md`, the agents' replies; `build/round-<N>.gate.md`,
each attempt of the gate on that round's build; `runs/<agent>.sessions`, each session's id, for
measuring; `runs/costs.jsonl`, each run's reported cost and tokens; with a spec draft,
`runs/spec-draft.md` and `runs/spec-questions.md`, already written, and `spec.md`, copied from the
draft by `write-spec`; with `upgraded`, `build/round-<P>.upgraded.md`, `spec.md` and `plan.md`,
already written by `upgrade`; `spec.md`, edited by `move`, `amend` or `rewrite` on your answer,
when a builder asks to move a requirement the factory can't check to Verification, to add one, or
to change or drop one, and you say so;
`runs/stopped.md`, while the
run is stopped, its problems and the way on, for the board and `/sdlc:status`;
`build/round-<N>.files` by `snapshot`; `decisions.md` for the calls the agents raise; `notes.md` for
what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
by `restart`. Say that the run will ask them about any blocking decision, and that every builder
report and behaviour check must end with its `## Evidence` (each command its claims rest on, cited
as it ran it, which the script checks against what the session ran), or the change stops: the
behaviour check runs the spec's end-to-end path, and reads `checks.md`
without running it, which `/sdlc:ship` does under a prompt.

## Step 2 — WAIT for explicit approval

Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
form this run takes (a spec draft, none, a `restart`, `upgraded`, a `patch` round), so what the
yes approves is what the run does. It is the short form: one line saying what the yes does, a `⚠ `
line for each fact on this run that needs the person's eye (no gate, a role on Fable, a reask's
paid run, a restart's Fable offer, each wait and overlap, a nit taken in beyond the group, the
setup command a seed's yes runs), an `Also, typed:` line naming the answers in `typed`, then the
ask and the dialog's answers:

> `Yes builds NNN-<slug> in the factory: the builder plans and builds it, reviewers check it, and
> it is left uncommitted for you to land.`
> `⚠ No gate configured: nothing checks a build before its reviewers read it.`
> `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`

`start`'s `details` are the full terms the yes approves, whether or not the person opens them:
the long question, worded by the script as before, up to its answers. Its fullest form without a
spec draft, each clause there only when the base branch's config names what it says (a
`[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot` and `paths`):

> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
> <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only round when the
> last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui
> paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
> approver decides, its acceptance checks run before stage: test when every command is on the
> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
> test?`

With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
requirement` too; with a `restart`, it sends the change back and names the archive and the round.
For a seed group it opens the change first, every id, its tier, what it serves and where it came
from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
`worktree_setup` command that runs on it, and a Tier 2's spec, then names the same run; its
details:

> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving
> <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new
> worktree and branch off <base>, set up by running <command> from the main checkout, write this
> spec (the spec-writer's draft run already spent), and run the factory on it: the builder plans and
> builds it, <the run, as above>`

A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
`no` typed; a Tier 2's `(yes / show the details / edit the intent / revise a requirement)`, its
`change the tier` typed, and its no a dismissed dialog or a typed no. Its answers are *The seed's
answers*, in `seed.md`.

**`show the details`**, chosen or typed (in Other or in the text fallback), prints `start`'s
`details` whole, exactly as printed, then asks the same dialog again from the same `start`
output, never running `start` again. It writes nothing and approves nothing. An answer in `typed`
(the answers past the dialog's four, a hold's typed answers among them), typed, is taken as that
answer.

On a spec draft, a no leaves the change a Tier 2 at `stage: plan`, which `sdlc.py vet` reads as
sound; the person comes back to it with `/sdlc-factory:build` or `/sdlc:spec`.

A typed `yes, <words>` to it is a yes with the person's direction for the builder.

**When a role runs on Fable** (`--model fable`, or the base branch's `[models]`), the question names
each such role and what Fable spends (`, the builder on Fable (Fable draws on your plan's Fable
share, then on usage credits, which a headless session spends without asking)`), and the preview's
`Models` lines say `builder fable high` and add a `Fable:` line. **On a `restart` with
`fable.offered`,** the question offers `yes, on Fable` as well: first, after `Recommended:` and its
reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
`fable.preview`, the run with its builder on Fable, as its preview; `yes` carries `start`'s
`preview`. `yes, on Fable`, chosen or typed, and a typed `yes, on Fable, <words>`, are a yes on
Fable, the words after it the direction: never read `on Fable` as direction words.

**With a `hold`**, the question opens by naming what the change waits on, and that the hold's
answer approves the run to start, with no second question, once they have all closed. With
`hold.first` true, which is
only for a `depends_on:` wait (or a path git couldn't read), its first answer is
`hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
overlaps alone, its answers are the question's as printed, `yes` first: `hold.answer` is no
option, and sits on `hold.typed`; the question says which overlap is in the same code.
That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
`hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
`yes`. A seed's `hold_only` question
has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
`change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
answer in them an option in that order, labelled as written, `header` the skill's name, and
`agent`'s `preview`
then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
(whose own holds the intent and the spec's Requirements), each exactly as printed, as the
`preview` of each yes option. A preview past 40 lines keeps its approving part
and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them
yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed
out or refused is a no. If the tool is unavailable or refused, ask the same text, answers in
parentheses, right after what the preview holds, and stop.

**Do nothing more for this change until the person says yes.** Approval is for this run only.
`revise a requirement` takes their words to the spec-writer, and the question is asked again on its
new draft. Words never go in a command line: write them at the end of the change's `decisions.md`
(`Write` it with a `# Decisions` heading first when it doesn't exist) as a ticked line,
`- [x] R<n> (person, revise): <their words, as they gave them>`, `<n>` one past the highest `R`
there. It is the one write before this WAIT, by a named exception to confirm-before-writing, as
ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
person's words, and decides nothing. Then, in the background:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
```

Changing the reviewers or rounds is an edit to `.sdlc/factory.toml`, and `start` run again for
its new `question`.

## Step 3 — Run it

**Before the run's first step**, in this order: after a yes that named Fable, record it as
`rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
change as `seed.md` says. With a `restart`, `rerun.md` says what runs in place of `write-spec` and
`stage`; after the yes on a rerun whose `start` gave `reask`, or a `parked` with `expired` true,
`rerun.md` or `park.md` says what runs before step 2.

With a spec draft, copy it into `spec.md` and advance the change:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
```

`write-spec` copies `runs/spec-draft.md` exactly as shown, byte for byte, and refuses, writing
nothing, with no draft, off a Tier 2 at `stage: plan`, or once `spec.md` is no longer its scaffold;
a refusal stops the change, reported. Then strike the open questions the
spec resolved in `intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft,
run only the last `stage`.

Every `factory.py agent` call below runs with
`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
the next step for that change. A `note` in it is said to the person once, in its one line, and
stops nothing. A `problem` is a stop, reported for that change alone.

**After a context summary, and before answering "what's next",** read the sweep: an exit you
were woken for may have been summarised away, and nothing else would take its step.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
```

It lists each change at `stage: build` with the step its supervisor owes (`next`), whose step
it is (`owed`), whether an agent, gate, check or precheck is running on it (`live`) and since when
it has been idle (`idle_since`), and writes nothing. For each change it lists `stalled: true`,
read `verdicts` for it (step 2), and take the step `verdicts` names; a change whose step is
running, the person's, or still within its minutes is left as it is.

1. **Build.**

   ```bash
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task build
   ```

   The builder's session is resumed for every later step it takes (a rework, a decision's
   answer, a mend), with its context. **Where every builder report goes** decides what gets
   reviewed, and `factory.py` keeps the rule: `build/round-<R+1>.md`, where `<R>` is the highest
   review round so far, whether the report came from a rework or from the person's answer to a
   decision; only a report from before any review of its round is added to the end of the existing
   file.

   **After every builder report,** snapshot what its build left, `<N>` being that report's
   round, so the next round's reviewers read what the rework changed:

   ```bash
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot <NNN> --round <N>
   ```
2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
   far into the ledger, then read the loop's state.

   ```bash
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions <NNN> && \
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
   ```

   Do what its `next` says, and nothing else; `factory.py agent` refuses a step it doesn't name.
   `--record` keeps `.sdlc/work/NNN-slug/runs/stopped.md` in step with that reading: written on a
   `stop`, removed on any other step. It also writes the step it read, with since when, to
   `.sdlc/work/NNN-slug/runs/step.md`, which the board's step track reads; leave both to it.

   **Findings.** Whatever `next` names, the reading lists `findings`: each open finding line an
   agent raised (`- FINDING:`), as `id`, `source` and `text`. A finding stops nothing and asks
   nothing. Tell the person each id the first time a reading lists it, naming the change, who raised
   it and its words, without stopping the run or asking a question. When the person answers one,
   `words.md` says how it is recorded. A finding still open at `stage: test` is offered by
   `/sdlc-factory:decide` to a person who wants to answer it first, and otherwise listed at the
   landing, whose yes records it seen. It never holds the change in Needs you.

   - **`build`**: no builder report exists yet (a run that stopped before the first), or a
     restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
     builder is resumed, told the decision, its answer and the approved spec, rewrites `plan.md`
     against it first, and reports to `build/round-<P>.md`, gated and reviewed like any round,
     the round limit counted from `P`. At a restart's round the builder is a fresh
     session, told `decision-<n>.md` and its `## Reconsider the approach` section (and the
     person's words, with `--words`), and its report is `build/round-<R>.md`, gated and reviewed
     like any round.
   - **`gate`**: the round's build hasn't been gated as it stands. The script runs the base
     branch's check on it, adding the attempt to `.sdlc/work/NNN-slug/build/round-<round>.gate.md`;
     start no reviewer until `verdicts` says `review`.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>
     ```

     The host's check can take minutes, so run it with `run_in_background`, as every `agent`
     call runs, and read its JSON when it exits; the supervisor never waits on a gate.

     A gate that prints `verdict` `BUSY`, or an `agent` that prints `parked`, parked the
     change: `park.md` says what that means.
   - **`parked`**: the change is parked: start no agent and run no gate; `park.md` says the rest.
   - **`fix`**: the gate is red on the round's build. The builder is told `The gate failed on
     round <round>: read .sdlc/work/NNN-slug/build/round-<round>.gate.md, fix what it shows, then
     report.`, and its report is added to `build/round-<round>.md`, the round being unreviewed;
     snapshot that round again after it, as after every builder report, and the script then says
     `gate` once more.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task fix
     ```

   - **`decide`**: a blocking decision is waiting (`pending`). Ask the person with
     `AskUserQuestion`, one question per pending decision (up to four at once, all of one change:
     never two changes' in one dialog): the change's
     `NNN-slug` first, then the question as the agent put it, the options it gave, its
     recommendation first and marked as such, and who raised it in which round. Record each answer
     by `Edit`ing its line in `decisions.md` from `- [ ] D1 (...)` to `- [x] D1 (...)`, with
     ` → decided: <their answer>` at the end, and ` @ <version>` after it when they gave the
     version of something kept outside the repo they approved, as `/sdlc-factory:decide` records
     one (never one you offer or guess). Then the builder carries on with it, the round's
     reviews alongside for a reviewer's decision, and its report is reviewed like any:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
     ```

     Never answer a decision yourself, and never tick one the person didn't answer.

     **When the person's answer to a `decide` question needs clarifying, or is or starts with
     `upgrade to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or
     `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
     `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
     recorded and what runs.

   - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s
     `R` ids), or raised again a line the person already answered (its `D` ids, `again`): never
     ask the person that one again. The builder is resumed, told the words or the answer, and
     its report goes where a `decided` one's goes; snapshot that round after it, and the script
     gates it again before any reviewer reads it. A review or an arbitration in flight finishes
     first, and the next rework carries the words.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task direct
     ```

   - **`move`**: the person's answer moves a requirement to the spec's Verification: `answers.md`
     says what runs.
   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
   - **`rewrite`**: the person's answer changes or drops a requirement of the spec: `answers.md`
     says what runs.
   - **`upgrade`**: the person's answer makes this Tier 1 change a Tier 2: `answers.md` says what
     runs.
   - **`spec`**: an upgraded change owes its spec before round `round` builds: `answers.md` says
     what runs.

   - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
     each with:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task review --role <role>
     ```

     Its reply goes to `.sdlc/work/NNN-slug/reviews/round-<round>/<role>.md`. From round 2, a
     reviewer that reviewed an earlier round is told what was reworked, what was kept last round,
     and what is settled, never to be raised again. Take no next step for the change until every
     reviewer of the round has replied.
   - **`arbitrate`**: the arbiter weighs every `- CHANGE:` line of the round's `VERDICT: CHANGES`
     reviews, with the round's `untouched`, `repeats` and `settled`, as
     `sdlc-factory:arbiter`, into `.sdlc/work/NNN-slug/reviews/round-<round>/verified.md`. A
     reply that leaves a change unanswered, or answers one twice, is a `stop` on the next call:
     never patch it.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task arbitrate
     ```

   - **`rework`**: the builder is told `Round <round>'s changes are verified in
     .sdlc/work/NNN-slug/reviews/round-<round>/verified.md. Address every KEPT line, then report.`,
     and its report goes to `build/round-<round+1>.md`; the script then says `review` for that
     round.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task rework
     ```

   - **`approve`**: first carry what's unresolved into the notes, so `/sdlc:ship` must give each a
     disposition, then run the approver, whose reply goes to `.sdlc/work/NNN-slug/decision.md`.
     When `exhausted` is true, whether the rounds ran out or the run stopped early on `stuck` or
     `untestable`, the approver is told which, and asked whether the approach should be
     reconsidered; only an ESCALATE with a `## Reconsider the approach` section passes the next
     call. When `verdicts` lists `person`, the person's steps the builder named (`- PERSON:`),
     the approver is told of them, to judge the rest as if each is done at the landing; they stop
     nothing, and the landing shows them to the person. A step the builder marked `- PERSON:
     [before build]`, one the slow gate needs done first, is the exception: `decisions` files it
     as a blocking line, `Before the slow gate: <step>`, with the options `done` and `not
     needed`, so `verdicts` names `decide` and the person answers it now, as any blocking line;
     one they answer `done` or `not needed` leaves `person`.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py carry <NNN> && \
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task approve
     ```

   - **`precheck`**: the decision is in, the change is still at `stage: build`, and it has a
     `checks.md` with no attempt recorded on the build as it stands. Clear its acceptance checks
     before it reaches ready, as the yes said, then ask the script again (step 2):

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck <NNN>
     ```

     Its acceptance checks can take minutes, so run it with `run_in_background`, and read its
     JSON when it exits. It runs them through `sdlc.py accept` only when every command is on the script's
     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`, with `timed_out`
     true when checks only ran out of time, which finds no fault in the build; otherwise it
     runs nothing and records a held attempt with why (`held`). Either way it exits 0, and the
     landing runs any check not passed, as it always has. A refusal (exit 1, `refusals`) is a stop
     for the change, reported; it stays at `stage: build`. Never run `factory.py accept` here: it
     is the landing's, and no rule of this skill grants it.
   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.
     Hand it back, then ask the script again (step 2), which names `done` once the move is made:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
     ```

     A refusal is a stop for the change, reported; it stays at `stage: build`.
   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
   - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
     and the other changes run on. A reviewer reply with no verdict the script reads, a decision
     with none, a third red gate in a round, or `HEAD` moving (an agent committed) is a stop:
     never patch a verdict in, and never reset a commit. **A stop whose
     `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
     names: a missing `## Evidence`, or a cited command the session never ran, ran with no exit
     or, the builder's, ran red (the builder resumed, or a new behaviour check for that round,
     told each command and asked to run what its claims rest on again), a reviewer's verdict lines
     that disagree, none of them first, or no verdict line at all (that reviewer resumed, asked to
     reply again with one `VERDICT:` line first), the approver's decision lines that disagree, or
     none the script reads (`approver`, resumed for one `DECISION:` line first),
     or answers in `verified.md` the script couldn't read (`arbiter`, resumed with what the
     script found). Each reply is written over the old one.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
     ```

     Never write the evidence or the verdict yourself, and never move a verdict to the first line.
     `agent` records each mend in `runs/mended`, and a second mend in a round is refused. A role
     whose mended reply still needs one is a stop whose `way` is `reask`, with the roles in
     `reask`: a rerun's yes asks each afresh, once a round, in a fresh session (a paid run, see
     `rerun.md`). This run never does: report it and leave it. Once that is used too, the `way` is
     `hand`: only `/sdlc:ship NNN` moves it. With a role still to mend beside one already
     mended, the way is `mend`, naming only the role still to mend.

     A stop whose `way` is `parked` is a park past its deadline: `park.md` says how it is
     reported.

     The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
     in its shape, `reask` when that mend is used, `hand` when the reask is too, `parked` for a
     park past its deadline, `rerun` otherwise) with its
     sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
     report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

## Step 4 — Report it ready to land

Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
and report: the depth it ran at and why, the rounds it took, each round's gate attempts and their
verdicts (or that no gate is configured), each round's verdicts by reviewer and
how many changes the arbiter kept and dropped, the decision and its first reason, its acceptance
checks as `precheck` left them (passed, failed, timed out and at what limit, or held and why, or
that it has none), the decisions
the person made during the run and those still assumed (by id, with the default the build rests
on; a line marked `→ superseded by D<m>` is no assumption, shown as one line beside D<m>, the
default that replaced it, never counted as open), the defaults the approver settled, apart from
those still assumed, each with its reason (the approver's calls, never the person's), and with any
still open, that `/sdlc-factory:decide <NNN>` asks them one at a time (on a READY, the defaults the
approver carried to the landing, which the landing's yes confirms as shown, or `decide` takes
first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split
`by_role` and `by_model`, called the API-equivalent cost Claude Code reported (on a subscription,
where the spend went, not a bill), with `unknown` runs said when there are any. Say plainly that
nothing is committed, and end by naming the next step: `/sdlc-factory:land <NNN>`, from the main
checkout, an ESCALATE included, whose signals its one question shows; `/sdlc:ship <NNN>`, from the
change's worktree, only for a change land refuses (an irreversible path with no `- RECOVER:` line
in `decision.md`). Then go on with the other changes: this stops nothing.

When the person asks what's ready, read it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
```

Show each change in its order, a change after what it `depends_on`, with its decision, its
`cost`'s `usd` (the same API-equivalent figure) and the others it `overlaps` (changes touching
the same paths, which ship more easily one after the other), and how to land them:
`/sdlc-factory:land`, from the main checkout, takes them as one batch in
this order; only a change it refuses (its `excluded`, such as an irreversible path with no
`- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
start either yourself.

## Out of scope

- Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
  `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.
- Building, reviewing or editing code in this session: every agent runs in its own.
- Editing a review, verification or decision an agent returned, or writing one when an agent
  didn't.
