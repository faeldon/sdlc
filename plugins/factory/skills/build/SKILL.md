---
name: build
description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder implements it in its own session in the change's worktree, reviewers check it in rounds at a depth its diff's risk sets, an arbiter weighs what they ask for, the builder reworks what it keeps, and the approver writes READY or ESCALATE — every agent in the background, so the supervisor stays free for the next change; each ends uncommitted at stage test, ready for the person to land with /sdlc-factory:land. Given one or more register ids instead of a change, it also opens those seeds as one change behind the same one question, as /sdlc:intent <id> <id> does (ideas, bugs and a theme's nits alike), drafting the intent (and a Tier 2's spec) privately first, so nothing is created, filed or committed before the yes. Use from the main checkout (or the change's worktree) once its intent is written, once per change. Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc:spec), and never to merge or push.
argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word] [--without-spike — a seed group built without the spike its notes ask for]"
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
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rerun *)'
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

Stages 2 to 4 of the change loop, run by the factory's agents. One approval starts a change; after
that it runs without the person until it reaches a decision of theirs, runs out of rounds, or hits a
problem. A `plan.md` is the builder's choice, and approving this run accepts it unseen.

**This session is the supervisor.** It is the person's own session, usually a long-running one in
the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
reviews or edits code: every agent runs as a session of its own in the change's worktree, started
by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
folder. So the supervisor never waits on an agent: it replies in the turn the person asked
(`070: spec-writer started`), takes their next request, and picks each change up again when its
agent's command exits. Every message and question names the change it is about.

**It ends before anything is committed.** Each change stays uncommitted in its worktree at
`stage: test`, and the person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
(an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or
ships anything. No agent commits, pushes or merges, and a change stops if its
`HEAD` moves.

**This skill's side files.** What only some runs need lives in files beside this one,
`${CLAUDE_PLUGIN_ROOT}/skills/build/<file>`, each named below with the condition that reads it. When
a condition holds, `Read` that file whole before the step it names: what it says is part of this
skill, as binding as what is written here. A file read before a context summary is read again when
its condition holds after the summary.

**What the person said about the queue is in the repo, not this session's memory.** After a
context summary, and before a step on a change or seed, read the open lines with `instruct --list`,
and act on what they say: a hold through `hold`, never through the ledger itself.

**When the person gives words for a change at `stage: build` that answer no question asked, answers
a finding, asks to stop a change's running agent, or says something about the queue (an instruction,
its rank, name or check, or that it is done),** read `words.md`: it says how each is recorded.

**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
summary the factory's hook prints it. Give the update it describes after every turn that did work.

**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the
change after its yes.

## Step 0 — The change and the run (mechanical, no confirmation needed)

**With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask`,
`stopped` or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step
0 to Step 3.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
```

Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
The two print the run's shape: `.sdlc/factory.toml`'s reviewers and rounds at the full depth
(`factory.reviewers`, `factory.rounds`) and the light one (`factory.light`, with `start`'s
`light.reviewers` this change's own), each role's model (`factory.models`), and the base
branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the
first build, and `verdicts` says which. On a diff that touches `[ui]`'s paths, `ui` and `ux` join;
so does `docs`, which joins on its own, whatever the reviewer lists say, when the diff could make a
doc false.

**If there are refusals, show them and stop.** Show each of `start`'s `warnings`, one line each.
`start` writes only what the change closes, in the records ledger, and a hold's spent yes
(`hold.md`).

**Once `start` gives `patch`** (a change at `stage: test` whose decision stands, or one a train put
back), read `patch-round.md`: it says how the patch round is shown, asked and run.

**What the change waits on.** Show each of `start`'s `waits_on` with its measure, as the question
and preview word it. Only a `depends_on` wait, or a path git couldn't read, holds the change and
puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing unless
chosen: the landing train absorbs it.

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

It is a write before this skill's WAIT, by a named exception to confirm-before-writing, as ship's
`base` is: it moves only the change's own branch, never stashes, merges the base or forces, and
prints the command that undoes it; `sdlc.py base` first pulls the base from the remote's, only
forward (`pull`). A conflict git can't settle is refused, naming its files: the
person resolves it with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before
the run's yes. **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not
`start`'s: it is the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

## Step 1 — Show it

**What the person sees first is the change itself, then the run.** Every time this step shows
the run, open with the change's own words, quoted from its `intent.md`, never summarised or
shortened: its `# ` title, then its `## Problem` and `## Outcome` sections as written, and for a
Tier 1 its `## Approach` too, which is the spec its builder builds to. With a `restart` or
`upgraded`, show the title alone, since the approver's reasons or the spec draft that follow say
what it is for.

**The design notes.** When the change was designed in discussion with the person beyond what its
intent says, `Write` the notes to `start`'s `notes.path` after `fresh` and before the spec-writer
starts, in prose: the decisions and why, the options turned down and why, examples, and the person's
words where they matter, under a heading and `> From a discussion with the person on <today's
date>.`. Show them in the same turn, each part named by its source line. With `notes.exists`, show
the ones there, add what was discussed since after them, never in their place, and correct them only
as the person says. Writing them before this skill's WAIT is a named exception to
confirm-before-writing, as the `decisions.md` revise line is: an ignored file that decides nothing.
A change with nothing discussed has none.

With `spec` true, first draft the spec, in the background:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec
```

Say `NNN-slug: spec-writer started`, and end the turn. When it exits, read its JSON's two files:
`to`, the draft (`runs/spec-draft.md`), and `questions` (`runs/spec-questions.md`, null when it gave
none). Check the draft against `intent.md` before showing it: every `<...>` prompt replaced,
requirements numbered and each checkable, a **Contracts touched** line for each invariant the change
comes near, and no requirement whose only check is one only a person runs (a paid run, a deploy, a
manual pass, "review checks it", or what the process doc's *Checks only a person runs* lists): that
check belongs in **Verification**. If one of those four is missing, send it back once, to the same
spec-writer, and say so if the second draft still lacks it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
```

`spec.md` is not written yet: the draft is only in `runs/`, an uncommitted run record.

Then show, after the change's own words: the spec draft and its questions, when there is one, with
the path and line count of the `notes` its writer was given; and what `fresh` did, its state,
`from` → `head`, its `undo` and any `pull` not `current`, or, when it `held`, that the run resumes `<behind>` (`behind`)
commits behind `<base>`. Then the run, as `start`'s `preview` prints it, and what that leaves out:
its `mode`, and `ui`'s `serve` and `paths` when set. Say that it writes the code and this change's
folder, and commits nothing.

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

`start`'s `details` are the full terms the yes approves, opened or not: the long question up to
its answers. Its fullest form without a spec draft, each clause only where the base branch's
config names it (a `[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot`
and `paths`):

> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
> <rounds> rounds (or <light reviewers> in up to <light rounds>, less the <skippable> reviewer, if
> its builder's first report skips it with a reason, plus one docs-only round when the last keeps
> only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>,
> the ui and ux reviewers, which start <serve>, each left out of a round whose screenshots match the
> base's,
> an arbiter weighs each round's findings, the approver decides,
> its acceptance checks run before stage: test when every command is on the read-only list, at most
> <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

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
`hold.first` true (a `depends_on:` wait, or a path git couldn't read), `hold.answer` (`yes, build
once 288 and 290 land`) is first, `yes` second. With it false, overlaps alone, both are offered as
printed, `yes` first, labelled ` (Recommended)` (`hold.recommended`), which is no part of the
answer; the question says which overlap is in the same code, and the hold waits on those alone.
That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
`hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
typed in Other. `hold.answer` is a yes option and carries the same preview as `yes`. A seed's `hold_only` question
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

Reviewers are the base branch's `.sdlc/factory.toml`'s, rounds this checkout's; after an edit
run `start` again.

## Step 3 — Run it

**Before the run's first step**, in this order: after a yes that named Fable, record it as
`rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
change as `seed.md` says. With a `restart`, `rerun.md` says what runs in place of `write-spec` and
`stage`; after the yes on a rerun whose `start` gave `reask` or `stopped`, or a `parked` with
`expired` true, `rerun.md` or `park.md` says what runs before step 2.

With a spec draft, copy it into `spec.md` and advance the change:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
```

A refusal stops the change, reported. Then strike the open questions the spec resolved in
`intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft, run only the last
`stage`.

Run every `agent`, `gate` and `precheck` call below with `run_in_background`; when it exits, read
its JSON and take the next step for that change. A `note` in it is said to the person once, and
stops nothing. A `problem` or a refusal is a stop, reported for that change alone.

**After a context summary, and before answering "what's next",** read the sweep: a summary may
have lost an exit, whose step nothing else takes.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
```

For each change listed `stalled: true`, read `verdicts` (step 2) and take the step it names; leave
the rest. Tell the person any `disagree` line and its change; take no step.

1. **Build.**

   ```bash
   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task build
   ```

   **After every builder report,** from this step or a later one, snapshot what its build left,
   `<N>` being that report's round, so the next round's reviewers read what the rework changed:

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

   **Findings.** A finding stops nothing and asks nothing. Tell the person each of the reading's
   `findings` the first time a reading lists it, naming the change, who raised it and its words,
   without stopping the run or asking a question. When the person answers one, `words.md` says how
   it is recorded.

   - **`build`**: the round has no builder report yet, a restart's or an upgrade's included: go back
     to step 1.
   - **`gate`**: the base branch's `commands.round_check` (`commands.round_remote` first), else
     its `commands.check`, runs on the build. Start no reviewer until `verdicts` says `review`.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>
     ```

   - **`parked`**: the change is parked: start no agent and run no gate; `park.md` says the rest.
   - **`fix`**: a red gate or off-list checks; the builder is sent its record or the off-list checks.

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
     version of something kept outside the repo they approved (never one you offer or guess). Then
     the builder carries on with it:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
     ```

     Never answer a decision yourself, and never tick one the person didn't answer.

     **When the person's answer to a `decide` question needs clarifying, or is or starts with
     `upgrade to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or
     `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
     `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
     recorded and what runs.

   - **`direct`**: the builder has a direction or an answer of the person's it hasn't followed:
     never ask the person that one again.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task direct
     ```

   - **`move`**, on the person's answer: `answers.md` says what runs.
   - **`amend`**, on the person's answer: `answers.md` says what runs.
   - **`rewrite`**, on the person's answer: `answers.md` says what runs.
   - **`upgrade`**, on the person's answer: `answers.md` says what runs.
   - **`spec`**: an upgraded change owes its spec: `answers.md` says what runs.
   - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
     and take no next step for the change until each has replied, in
     `reviews/round-<round>/<role>.md`:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task review --role <role>
     ```

   - **`arbitrate`**: `sdlc-factory:arbiter` weighs each change the reviewers asked for, into the
     round's `verified.md`. Never patch its reply.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task arbitrate
     ```

   - **`rework`**: the builder is told to `Address every KEPT line` of `verified.md`.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task rework
     ```

   - **`approve`**: first carry what's unresolved into `notes.md`, for the landing to dispose of,
     then run the approver, whose reply is `decision.md`. With `exhausted` true, only an ESCALATE
     with a `## Reconsider the approach` section passes the next call. The person's steps the
     builder named (`person`) stop nothing: the landing shows them.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py carry <NNN> && \
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task approve
     ```

   - **`precheck`**: clear the change's acceptance checks, as the yes said, then ask the script
     again (step 2). A check that failed, timed out or was held stops nothing: the landing runs it.

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck <NNN>
     ```

     Never run `factory.py accept` here: it is the landing's, and no rule of this skill grants it.
   - **`handback`**: hand it back, then ask the script again (step 2):

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
     ```

   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
   - **`stop`**: report its `problems` for the change, with the way on that `runs/stopped.md` words,
     and leave it at `stage: build`; the other changes run on. Whatever stopped it, never patch a
     verdict in, and never reset a commit. **A stop whose
     `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
     names: a report whose session ran nothing or whose evidence record is missing, a reviewer's
     verdict lines that disagree, or another reply not in its shape. The agent is asked for the reply again:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
     ```

     Never write the evidence or the verdict yourself, and never move a verdict to the first line:
     a second mend in a round is refused. A stop whose `way` is `reask` needs a paid session, which
     only a rerun's yes approves (`rerun.md`). This run never does: report it and leave it.

     Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

## Step 4 — Report it ready to land

Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
then what the person needs to land it:

- the decision's first reason, the depth and rounds it took, and its acceptance checks as
  `precheck` left them;
- the decisions they made during the run, and the defaults still assumed, by id, with what the build
  rests on (one marked `→ superseded by D<m>` is no assumption), which `/sdlc-factory:decide <NNN>`
  asks one at a time; the ones the approver settled apart, as its calls, never the person's;
- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
  `stage <NNN> test`'s `cost`, API-equivalent, not a bill, and `landing`, as facts (others ready
  or nearly, shared paths, gate time, load, queue): waiting is the person's call.

Say plainly that nothing is committed, and end with the next step: `/sdlc-factory:land <NNN>`, from
the main checkout, an ESCALATE included; `/sdlc:ship <NNN>`, from the change's worktree, only for a
change land refuses. Then go on with the other changes: this stops nothing.

When the person asks what's ready, read it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
```

Show each change in its order, with its decision, its `cost`'s `usd` and the others it `overlaps`,
and how to land them: `/sdlc-factory:land` takes them as one batch in this order, and only one it
refuses is shipped by hand, as above. Never start either yourself.

## Out of scope

- Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
  `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.
- Building, reviewing or editing code in this session: every agent runs in its own.
- Editing a review, verification or decision an agent returned, or writing one when an agent
  didn't.
