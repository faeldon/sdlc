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

**This skill's side files.** What only some runs need lives in files beside this one,
`${CLAUDE_PLUGIN_ROOT}/skills/land/<file>`, each named below with the condition that reads it. When
a condition holds, `Read` that file whole before the step it names: it binds as this one does.
After a context summary, read it again when its condition holds.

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
should stop a run does it through a hold. Whether to land now or
wait, and the update after the train ends, are the factory's `prompts/orienting.md`
(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; the
factory's hook prints it after a context summary.

`config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it.
`train` says whether a train is **under way** (`under_way`): one is, when an earlier run
of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it
(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
a loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` answering only
`refusals` is a stop too: say each; with `[git] land = "pr"`, read `pr.md` too. Otherwise it lists the changes `ready` would, in its order (a change after what it
depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
`outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
acceptance check's `name` and `command`, its own `timeout` if it sets one, and `passed`, true when its `precheck` passed them on
the build as it stands), `person` (each person's step its builder reports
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
decisions, `How to recover:` lines, agents' nits to file, the approver's notes, its `unchecked`
and `shown` parts (`- UNCHECKED:` and `- SHOWN:` lines, information it gives the person to see,
each kind under its own head, the unchecked first), which the yes records as seen and the commit
carries under the same heads, `Findings to read`, its `findings` part: each finding
an agent raised (`- FINDING:`) still open in its ledger, by `id`, who raised it (`by`) and its
`text`, which the yes records as seen (`→ decided: seen at landing`) and the commit carries under
`Findings seen:`, and `Looks filed:`, each look the person answered `file
as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as);
`changed`, what differs from each change's last landing question, item by item under its part's
head (`+` added, `−` gone, a change new to the batch, one that left it), null on a first showing;
`preview`, the dialog's text, `changed` then `shown`, cut past 40 lines (`--asking`, run only in
Step 2, records what that question shows and names the file holding it whole); and
`clear`, true when no change in the batch has a signal (of the approver's notes, only an
unchecked one makes a change ask: its `shown` signal, `notes on what went unchecked: <n>`).

## Step 1 — Show it

Show the batch in its order. Open each change with what it is, its `intent` quoted as the script
gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its
decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written, its limit if it sets one, and that it passed on the build as it stands when `passed`; each person's step, as written,
which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run, or `cap unknown`
when a host's scope is `unread` and its `cap_usd` null); each undone item and its
disposition (`→ seed: <title>`, `→ dropped: <reason>`, or a bug's `shown` line, `filed as a bug,
<severity>: <title> (<paths>)`, or an approver's nit's, `filed as a nit, [nit] <title> (<theme>,
<cost>, <value>; <paths>)`, or a nit carried as a seed, `seed: <title> (proposed as a nit, but
<why>)`); each assumed decision by id, with what the build assumed; each call the approver
settled, under `Settled by the approver`, and each you overturned, under `Overturned by you`, with
both calls; each finding to read by id,
who raised it and its words; each
nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
`How to recover:` lines; the entry's `deploy` and `cleanup`, the base branch's deploy and, while
its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
`Cleanup after its close:`); its `commands`, each close key its own `.sdlc/config.toml` sets,
changes or removes (`key`, its `base` value and the value it `lands` with, under `What a close
runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
worktree lands it (one holding a default the build doesn't follow yet is left out until
`/sdlc-factory:decide NNN` answers it), and any `over_limit`, which the next landing takes.
With an empty batch, say why and stop.

**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before
Step 3: it says how its cases run after the yes, before the train begins. Nothing runs them before
the question: it shows each change's cases not yet `noted` as `to run after your yes`.

**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
decide alone: a sensitive or irreversible path, `impact: breaking` or none proposed, an ESCALATE, a
decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
behind` commits behind the base branch (`behind`, with the paths both changed: the yes brings it
up to date on the base at `train --begin`, before its first stack, and the landing agent resolves
a conflict git can't settle), a resolved conflict no
reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
review kept or a carried fix, until a done patch round names it, a stopped patch round,
each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait;
only the train's patch round edits code, Step 3),
acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
skills' cases in scope (and any that failed, hit the
environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
each change from a fresh checkout of the base branch, its reason in the host's words, shown under
the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
(`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
`archive.command`, `git.push`, `git.land`, `git.direct` or `release.remote`, each with its base and landed values, or a
config that won't parse; which autopilot never lands), undone notes, nits to file (and
how many fell past the cap of 5), or `land.auto` off. A change landed with
paths no review read says so on its commit (`Sdlc-Landed: by=person
unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
complete build round's reviewers read its files as they now stand. The script decides both;
report them as it words them.

## Step 2 — WAIT for explicit approval

Only when the batch isn't clear. Run `land-check` once more with `--asking`, recording what this
question shows so the next leads with what changed:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> --asking
```

Ask from that run's output alone (`clear` true approves itself, as Step 1 says; a refusal stops).
Ask its `question` literally, never worded your own: the short form, a line saying what the yes
does, a `⚠ ` line per fact needing the person's eye (Step 1's signals, `not gated` and why, the
cases' ceiling, and, while any is still to run, that they run after the yes and a change whose
cases don't pass is left out), an `Also, typed:` line, then the ask:

> `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
> `⚠ <NNN-slug>: <signal>; <signal>.`
> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`

`no` is typed, or a dismissed dialog. `details`, the full terms the yes approves, opened or not,
at their fullest (each clause only when some change has what it names):

> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when every change with checks has them passed), its person's steps run or confirmed by you as shown, its skills' cases run as shown (at most $<total>) (or, while any is still to run, its skills' cases run after your yes (at most $<total>), a change whose cases fail, hit the environment, are inconclusive or are skipped left out of the train with the result shown and the rest landed), its slow gate run once at the tip, its failed, inconclusive or skipped skills' cases approved as shown, its host probe's refusals approved as shown, its undone notes carried, filed as bugs or dropped and its assumed decisions confirmed as shown, its agents' nits filed as shown, its looks filed as shown, its approver's notes seen as shown, its agents' findings read as shown, with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first deploy that stops, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed, stacked in this order on <base>, gated once at the tip (a change alone on the base reusing its round gate where that passed on the tree that lands, running only what a round check left out; a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as <base> moves while landing, up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order, pushed as git.push says?`

`<moves>` is `config`'s `land.moves`.

**`show the details`**, chosen or typed, prints `details` whole, then asks the same dialog again
from the same output, never running `land-check` again; it writes and approves nothing. An answer
in `typed`, typed, is taken as that answer.

Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
answer in them an option in that order, labelled as written, `header` the skill's name, and
`land-check --asking`'s `preview` (`shown`, led by what changed since, cut by the script), as
printed, as the `preview` of each yes option. A preview past 40 lines keeps its approving part and
ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.
Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out
or refused is a no. If the tool is unavailable or refused, ask the same text, answers in
parentheses, right after what the preview holds, and stop.

**Do nothing until the person says yes.** Approval is for this batch only. `leave one out`: run
Step 0 again without the change they name, and ask again; a disposition to change is a change
left out and shipped with `/sdlc:ship`. `yes, with a change` approves the batch too, with another
impact for a change than its approver's; it never asks for code, which goes back to
`/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`breaking`, `minor`,
`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
approval, and nothing is written until Step 3. Then Step 3, with `--by person`.

## Step 3 — The train, unattended

**First, what the yes approved running**, each command named here and never in a rule this skill
holds, so the harness asks before each run, in this order: the skills' cases, the train begun,
then the acceptance checks still to run on the trees it brought up to date, then the loop. For a
change whose skills' cases are in scope, or a host's scope `unread`, and still not `noted`, the
run `cases.md` names comes first.

**An impact the person gave** (`yes, with a change`), for each change they named: pass
`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
took from their answer, never their words. `--begin` checks each against the batch and the four,
and refuses any other `--by` than `person`; one equal to the approver's changes nothing.

Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
impacts, with `--by person` only):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
```

On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
passes `--way`. `--by person` refuses any change Step 2's recorded question didn't ask about, and
moves nothing: ask again from Step 0. An answer starts one landing: once a train has begun on it,
`--by person` refuses every change that question asked about, saying the answer was already used,
and moves nothing: ask again from Step 0.

Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
skills' cases gave a result the question never showed, or whose acceptance checks differ from
what it showed, among them, its way on
`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each pull of the base
from the remote's that moved it or couldn't, begin's own first (`change` null, its `sdlc.py
pull-base`, where the base lands through pull requests), then each bring-up's: say each `line` as it is given, its `why` with it;
the train begins on the base as pulled. A refusal carries `pull` too: say its lines after the
refusals.

Its `accept` names each change whose acceptance checks are still to run before its commit, read on
its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through
`sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`. A change it
doesn't name needs no run here: its acceptance checks passed on the tree that lands.

Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
change's acceptance checks itself while its `checks.md` is the file this yes covered
(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
when every added or edited command passes the script's read-only list and the approver judges it
harmless, and otherwise stops at `accept` for you.

And start the loop with the Bash tool's `run_in_background`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
```

Say `landing <NNN-slug, …> in the background` and end the turn. The person cancels it with
`train --cancel` (after the step in flight) or by killing the task; a rerun resumes either.

**The loop takes each step itself** (`commit`, `stack`, `resolve`, `gate`, `build`, `patch`,
`marshal`, `eject`, `review`, `accept`, `checks`, `close`). `steps.md` says what each does: read it
when the loop's exit JSON or the train's reading names a step to report, or the person asks what
one does.

**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.

**When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
`gates`, `ungated` (why no gate ran, when the base branch names no `[commands] check`; null
otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
whose record couldn't be written with its `problems`: say each), and either
`done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and
`way_on`, each worded by the script. Report a stop as it words it: the change, why, and the way
on, and that rerunning `/sdlc-factory:land` takes it. Never take the step yourself.

## Step 4 — Report and stop

Say whether the WAIT approved itself or the person did, how many times the tip was gated
and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
archived, and its `Patched (patch-<k>):` lines), ejected
(why, in the script's words; whether the loop made it, its `cause` `gate` or `marshal`, with
its undo, or the person resumed past it; and what the person does next: for a `patch` or
`marshal` cause or changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
from its worktree only where the reason says `ship it by hand`), put back by a stop,
excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
cases' score or why they were skipped (run before any stack), each undone item's disposition and
where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
what was pushed, or that nothing was, and that nothing was tagged. List each item of the loop's
`notes`, a change no person's yes covered, under its change: its `unchecked` notes as unchecked,
then its `shown` ones as the approver's notes.

Then each hold the landing released, from the loop's `released`, naming the change: each open
change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
item's `instructions` names a line, show its `id` and `words` with the released change before
saying it may start. A `released_problem` is said
as it is worded.

Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
it fixes as `unknown`: name the change, the bug's `ids` and its `why`, as worded.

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
