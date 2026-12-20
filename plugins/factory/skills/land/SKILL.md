---
name: land
description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits filed as [nit] entries, its assumed decisions confirmed and How to recover in its commit, as ship does, then committed, stacked in order on the base branch (a conflict resolved by one landing agent and reviewed again), gated once at the tip (a red tip bisected and the change at fault left out), the slow gate run there when a change calls for it, its acceptance checks run again as stacked (the approver judges an acceptance check changed since the yes, which runs unattended only when it passes the read-only list and the approver finds it harmless), and closed in order, archived and pushed as git.push says — through sdlc's own ship and close, behind one approval for the whole batch, which passes itself when no change in it carries a risk signal. Use from the main checkout once the supervisor says changes are ready; after the one yes the train runs unattended in the background (factory.py train --run), stopping only where the person is needed, and a rerun resumes it past that stop. Not for a change built by hand (/sdlc:ship and /sdlc:close), not for one touching an irreversible path its approver proposed no way back for (ship that by hand), and never with --force.
argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
allowed-tools:
  - Read
  - AskUserQuestion
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'
disable-model-invocation: true
---

# Factory land — ship and close a batch of ready changes

The last stage of a factory change, for a batch of them at once: what `/sdlc:ship` and
`/sdlc:close` do for one change built by hand, done for each ready change in order, behind one
approval. The factory's review rounds stand in for ship's review: the reviewers checked each
change at its depth, the arbiter kept what was real, and the approver decided.

**Every step is `sdlc`'s own.** `factory.py` runs the `sdlc.py` of its own version, beside it (the
clone's, or the marketplace cache's), for `ship` and `close`: the stamp, the staging, the merge,
the archive, the push, each one the code `/sdlc:ship` and `/sdlc:close` run. It never copies
them. The batch lands as a **train**: each change is committed in its worktree, stacked on the
one before it in the batch's order (`factory.py resolve --onto`, its own rebase), the base
branch's gate runs once at the stack's tip, and the changes close in order, each by `sdlc.py
close`'s fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing.
`factory.py train` reads the train's state (in the git common dir, never in a tree) and names
each next step; after the yes, `factory.py train --run` takes those steps itself, in order, and
starts the landing's agents, until the batch is landed or a stop needs the person. Each change's commit carries `Sdlc-Landed: by=person`, or `by=auto` when the
WAIT approved itself, and no `Sdlc-Findings`, so the retrospective never reads a factory review as
the person's. What ship asks a person for beyond its review (the acceptance checks, the skills'
cases, each undone note's disposition, each assumed decision, `How to recover:`) the landing's
question shows and its yes approves: the approver proposed the dispositions and the recovery, and
`factory.py` writes only what was approved. So does each nit its reviewers weighed to file
(`{<theme> <cost> <value>}` on a `- NIT:` line): the script weighs, the yes files.

**Run it from the main checkout.** After the yes, this session runs nothing but the loop, in the
background: the turn ends while the train lands, and the session is free (the supervisor's own
included) until the harness says the loop has exited.

## Step 0 — The batch (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
```

`instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),
from the supervisor ledger in the git common dir, ranked first: each line's `id`, `words`, its
`rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
change numbers and seed ids it `names`. Run it again after a context summary, and before a step on
a change or seed a line names, then act on what it shows: a line naming a change in the batch is
shown with that change in Step 1, in the person's words. It records and never acts: a line that
should stop a run does it through a hold, never through the ledger itself. Whether to land now or
wait, and the update after the train ends, are the factory's `prompts/orienting.md`
(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing and
again after a context summary.

`config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it,
and stop. `train` says whether a train is **under way** (`under_way`): one is, when an earlier run
of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it (Step 3,
*Resuming*); a second train is refused while one is under way. A reading with `running: true` is a
loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
`outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
acceptance check's `name` and `command`, and `passed`, true when its acceptance checks already
passed on the build as it stands, cleared by the build's `precheck`), `person` (each person's step its builder reports
name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
`cases` (the skills' cases in `scope`, with `cap_usd`,
the ceiling of its own run, `unread`, why a host's `[cases]` scope didn't read, when it didn't, whether its note says anything of them yet, `noted`, and from that note
the cases that `failed`, each with its failing `graders`, those that hit the `environment`, why
they were `skipped`, whether a host's run was `inconclusive`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
`dropped` reason or, for a `pre-existing:` item, the `bug` its approver proposed, with its
`shown` line), `assumed` (each assumed decision, by `id`), `recover` (the `How to recover:`
lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
`shown` line), each empty when it has none, and `probe`, its host probe's signal, there only
when it has one; `excluded`, the changes only
`/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question in its
short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
answers the dialog leaves out; `shown`, what that question calls `as shown`, rendered by the script for the dialog
(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
`- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
commit carries under `Shown at landing:`, `Findings to read`, its `findings` part: each finding
an agent raised (`- FINDING:`) still open in its ledger, by `id`, who raised it (`by`) and its
`text`, which the yes records as seen (`→ decided: seen at landing`) and the commit carries under
`Findings seen:`, and `Looks filed:`, each look the person answered `file
as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as); and
`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
`shown` signal, so the person sees them).

## Step 1 — Show it

Show the batch in its order. Open each change with what it is, its `intent` quoted as the script
gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its
decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written, and that it passed on the build as it stands when `passed`; each person's step, as written,
which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run, or `cap unknown`
when a host's scope is `unread` and its `cap_usd` null); each undone item and its
disposition (`→ seed: <title>`, `→ dropped: <reason>`, or a bug's `shown` line, `filed as a bug,
<severity>: <title> (<paths>)`, or an approver's nit's, `filed as a nit, [nit] <title> (<theme>,
<cost>, <value>; <paths>)`, or a nit carried as a seed, `seed: <title> (proposed as a nit, but
<why>)`); each assumed decision by id, with what the build assumed; each finding to read by id,
who raised it and its words; each
nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
`How to recover:` lines; the entry's `deploy` and `cleanup`, the base branch's deploy and, while
its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
`Cleanup after its close:`); its `commands`, each close key its own `.sdlc/config.toml` sets,
changes or removes (`key`, its `base` value and the value it `lands` with, under `What a close
runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
worktree lands it, and any `over_limit`, which the next landing takes.
With an empty batch, say why and stop.

**Then each change's skills' cases, before the question,** so its yes approves what they did
rather than what they might do. For each change in the batch whose `cases` has a `scope` or an `unread`
and isn't `noted` (its `findings.md` says nothing of them yet), say its cases and that the run is paid and
capped (at most $<cap_usd>, or that its cap is unknown when its scope is `unread`), then run it, named here and in no rule, so the harness asks first:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
`Skill evals:` line ship reads, the cases that failed included: a failed case (one that failed
its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
when it exits, before the next step. When the person declines that prompt, record the decline in
these words, never theirs, behind its own prompt:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
<NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
`shown` and question carry each result: under a change's cases, each that failed with its graders
and where its traces are, each that hit the environment, an inconclusive host run, a host scope
that didn't read (its cap unknown), and a skip with why; and the question,
`its failed, inconclusive or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
`wrong` answers one.

**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a
decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
behind` commits behind the base branch (`behind`, with the paths both changed: the yes brings it
up to date on the base at `train --begin`, before its first stack, and leaves out one whose
conflict git can't settle, for the person), a resolved conflict no
reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
skills' cases in scope (and any that failed, hit the
environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
each change from a fresh checkout of the base branch, its reason in the host's words, shown under
the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
(`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
`release.remote`, each named with its value on the base and once it lands, or a config that won't
parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
5), or `land.auto` off. A
change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
complete build round's reviewers read its files as they now stand. The script decides both;
report them as it words them.

## Step 2 — WAIT for explicit approval

Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on
this batch that needs the person's eye (each change's signals, led by its name, `not gated` and
why, the skills' cases' total ceiling), an `Also, typed:` line naming the answers in `typed`, then
the ask and the dialog's answers:

> `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
> `⚠ <NNN-slug>: <signal>; <signal>.`
> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`

`no` is typed, or a dismissed dialog. `land-check`'s `details` are the full terms the yes
approves, whether or not the person opens them: the long question, worded by the script as
before, up to its answers. Their fullest form, each clause there only when some change in the
batch has what it names:

> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when every change with checks has them passed), its person's steps run or confirmed by you as shown, its skills' cases run as shown (at most $<total>), its slow gate run once at the tip, its failed, inconclusive or skipped skills' cases approved as shown, its host probe's refusals approved as shown, its undone notes carried, filed as bugs or dropped and its assumed decisions confirmed as shown, its agents' nits filed as shown, its looks filed as shown, its approver's notes seen as shown, its agents' findings read as shown, with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first deploy that stops, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed, stacked in this order on <base>, gated once at the tip (a change alone on the base reusing its round gate where that passed on the tree that lands, running only what a round check left out; a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as <base> moves while landing, up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order, pushed as git.push says?`

`<moves>` is `config`'s `land.moves`.

**`show the details`**, chosen or typed (in Other or in the text fallback), prints `land-check`'s
`details` whole, exactly as printed, then asks the same dialog again from the same `land-check`
output, never running `land-check` again. It writes nothing and approves nothing. An answer in
`typed`, typed, is taken as that answer.

Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
answer in them an option in that order, labelled as written, `header` the skill's name, and `land-check`'s `shown`,
exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
"… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
right after what the preview holds, and stop.

**Do nothing until the person says yes.** Approval is for this batch only. `leave one out` is
the person naming which: run Step 0 again with the rest, and ask again. To change a proposed
disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a change` approves
the batch too, with another impact for one or more changes than its approver's; it never asks for
code. A change that needs code changed goes back to `/sdlc-factory:build <NNN>`, whose patch round
builds it on the same branch, and lands after. For an impact, take each
change and its impact from what they typed, each impact one of `major`, `minor`, `patch` or
`none`; when a change or its impact is unclear, or what they typed isn't one of the four, ask for
it as plain text. That is not a second approval, and nothing is written until Step 3. Then Step 3,
with `--by person`.

## Step 3 — The train, unattended

**First, what the yes approved running**, each command named here and never in a rule this skill
holds, so the harness asks before each run, for each change in the batch in order:

- for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
  run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
- for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
  isn't `noted` (Step 1 runs them;
  this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
  `Skill evals:` line ship reads (a skipped run says why, and is no stop):
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
change's acceptance checks itself while its `checks.md` is the file this yes covered
(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
when every added or edited command passes the script's read-only list and the approver judges it
harmless, and otherwise stops at `accept` for you.

**An impact the person gave** (`yes, with a change`), for each change they named: pass
`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `major`, `minor`, `patch` or `none` you
took from their answer, never their words. `--begin` checks each against the batch and the four,
and refuses any other `--by` than `person`; one equal to the approver's changes nothing.

Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
impacts, with `--by person` only):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
```

Its `brought_up` names each far-behind change it brought up to date, and `left_out` each one git
couldn't, with why: say each in a line. A change left out is ejected from the start; the rest
begin.

And start the loop with the Bash tool's `run_in_background`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
```

Say `landing <NNN-slug, …> in the background` and end the turn. To cancel it, the person runs
`train --cancel` (it exits after the step in flight, the train still under way), or kills the
task, the hard stop, which a rerun resumes from too.

**What the loop does.** It reads the train, takes the one step the reading names through the
command the script pins for it, and reads again, writing each step to the change's
`runs/land-step.md` for the board. It never commits, rebases or pushes but through those
commands, and only one loop runs at a time (the run lock). The steps:

- **`commit`**: `land <NNN> --by`, in the change's worktree. It refuses, before writing anything,
  a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
  person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
  ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
  an approver's nit held there as a `[nit]` with its `Theme:`, `Paths:`, `Cost:`, `Value:` and
  `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;
  a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
  `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
  same `next-entry` call; one already filed for the change is never filed twice), holds each look
  the person answered `file as …` there too, a seed as an `[idea]` and a bug with its `Severity:`
  and `Paths:` (a bug with a severity the process doc doesn't name, or no paths, held as a seed
  saying why; one already held for the change and its `D<n>` never held twice; each named with
  its entry id under `Carried forward:`), and ticks each assumed decision confirmed. Then it sets the impact the person gave, where they gave one, else
  the approver's, runs `sdlc.py ship` (stamped
  shipped, the change's files staged; an untracked file the newest build round's snapshot doesn't
  name, or any with no snapshot, refuses, naming it, as a ship by hand does; one the base
  branch's ignore rules ignore is left in the worktree, neither staged nor counted, here or at
  the record's amend), adds a `Retire`
  line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
  spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
  (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
  change's branch never edits the register: close files what `entries.md` holds, and retires the
  seed, the bugs and the nits, in its `Close` commit.
- **`stack`**: `resolve <NNN> --onto <onto>`, the change rebased onto the stacked commit of the
  change before it (the base branch's tip for the first), its records amended in first;
  `.sdlc/last-id` settles itself (the higher number).
- **`resolve`**: the stack conflicts. The resolver, an agent of its own in a fresh session, told
  every change in the train, its spec and its diff, resolves the files (`agent <NNN> --task
  train-resolve`); the script stages them with the agent's reply and continues the rebase
  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
  stack meets the same conflict, the script writes that resolution again and the reading says
  `replayed`, so only `resolve <NNN> --continue` runs. A resolved conflict is reviewed again by
  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
  passes**.
- **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
  a train of one included, on the commit that lands, before any reviewer reads any change,
  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
  A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
  found. A change alone on the base whose round gate passed on the tree that lands, but for the
  register and its own folder, is never named for `check`: the train reuses that gate itself
  (`Exit: reused`, nothing run) and its reading says `gate_reused`, or, where the round ran
  `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
  `commands.land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The
  change's commit then says how it was gated, `gate=` on its `Sdlc-Landed:` line. Every landing
  gate, a reused one too, is red with nothing run (`Exit: leak`) while a change folder it covers
  holds a line the leak scan refuses: the record names each file and line, and `factory.py defuse
  NNN` rewrites them.
- **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
  stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
  path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
  sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
  `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.
- Each of these records, `build/land-accept.md` too, is vouched for by the script in its records
  ledger in the git common dir as it is written; one the script didn't write is never read as a
  verdict: `land` refuses the change and the train stops, naming the file. Remove it and run its
  gate or checks again. The ledger protects against an agent's Edit and Write tools, which work
  in the change's worktree, not against a shell command that can reach the git common dir.
- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
  (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
  `undo` is kept in the loop's output), with the reason and the gate file amended into its
  commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
  records, and a patch round built since the change's own commit is amended into it at its next
  `commit`. When the first change is at fault
  twice in a row, the base branch's own check is the likelier fault: the train stops.
- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
  each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
  arbiter when one asks for changes (`--task land-arbitrate`), or each role a mend names, once a
  round (`--task land-mend --role <role>`).
- **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
  only while the reading clears them, read again from `checks.md` just before the run; a check
  that fails is the landing round's to read, an ejection with `cause` `review`.
- **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
  read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
  land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
  of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
  past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
  in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
  `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
  not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
  only the register it rebases each change as it closes, with no new gate or review.

**It stops at the first of these**, exits, and changes nothing more: an ejection with any other
`cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
(the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
the yes, and the read-only list or the approver didn't clear it: the reason says which), a
`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
deploy that stopped (the change has landed, and `sdlc.py close` ran its deploy once and never
runs it again: report the stop's `reason` and `way_on` as they are; the reason says how it ended
and its own last line, and `sdlc.py status` shows its kept lines, stdout's then stderr's, as
printed. The person does what they say, then runs `sdlc.py deployed <NNN>`, then
`/sdlc-factory:land` again; the JSON's `deploys` lists each close's deploy, `deploying` or
`stopped` or done), a
command that refuses or an agent session that fails, a cancel, or the same step named twice with
nothing changed.

**When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
`gates`, `ungated` (why no gate ran, when the base branch names no `[commands] check`; null
otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
whose record couldn't be written with its `problems`: say each), and either
`done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and
`way_on`, each worded by the script. Report a stop as it words it: the change, why, and the way
on, and that rerunning `/sdlc-factory:land` takes it. Never take the step yourself.

### Resuming

A rerun of this skill finds the train under way (Step 0). With `running: true`, a loop is still
landing it: say so and stop. Otherwise its reading's `next` says what the person's rerun asked
for, and this skill runs that one command, then the loop again in the background:

- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
  ```

  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
  ejection. A `cause` `refusal` reads `eject` only while nothing
  in the change's worktree changed since it refused, its reason saying so: once the person fixed
  the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
  new question, and the loop takes it. A change ejected for
  changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
  builds them, then lands; otherwise the person lands it later with
  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
  says `ship it by hand`.
- `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
  Step 4, without the loop:

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
  ```

- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
  after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
  the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
  a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
  dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
  role, in the background, all together, behind the harness's prompt (a paid run, so no rule
  grants it):
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
  then Step 4 without the loop. A reply that still won't read after its reask stops the landing
  round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
- `accept` (checks not cleared: show the person the stop's reason, which names each command), or
  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
  <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each
  run is paid.
- anything else: the loop takes it.

Then `train --run` with `run_in_background`, as above.

**After a context summary, and before answering "what's next",** read the train again (Step 0's
`train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
loop isn't running (`running` false) is resumed as above.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
```

It lists each change still at `stage: build`, never a landing's, and writes nothing. For each
change it lists `stalled: true`, its build's supervisor owes the step it names: say so, and that
`/sdlc-factory:build <NNN>` reads `verdicts` for it and takes the step `verdicts` names. This
skill takes no build step.

## Step 4 — Report and stop

Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
`cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
from its worktree only where the reason says `ship it by hand`), put back by a stop,
excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
cases' score or why they were skipped (run before any stack), each undone item's disposition and
where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
what was pushed, or that nothing was, and that nothing was tagged.

Then each hold the landing released, from the loop's `released`, naming the change: each open
change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
item's `instructions` names a line, show its `id` and `words` with the released change before
saying it may start: it is what the person said about that change. A `released_problem` is said
as it is worded.

## Out of scope

- A change built by hand: `/sdlc:ship` and `/sdlc:close`.
- Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
  checks the yes covered or both the list and the approver cleared.
- Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
  that needs another goes to `/sdlc:ship`.
- `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
  the train's landing agent, reviewed again.
- A step the train's reading didn't name, a step the loop is taking, or a second train or
  loop while one is under way.
- Writing or editing a review, a verification or a decision an agent didn't return.
