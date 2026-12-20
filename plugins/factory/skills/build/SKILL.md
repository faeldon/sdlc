---
name: build
description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it in parallel rounds at a depth its diff's risk sets, an arbiter weighs what they ask for, the builder reworks what it keeps, and the approver writes a READY or ESCALATE decision — every agent in the background, so the supervisor stays free for the next change, and each ends uncommitted at stage test, ready for the person to land with /sdlc-factory:land. Given one or more register ids instead of a change, it also opens those seeds as one change behind the same one question, as /sdlc:intent <id> <id> does (ideas, bugs and a theme's nits alike), drafting the intent (and a Tier 2's spec) privately first, so nothing is created, filed or committed before the yes. Use from the main checkout (or the change's worktree) once its intent is written, with sdlc-factory installed, as many times as there are changes to build. Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc-factory:spec), and never to merge or push.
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

**What the person said about the queue is in the repo, not this session's memory.** After a
context summary, and before a step on a change or seed, read the open lines of the supervisor
ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
the change it reads.

**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build and again after a
context summary, when the factory's hook names it, and give the update it describes after every
turn that did work: where things stand and what's next for the person, led by their ranked
instructions. It says how to read and judge; this skill still says what to run.

**Given register ids rather than a change**, skip Steps 0 and 1: *A seed — opened and built behind
the one question*, after Step 1, says what runs before the question.

## Step 0 — The change and the run (mechanical, no confirmation needed)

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

**Fable, on the person's word alone.** With `--model fable` among the arguments, run `start` with
it, here and in a seed's Step S4 (`start <id> --for build --model fable`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build --model fable
```

`start` then shows the run with its builder on Fable at both depths, at the `[effort] fable` effort,
and gives `fable`: `chosen` true, the `round` its record names, its `roles` and the `preview` its yes
carries. It writes nothing for it: `fable` records it after the yes (Step 3). It refuses, writing
nothing, under autopilot, for a spec, and when the run's next builder session would be resumed
rather than new (a change at `stage: build`, an upgraded run, a reask), since Fable starts only
with a new session: show the refusal and stop. On a `restart`, `start` gives `fable` without the
flag too, with `offered` (false only while the base branch's `[models]` already puts the builder on
Fable), `recommended` and its reasons, `why`, for Step 2's `yes, on Fable`. Never pass the flag
unasked, and never under autopilot.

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
the change at `stage: build`, and starts again from where its files say. `start` also gives
`parked`: the park a host's busy answer left (`runs/parked.md`: its `resource`, `holder`, `retry`
and `deadline`, the deadline cut to the base branch's `[park] deadline`), with `expired`, whether
the deadline has passed; null with none. On a run stopped at `stage: build` whose reading names a
stop with `way` `reask`, it also gives `reask`: its `round` and the `roles` to ask afresh, each one
fresh session, a paid run, which its `question` and `preview` name; no `reask` field otherwise. It
writes only two things: with no refusal, what the change closes, in the records ledger; and on a
change held by an approving hold that no longer starts for a reason other than still waiting, the
hold's `RELEASED:` line, spending its yes (below). Reading a change whose hold only still waits
on its changes writes nothing and spends nothing.

**An escalated change can go back to the factory.** At `stage: test` with a `decision.md` that
opens `DECISION: ESCALATE`, `start` gives a `restart` object instead of a refusal: `archive`, the
name the old decision will be kept under (`decision-<n>.md`, never written over), `round`, the
round the new build will be (the new run's first, so its round limit and the gate's fixes count
from there), `reconsider`, whether the decision has a `## Reconsider the approach` section, and
`reasons`, its text. Nothing is written yet. A test change with no decision, or one that won't
read, is refused. **A change at `stage: test` whose decision stands gets a patch round instead**:
`patch` (*A patch round*, below), for a READY always, and for an ESCALATE whose only open matter is
answers the build doesn't follow yet, nothing still open and no `## Reconsider the approach`; so
too a change at `stage: shipped` a train put back. **A run upgraded to Tier 2 part way**
(see `upgrade` in Step 3) is named by `start`'s `upgraded`, its `round` (P, the upgraded run's
first), the `decision` that upgraded it and the person's `answer`; null otherwise. **If there are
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
line, never a wait. A change no builder has started (Tier 1 at `plan`, Tier 2 at `plan` or
`design`, with no `restart`, `upgraded` or `reask`) that waits on anything also gets `hold`: `on`,
the numbers it waits on; `answer`, the hold's answer, which approves the run (`yes, build once
288 land`, or `yes, draft the spec once 288 land` for a seed held with no spec); `plain`, the hold
that approves nothing and asks again (`hold until 288 land, then ask me`); `typed`, each answer the
four-answer dialog leaves out, `plain` last; `first`; `approves`, `build` or `spec`; and `run`, the
digest of the run the question names. `hold.first` is true
only for a `depends_on:` wait (or a path git couldn't read), and then its `question` and
`preview` put the hold first; with `hold.first` false (overlaps alone, the same code included)
the landing train absorbs the overlap, and the hold is offered typed only. The question says
when an overlap is in the same code, so the person can still type the hold on a real clash. Show
each wait with its measure, as the question and preview word it.

**A hold whose yes approved the run.** On a change held by `hold.answer`, `start` also gives
`released`: `approves`, `on`, `since`, `starts` and `why`; null for a change not held this way, a
plain hold, or one already released. `released.starts` is true only when every change it waited on
has closed and nothing changed since the yes: the record is the script's, unspent, no new
`depends_on:` wait (a new overlap stops nothing: it is shown in the preview as the run starts),
the same run (the base branch's factory config and gate), and the change still before any
builder. **With `released.starts` true, ask no question:** that yes approved this run. Spend it,
then bring the change up to date:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
```

`hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and
refuses, naming why, when anything changed since `start` read it. If either refuses, show the
refusal, naming the change, and stop: the next `/sdlc-factory:build NNN` asks. Otherwise, with
`released.approves` `spec`, run Step 1's spec-writer, and show its draft and ask Step 2's question
as always: nothing builds on a spec the person hasn't read. With `build`, say `NNN-slug: <the
changes> landed; starting the run the hold approved`, show the change and the run as Step 1 does,
and go to Step 3 as after a yes without a spec draft: `stage <NNN> build`, then the run. **With
`released.starts` false and `released.why` saying only `still waits on`,** the hold is only still
waiting: `start` wrote nothing and its yes still stands (no `released.voided`). Ask no question;
report `NNN-slug: still held until <numbers> land, then its run starts`, and wait for them as
after `hold.answer` in Step 3 (`hold <NNN> --wait`). **With `released.starts` false for any other
reason,** show each of `released.why`, naming the change, then go on as below, and ask `start`'s
question. `start` has spent the earlier yes (`released.voided`, its stamp), so say so: this answer
is the one that counts, and a no leaves nothing approved.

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
intent says, `Write` the notes to `start`'s `notes.path` (`.sdlc/reports/notes.md` in the change's
worktree, which `start` made ignore itself) after `fresh` and before the spec-writer starts, in
prose: the decisions and why, the options turned down and why, examples, and the person's words
where they matter. Show them in the same turn, named as the supervisor's reading of the talk, not
the person's words. They are kept, ignored, in the change's worktree for its later spec runs (a
revision, a restart, an upgrade, a released hold), never committed, and close removes them with
the worktree. With `notes.exists`, they are there already: show them, and correct them only as
the person says. Writing them is a named write before this skill's WAIT, by a named exception to
confirm-before-writing, as the `decisions.md` revise line is: an ignored file in the change's own
worktree that decides nothing. A change with nothing discussed has none.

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

With `upgraded`, show first, naming the change: that it was upgraded from Tier 1 to Tier 2 before
round `round` on the person's answer to `decision` (`answer`, word for word), that the draft
specifies the whole change, the build so far included, and that the builder that built it is
resumed for round `round`, rewriting `plan.md` against the spec before it builds.

With a `restart`, show first, naming the change: the decision's first reason, its `## Reconsider
the approach` section word for word (or that it has none), and the decisions still assumed in its
`decisions.md`, with the defaults the approver settled named apart as its calls, never as
assumed (an escalated default is a common reason to escalate, and the person may want to
answer it before the rebuild); then that `decision.md` will be kept as `archive`, and that the
builder starts afresh at round `round`, told the approver's reasons.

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
already written by `upgrade`; `spec.md`, edited by `move` on your answer, when a builder asks to
move a requirement the factory can't check to Verification and you say so;
`runs/stopped.md`, while the
run is stopped, its problems and the way on, for the board and `/sdlc:status`;
`build/round-<N>.files` by `snapshot`; `decisions.md` for the calls the agents raise; `notes.md` for
what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
by `restart`. Say that the run will ask them about any blocking decision, and that every builder
report and behaviour check must end with its `## Evidence` (each command its claims rest on, cited
as it ran it, which the script checks against what the session ran), or the change stops: the
behaviour check runs the spec's end-to-end path, and reads `checks.md`
without running it, which `/sdlc:ship` does under a prompt.

## A seed — opened and built behind the one question

**The argument's shape picks the path.** One or more register ids (`2026-12-04-34`, as
`/sdlc:status` prints them) are a seed group, opened as one change: follow this section instead of
Steps 0 and 1, then Step 2's question, then Step 3 from its seed paragraph. Anything else is a
change, and this section doesn't apply. The first id is the group's lead: its folder,
`.sdlc/reports/seeds/<id>/`, holds the whole group's drafts, which ignores itself, and every
command after `seed` takes the lead alone (`<id>` below). The path makes no worktree, branch,
issue, commit or number before the yes: `open-seed` does all of that after it.
There is no `fresh`: the spec is drafted in the main checkout, on the base branch `new` branches
the change from.

**S1. Prepare it** (mechanical, no confirmation needed):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
```

`seed` writes every entry's text, in the order given, to `<folder>/entry.md` and gives what the
intent is drafted from: `ids` (the group), `entries` (each one's `id`, `kind`, `title`, `closes`
and `origin`), the lead's `kind` and `title`, and the group's `idea` (its ideas and bugs), `fixes`
(its bugs), `nits` (its nits), `closes` (every `Issue:` number), `origin` (`host` when any entry
says `Origin: host`), with `intent_template`, `outcomes` (each open outcome's `id` and `name`, null
with no product doc), `ids_from`, `base`, `depends_on` (the numbers of the open changes that took
the group's `After:` seeds, empty when none) and `warnings` (show each). **If there are refusals,
show them and stop.** It
refuses the whole group, writing nothing, from anywhere but the main checkout on the base branch,
for an id that isn't an open seed (each refusal says why: it waits on `After:` seeds no change has
taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes,
an `Issue:` line that isn't `#N`, an id another seed folder holds (or a lead's folder holding
another group: its `--discard` first), a repo whose `.sdlc/work/` is ignored, and a batch: those go
through `/sdlc:intent <id>` and its `yes, for the factory`.

**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
`<folder>/entry.md` and the code it names, the process doc's tier table (`/sdlc:intent`'s Step 2:
propose the tier, and say why in a sentence), and, with `outcomes`, the product doc, to propose
`serves:` as its Step 1 does, `- **Moves O<n>:**` lines included. For a group, one Problem covers
every entry, as `/sdlc:intent <id> <id>` drafts one. Beyond the group's nits, take in only those
`seed`'s `offered_nits` names, the open nits on the entries' paths: for a Tier 1, those of cost
`S` or of the change's own theme whose path the change will edit, on the Approach's `Nits taken
in:` line; for a Tier 2, none, since the spec-writer is offered them from the intent. `start`
names each one taken beyond the group in its question. `Write` it to
`<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter with
`id: NNN`, `slug:`, `tier:`, `stage: plan`, `depends_on:` (`seed`'s `depends_on`, as given,
`[<n>, <m>]`, left empty for none: never work the numbers out yourself), `serves:` (only with a
product doc), `origin:` (`seed`'s), `idea:` (`seed`'s `idea`, bare for one, `[<a>, <b>]` for
several, left empty for none), and `closes:` and `fixes:` from `seed`'s fields when they have any;
then `# NNN — <title>`, `## Problem`, `## Outcome`, `## Adds or removes` (what it adds, and
whether removing something underneath would do instead), and for a Tier 1 `## Approach`, every
section filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
one, and a Tier 2's Problem names each nit id, so the spec-writer puts them on its Requirements'
`Nits taken in:` line: `start` refuses drafts that drop one. Keep `NNN` as it is: the number
exists only once `new` claims it.

**The design notes.** When the seed was designed in discussion with the person beyond what its
register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose: the decisions
and why, the options turned down and why, examples (a rendered output, a sample), and the
person's words where they matter. The intent holds the conclusions; the notes hold the reasoning
and the examples the spec-writer would otherwise never see, and it reads them, told so by its
prompt. A seed with nothing discussed has none. They are never committed: `open-seed` moves them
to the change's worktree's ignored `.sdlc/reports/notes.md`, never into its folder, where its later
spec runs read them.

**S3. For a Tier 2, draft the spec**, in the background, and end the turn
(`<id>: spec-writer started`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <id> --task spec
```

It writes the spec template's scaffold to `<folder>/spec.md` and runs the spec-writer in the main
checkout, told the change isn't opened yet; its reply goes to `<folder>/runs/`, as Step 1 says of
a change's. When it exits, check the draft as Step 1 does, with `--recheck` once.

**A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
held at `stage: plan`, and the spec is drafted when the hold is released, on that day's base, so
it never goes stale behind the wait. A nit needs the spec's `Nits taken in:` line, so a group with
one runs S3 as usual.

**S4. Ask for the run:**

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
```

`start` gives what it gives for a change (the run's reviewers, rounds, light depth, `models_at` for
the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed` (the lead), `ids`, `tier`, `slug`
and `spec` (true for a Tier 2), `question`, `details`, `typed` and `preview` in the seed's form (naming every id, and
the repo's setup command when it has one, which the yes then runs), `hold_only` (true for a
Tier 2 asked with no spec draft, whose question offers the hold alone), and refusals (no draft, a
Tier 2 with no spec draft and no `depends_on:` wait, or with a nit in its group, a nit of the
group missing from the drafts' `Nits taken in:` line, a `depends_on:` that leaves out a number
`seed` gave, no base): show them and stop. Its one write is `<folder>/shown`, the hashes of the
drafts it showed with the ids, the setup command and the design notes: `open-seed` refuses when any
changed after it.
Then show, naming the seeds:
the draft intent, its `serves:` and `origin:` lines each with where it came from in a comment,
as `/sdlc:intent`'s Step 3 shows them (`serves: [O3]  # proposed from <id>: O3 (Few stops)`,
`origin: self  # proposed from <id>` or `# inferred`); with `start`'s `notes.exists`, the design
notes shown whole, beside the draft intent, named as the supervisor's reading of the talk and not
the person's words (the preview names them in one line, `notes.path` and `notes.lines`); for a
Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
change. Say that the only spend so
far is the spec-writer's run (with `hold_only`, there has been no spend: no spec-writer ran, and
the spec is drafted once the hold is released), and that nothing exists yet but the seed folder.
Then ask Step 2's question.

**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
and for a Tier 2 with a spec draft also send the spec-writer the change, as a revision, with the
words `the intent was edited: <their words>` (one more run, which the question says again); then
run S4 again. `edit the intent` may correct the notes too: rewrite `<folder>/notes.md` as the
person says, and when the notes changed, the revision's words say so (`the intent was edited:
<their words>; the design notes were corrected: <what changed>`). With `hold_only` there is no spec draft to revise: rewrite the intent and run S4
again, and no spec-writer runs.
`revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`. `change the
tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to Tier 1
leaves the spec draft unused; then S4 again. `draft the spec now` (offered when `hold_only`):
run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft
`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes
before the yes, all in the seed folder, each deciding nothing. **A no** (a dismissed dialog, a typed no, or `no` on a
Tier 1) removes the seed folder and nothing else; the seed stays in the register:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
```

## A patch round — what a built change doesn't follow yet

A change at `stage: test` keeps its decision when an answer changes after its last build round, a
landing review keeps a change, or the person wants a small change made: the landing never edits
code, so `start` gives `patch` and its patch round builds them on the change's branch, the decision
and the stage left as they are. `patch` names `round` (k), `answers` (each id, its source, question
and the answer the build doesn't follow), `kept` (a landing review's or an earlier patch review's
lines), `carried` (a fix a landing from before the patch round asked for, its id and words),
`words_required` (nothing to build: the yes needs the person's words), `review` (whether a review
is due on a sensitive path, and the base branch's `[patch] review_lines`) and `running` (a round
already open, which the yes goes on with). `fresh` holds it, as a run stopped part way. `--model
fable` on it is refused: its builder is resumed.

Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

> `Yes opens patch round <k> on NNN-<slug>: the builder, resumed, builds the answers D4, D6, left
> uncommitted with the decision and stage as they stand.`
> `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details / no)`

Its details:

> `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
> branch's round check (<command>) gates it (up to 2 fixes), reviewed only past <lines> lines or on
> a sensitive path, the decision and the stage stand, all left uncommitted?`

With `words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes builds
nothing. After a
yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
`<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
words never go on the command line, only their id. Then open the round (skip this on `running`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
```

It writes `build/patch-<k>.ask.md`, vouched (each answer, kept line and direction, the worktree's
tree as the round opens and its untracked paths), and nothing else. It refuses, writing nothing,
in an agent's session, under autopilot, while a round runs, and wherever `start` gave no `patch`:
show the refusal and stop. Then take the round's steps, each named by its reading:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
```

Its `next` is one step, its `why` and `problems` the script's words:

- `build`: the builder, resumed on the answers, kept lines and direction,
  `agent <NNN> --task patch`, in the background. Its report is `build/patch-<k>.md`, with a
  `- BUILT: D<n>: …` line for each answer it built and its `## Evidence`; an answer it doesn't say
  `BUILT` for stays one the build doesn't follow.
- `gate`: `gate <NNN> --patch`, the base branch's `[commands] round_check` (else `check`), told the
  paths that differ from the round's opening tree, recorded in `build/patch-<k>.gate.md`.
- `fix`: the builder, resumed on its red gate, `agent <NNN> --task patch-fix`; at most two fixes,
  and a third red gate stops the round.
- `review`: each role in `missing`, the run's full depth, all together in the background,
  `agent <NNN> --task patch-review --role <role>`, each reading the round's diff alone. A review is
  due only on a `[review] sensitive` path or past `review_lines` lines added and removed (0:
  always). No arbiter runs: a `CHANGES` stops the round, and the next patch round is offered them
  as kept lines.
- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
- `done` or `stop`: record its end, then report it (Step 4):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
```

`done` writes `build/patch-<k>.done.md`, saying whether it was reviewed, and its snapshot; `stop`
writes `build/patch-<k>.stop.md` with its why. Neither starts an approver or touches
`decision.md`, `spec.md` or the stage. Report `NNN-slug: patch round <k> done, ready to land` or
the stop's why and `/sdlc-factory:build NNN` as the way on; a round no review read stays an
`unreviewed` signal at the landing, and a change a train put back takes the round's paths into its
landing commit when it lands again. Autopilot never opens or steps a patch round.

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
answers*, above.

**`show the details`**, chosen or typed (in Other or in the text fallback), prints `start`'s
`details` whole, exactly as printed, then asks the same dialog again from the same `start`
output, never running `start` again. It writes nothing and approves nothing. An answer in `typed`
(the answers past the dialog's four, a hold's typed answers among them), typed, is taken as that
answer.

On a spec draft, a no leaves the change a Tier 2 at `stage: plan`, which `sdlc.py vet` reads as
sound; the person comes back to it with `/sdlc-factory:build`, `/sdlc-factory:spec` or
`/sdlc:spec`.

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
Step 3's hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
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

**After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
after `open-seed`, with the change's number:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
```

It appends `FABLE: <round>` to the change's `runs/fable.md`, vouched, the round `start` showed, and
writes nothing else; from then on, each new builder session of that run starts on Fable, and a
resumed one keeps the model it started with. It refuses, writing nothing, in an agent's session,
under autopilot, and wherever `start --model fable` refuses: show the refusal and stop. A plain
`yes` runs no `fable`, and the run's builder stays on its configured model.

**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold
the change, and start no agent yet. For a seed, run `open-seed` first, as below. With a spec draft,
run `write-spec` and `stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed
asked with `hold_only`, run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the
change stays a Tier 2 at `stage: plan`, and its spec is drafted once the hold is released. Then,
on `hold.answer`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
```

or, on `hold.plain`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
```

`--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
`depends_on:` and writes `runs/held.md`; with `--approves`, it also records what the yes approved
and the run's digest, vouched by the records ledger. It starts nothing. It refuses, writing
nothing, for an id that no longer waits (a change closed since `start` asked), or a run that
changed since it was shown: show the refusal, and run `start` again for the question as it now
stands.

After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
board name `/sdlc-factory:build NNN`, which asks again, once they have. That ends the run for
this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
starts`, and that it starts by itself only while this session stays open; if it ends first, they
run `/sdlc-factory:build NNN` once those have landed, which starts the approved run and asks no
question. Then wait for them, with `run_in_background` and `timeout: 7200000` (a background
command is otherwise stopped after ten minutes):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
```

It reads what the hold waits on every half minute and writes nothing. It returns once none is
open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
waiting, and prints `start`'s `released`. When it exits, read that `released` first. When its
`why` still says `still waits on`, and names nothing else, the hold is only still waiting: run
`hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
run Step 0 again for this change: its `released` says whether the run starts with no question,
or shows why it stops and asks. If this session ends first, nothing waits: the landing that
closes the last of them reports the release, and `/sdlc:status` and the board name
`/sdlc-factory:build NNN`, which starts the approved run with no question.

**For a seed, first open the change** the yes approved:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
```

The repo's setup command it may run can take minutes, so run it with `run_in_background` and read
its JSON when it exits, before carrying on.

It refuses, running nothing, when a draft, the group or the setup command changed after `start`
showed it, or one of the group is no longer open: show the refusal and stop. Otherwise it runs
`sdlc.py new` (the worktree, the branch and, with GitHub numbering, the issue), then the repo's
`commands.worktree_setup` when the question named it, once, from the main checkout, as
`/sdlc:intent`'s Step 5 does; writes the approved intent as the change's `intent.md` with its
number and the group on its `idea:`, `fixes:` and `closes:` lines, moves a Tier 2's spec draft
into the change's `runs/` with the scaffold's frontmatter, and the spec-writer's run records and
`decisions.md` with it, records its `closes:`, syncs the issue and removes the seed folder. It
gives `change`, its `worktree`, `head`, the `issue` it opened and `setup` (its `command`, `exit`
and `output`'s tail, or `skipped` on a rerun after it ran) with `setup_ok`: show the setup's
result, and a failed one with its exit and output, then carry on, as intent does; a failed `sync`
is reported, not a stop either. A stop part way is finished by running
it again, which never runs `new` twice. From here the change is `<NNN>`, `change`'s number: carry on
below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
`decisions.md` now.

With a spec draft, copy it into `spec.md` and advance the change:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
```

`write-spec` copies `runs/spec-draft.md` exactly as shown, byte for byte, and refuses, writing
nothing, with no draft, off a Tier 2 at `stage: plan`, or once `spec.md` is no longer its scaffold;
a refusal stops the change, reported. On an upgraded run whose `verdicts` said `written` true (a
rerun after the spec was copied), run only the moves still owed: no `write-spec`, `stage design`
only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the
spec resolved in `intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft,
run only the last `stage`. With a `restart`, run `restart` in place of both: it writes
`build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,
in that order, and a rerun finishes one cut short. When the yes came with words, first write them
at the end of `decisions.md` (`Write` it with a `# Decisions` heading first when it doesn't exist)
as `- [x] R<n> (person, restart): <their words, as they gave them>`, `<n>` one past the highest
`R` there, and pass `--words R<n>`; without words, leave `--words` out. The words never go on the
command line, only their id.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
```

Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
`parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
the build is gated again rather than stopped again on the old deadline:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
```

It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved
asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
background, all together, then go to step 2 once each has exited:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
```

Each is a fresh session of that role, told its own task for the round and what the script found
in its last reply, and its reply is written over the old one. It refuses, running nothing, a role
`verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
stands. Never run a reask `start` didn't show. Every `factory.py agent` call below runs with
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
   nothing. Tell the person each id the first time a reading lists it, naming the change, who
   raised it and its words, without stopping the run or asking a question. When the person answers
   one while the change is at `stage: build`, `Write` their words, as they gave them, to
   `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

   ```bash
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
   ```

   It ticks the finding with their words, and refuses any line that isn't an open finding. Show
   the person the `words` it reports it wrote, exactly. An answer that needs a sentence of context
   to stand alone gets a clarified text, offered, asked and recorded as *A clarified text* under
   *Words for a running change* says: the dialog's options preview the ticked line and its
   `  - CLARIFIED FROM: <their words>` line, last in the finding's indented lines, and on the
   clarified option `Write` the approved text to `runs/tell.md` and their words to
   `runs/tell-from.md`, then run `tell <NNN> --to <D> --clarified`. A
   finding still open at `stage: test` is offered by `/sdlc-factory:decide` to a person who wants
   to answer it first, and otherwise listed at the landing, whose yes records it seen. It never
   holds the change in Needs you.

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

     A gate the host answered busy (the base branch's `[park] exit`), or that waited longer than
     its bound for a slot, prints `verdict` `BUSY` and records no attempt: it parks the change
     instead, and the next `verdicts` names `parked`. An `agent` that prints `parked` (exit 0)
     started no session: memory pressure from outside the factory held it, and it parked the
     change the same way. It is no failure and no reply: go back to step 2.
   - **`parked`**: the host's check said a resource it needs is held, or an agent step met
     memory held outside the factory (`parked`: the `resource`, its `holder`, the next `retry`
     and the `deadline`, which the host's answer never moves). Start no agent and run no gate:
     wait for the retry, with `run_in_background`, then go back to step 2.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait
     ```

     It returns at the retry, at the deadline, or as soon as the park is gone, writing nothing.
     Past the deadline, `verdicts` names a `stop` whose `way` is `parked`.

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

     **A typed answer that needs clarifying.** When the person types an answer that leans on what
     the builder can't see (as *A clarified text* under *Words for a running change* says), offer
     a clarified text in a second `AskUserQuestion` dialog of the same shape: **record the
     clarified text**, its `preview` the ticked line with ` → decided: <the clarified text>` and
     `  - CLARIFIED FROM: <their words>` last in the line's indented run, after any `OPTION`,
     `WHY`, `REASON` or `RISK` line; **record my own words**, its `preview` the ticked line alone.
     A typed correction is shown again first, and a dismissed or empty answer records nothing. On
     the clarified option, `Edit` the line that way. Never clarify an answer the script matches by
     its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, an option
     chosen); for `add a requirement:` keep those exact leading words, and clarify only the
     requirement after them.

     **An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
     `handback` or `done`), write no answer into `decisions.md` and run no `decided` for a line the
     person answers then: a build made after the approver's decision would be handed back with no
     gate or reviewer on it, so `decided` refuses once `decision.md` is in, and an answer already
     written stays in `decisions.md` unbuilt. Tell the person that `/sdlc-factory:decide <NNN>`
     records and asks that line after handback, and that an ESCALATE goes back to build instead,
     with `/sdlc-factory:build <NNN>`.

     **An answer that upgrades the change.** When the person chooses, or types, that a Tier 1
     change should become Tier 2 (an agent offers it as `upgrade to Tier 2`), write their answer
     starting with exactly those words, `→ decided: upgrade to Tier 2: <their words, if any>`, and
     run no `decided` for it, nor for any other line answered in the same dialog: the next
     `verdicts` names `upgrade`, and the builder resumed after the spec is told every decided line.
     Only the person's answer upgrades a change, never an agent's question or your reading of it.

     **An answer that moves a requirement.** When the person chooses, or types, that a Tier 2
     requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
     to Verification`), write their answer starting with exactly those words, `→ decided: move
     R<n> to Verification: <their words, if any>`, and run no `decided` yet: the next `verdicts`
     names `move`. Only the person's answer moves a requirement, never an agent's question or your
     reading of it, and you never edit `spec.md` yourself.

     **An answer that adds a requirement.** When the person chooses, or types, that a Tier 2 spec
     gains a requirement (a builder offers it as `add a requirement: <the requirement>`, for a
     direction no numbered requirement covers), write their answer starting with exactly those
     words, `→ decided: add a requirement: <the requirement, in their words or the option's>`, and
     run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
     requirement, never an agent's question or your reading of it.

   - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s
     `R` ids), or raised again a line the person already answered (its `D` ids, `again`): never
     ask the person that one again. The builder is resumed, told the words or the answer, and
     its report goes where a `decided` one's goes; snapshot that round after it, and the script
     gates it again before any reviewer reads it. A review or an arbitration in flight finishes
     first, and the next rework carries the words.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task direct
     ```

   - **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
     spec's Verification. The script makes one fixed edit to `spec.md`: the requirement's text
     becomes `Moved to Verification by D<k>`, its number kept, and its words go to the end of
     `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
     builder carries on with the answer. A refusal from either is a stop for the change, reported.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
     ```

   - **`amend`**: the person's answer to `amending`'s `decision` adds a requirement to the spec.
     The script makes one fixed edit to `spec.md`: one line after the last item of
     `## Requirements`, `R<k>. <the words> (added by D<n>)`, `<k>` the next number. It commits
     nothing, and a rerun finds the requirement there and adds nothing. Then the builder carries on
     with the answer, and the next review checks the new requirement with the rest. A refusal from
     either is a stop for the change, reported.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
     ```

   - **`upgrade`**: the person's answer to `upgrading` makes this Tier 1 change a Tier 2. The script
     writes `build/round-<P>.upgraded.md`, `P` the upgraded run's first round, then runs `sdlc`'s
     own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
     `plan.md` where they are missing, keeping a `plan.md` the builder wrote. It commits nothing,
     and a rerun finishes one cut short. A refusal is a stop for the change, reported. It happens
     once: there is no second upgrade, and no downgrade.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py upgrade <NNN>
     ```

   - **`spec`**: an upgraded change owes its spec before round `round` builds. Go back to Step 1:
     `start` reports `upgraded`, and the spec-writer drafts it, told the upgrade, the person's
     answer and that the build so far is in the worktree; then ask Step 2's question, `start`'s
     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the
     moves still owed when `written` is true. Nothing builds on the spec before that yes. Then come
     back here: `verdicts` names `build` at round `round`.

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
     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`; otherwise it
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
     Step 3). This run never does: report it and leave it. Once that is used too, the `way` is
     `hand`: only `/sdlc:ship NNN` moves it. With a role still to mend beside one already
     mended, the way is `mend`, naming only the role still to mend.

     **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the
     resource and its holder, and leave it. The person frees the resource and reruns
     `/sdlc-factory:build NNN`, which clears the expired park after its yes.

     The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
     in its shape, `reask` when that mend is used, `hand` when the reask is too, `parked` for a
     park past its deadline, `rerun` otherwise) with its
     sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
     report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

### Words for a running change

When the person gives words for a change at `stage: build` that answer no question you asked
them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
have the script write them into its ledger:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
```

It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
words file. It records the write as the person's, so an agent session running meanwhile is never
stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
for, the `words` the script reports it wrote, exactly, and that they reach its builder at its next builder step (a rework, a fix, an answer, a mend,
or the `direct` step `verdicts` then names). When their words don't name the change and more than
one is building, ask which first. Never put the words on a command line, never record words they
neither gave nor approved as shown, and never add your own reading of them unasked. The builder
raises a direction that contradicts a numbered requirement as a blocking decision, and at Tier 2
one that asks for what no requirement covers as a blocking decision offering `add a requirement:
…`; each comes to the person as any `decide` does. A refusal from `tell` is reported, and nothing
is written. At `stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's
`yes, <words>`.

**A clarified text.** The builder reads a direction with none of your context. When the person's
words lean on what it can't see (a rendering shown in chat, an earlier `R<n>` they change without
naming it, a "this" or "the tighter version" nothing in `decisions.md` points to), offer a
clarified text in their place; otherwise record their words as given. The clarified text stands
alone: it names the `R<n>` or requirement it replaces or builds on, and says what a rendering it
refers to looks like. Ask in an `AskUserQuestion` dialog whose options record either text, each
with the exact lines it records as its `preview`:

- **record the clarified text**: `- [x] R<n> (person, direction): <the clarified text>`, then
  `  - CLARIFIED FROM: <their words>` under it;
- **record my own words**: the plain line.

A typed answer is a correction: show the corrected text in a new dialog of the same shape, and
record nothing until a record option is chosen. A dismissed or empty answer records nothing; say
so. On the clarified option, `Write` the approved text to `runs/tell.md` and their words, as they
gave them, on one line, to `.sdlc/work/NNN-slug/runs/tell-from.md`, then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction --clarified
```

It writes both lines in one write, recorded as the person's, removes both files, and reports
`words` and `clarified_from`: say both back, exactly. It refuses a `runs/tell-from.md` that is
missing, empty, over one line or the same as the clarified text, and a plain `tell` while
`runs/tell-from.md` still holds words: write it empty, or rerun with `--clarified` and both files
fresh.

### Words about the queue

When the person tells you something about the queue rather than one running change (*hold 431
until we've read 430's design*, *land 430 alone first*, *refactor the deploy handling*), it is an
instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives this
session's context. Record it only on the person's words or on a text they approved as shown,
never on a reading of yours they didn't approve. Record the mechanism first where one
carries its effect: a hold through `hold` (the hold path above), a direction through `tell`, a
seed's wait as an `After:` line through the register's skills. Then `Write` their words, as they
gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
how-to-check words from what the repo already has (a command, a file, a count `status` gives),
show them to the person beside their words, and `Write` them, as shown, to
`.sdlc/reports/instruction-check.md` there; with none, write no file. Draft a short name too, one
line that says what it is for (*Build the newer milestones*), show it beside the words with the
check, and `Write` it, as shown, to `.sdlc/reports/instruction-name.md` there: the board and the
update show it in place of the words, which are kept as given. Then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --rank <n> --names <ids>
```

When their words lean on what a later session can't see (as *A clarified text* under *Words for
a running change* says), you may offer a clarified text instead. Show the clarified text, their
words and the how-to-check words in one `AskUserQuestion` dialog, its options recording the
clarified text or their own words, each previewing the line it records; a typed correction is
shown again, and a dismissed or empty answer records nothing. On the clarified option, `Write` the
clarified text to `.sdlc/reports/instruction.md`, their words, as they gave them, to
`.sdlc/reports/instruction-from.md`, and the how-to-check words to their file, then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --clarified --rank <n> --names <ids>
```

The line's `words` is the clarified text, and its `clarified_from` their words. It refuses a
from-file that is missing, empty or the same as the clarified text, and a plain `instruct` while
the from-file still holds words.

`--rank` is the rank the person gave it, 1 at the top, which makes it a focus item; leave it out
for a standing instruction, applied as written. `--names` is the change numbers and seed ids it
names, comma-separated, left out when it names none: `start` shows a line beside each change or
seed it names. It appends a line with the next `S<n>` and removes the files it read. Say back the
`id`, `name`, `words`, `rank`, `check` and `clarified_from` it reports, exactly. Never put the words
on a command line, never record words they neither gave nor approved as shown, and never edit the
ledger. A refusal is reported, and nothing is written.
When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words through
the check file, or a new name through the name file (a line written with none, too, once they
have seen the name you drafted), leaving `--rank` out when the rank stays:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
```

When the person says a line is done (you may propose it, never decide it):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
```

Read the open lines, ranked first, with:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
```

A `stale` line, written before ranks, names a `lands:` change that was dropped: ask the person
whether to close it.

## Step 4 — Report it ready to land

Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
and report: the depth it ran at and why, the rounds it took, each round's gate attempts and their
verdicts (or that no gate is configured), each round's verdicts by reviewer and
how many changes the arbiter kept and dropped, the decision and its first reason, its acceptance
checks as `precheck` left them (passed, failed, or held and why, or that it has none), the decisions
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
