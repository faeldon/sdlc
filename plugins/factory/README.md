# sdlc-factory — agents for the change loop, optional

A companion to the `sdlc` plugin. `sdlc` on its own is **manual mode**: a person drives every
stage of a change. The factory doesn't replace that process; it runs on it. Manual mode is its
deterministic spine, and the factory hands the judgment in it (a change's **spec, plan, build and
review**) to agents, while every stage and check around them stays the code a person runs by hand,
and ship and close stay `sdlc`'s own code, run by the person or, for a batch, by
`/sdlc-factory:land`. Install it in the repos where you want that; leave it out
where you don't. A repo without it runs `sdlc` exactly as before, and a repo with it can still
build any change by hand.

```bash
claude plugin install sdlc-factory@sdlc      # needs sdlc, which it depends on
```

## Where it sits

Inside the change loop, between a person's intent and the change's landing. Nothing before or after
changes, and the release and retrospective loops never see the difference: a change the agents
built is a change.

With the factory enabled for the repo (Claude Code's `enabledPlugins`, at any scope),
`/sdlc:intent`'s question offers `yes, for the factory` beside `yes, by hand`. That answer creates
the change, its worktree and its issue as the other does, but starts no plan mode and leaves the
session in the main checkout, with the change at `stage: plan`, where `/sdlc-factory:build NNN`
starts it. It starts no run: the supervisor's own WAIT does. A batch (`/sdlc:intent` with
groups separated by `;`) always does the same, and its report gives each change's
`/sdlc-factory:build NNN`.

**Short questions, the full terms one answer away.** `start --for build` and `land-check` give
their question as two texts from the one output, both the script's. `question` is the short form
the supervisor asks: one line saying what the yes does, a `⚠ ` line for each fact on this run that
needs your eye (no gate, a role on Fable, a paid reask, each wait and overlap, a nit taken in, a
seed's setup command, each change's signals, an ungated tip, the skills' cases' ceiling), then the
ask. `details` is the long question as the script has always worded it: the gate, every reviewer,
the rounds and the rest. The dialog offers `show the details`, which prints them and asks the same
question again, writing nothing and approving nothing; an answer past the dialog's four is on
`typed`, and still taken when typed. Your yes approves the details whether or not you opened them.
A landing question asked again for the same changes (after a patch round, an ejection, `leave one
out` or a person's step done) leads its preview with what changed since each change's last
landing question: each item added (`+`) or gone (`−`) under its part's head, the changes new to
the batch and those that left it, then the full terms as before. The land skill's question comes
from `land-check --asking`, which records what it shows in the git common dir, never a checkout:
`sdlc-factory-land-shown.json`, each change's terms as last shown, and
`sdlc-factory-land-shown.md`, the preview whole, which the preview's last line names when it is
cut. A plain `land-check` writes neither; `--asking` is refused in an agent's session and under
autopilot, which asks no one. So is `train --begin --by person` or `--by auto` in an agent's
session, whatever its `--way`: a landing begins on your answer or a batch's own approval, never an
agent's. The difference is only a way to read the terms: the yes approves them whole. `train
--begin --by person` also refuses a change the last recorded question didn't ask about, naming
each, or every change when no record reads, and moves nothing: ask again with
`/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins. An answer
starts one landing: once a train has begun on it, marked `train_began` in the record, `train
--begin --by person`, with or without `--way direct`, refuses every change that question asked
about, the one that landed, the one put back and the one left out alike, saying the answer was
already used, until a new question is asked. A begin refused before its train starts leaves the
answer to use, and a train under way, its resume and a change the marshal adds need no new one.

Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
(ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
behind the supervisor's one question. `seed` prepares a private folder for it, named by its first
id, `.sdlc/reports/seeds/<id>/`,
which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
`open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a
stop), writes the intent and the spec draft as they were shown, with the number filled and the
group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
`/sdlc:intent`. When a seed's design notes hold a `(needs a spike: …)` line, grilling's mark for a
question only trying settles, and no spike's findings come after it, `seed` writes nothing and the
supervisor offers `/sdlc-factory:spike <id>`, to run in a session of your own, and ends its turn;
`go on`, or `/sdlc-factory:build <id> --without-spike`, builds without it. The question names the
findings of each spike the notes hold, and each mark left unanswered.

A change that should land after others can be opened now and built later. `start` reads its
`depends_on:` and gives `waits_on`: each change it names that has no `Close` commit on the base
branch yet. It also proposes each other open change whose diff touches a path the intent or spec
(or a seed's drafts) names, for the person to confirm, with a measure of each shared file: the
lines it changes, and whether it is the same code (a function, symbol or section the intent or
spec names, whose lines the open change edits), layout only, or only mentioned. On a change no
builder has started, a `depends_on:` wait (or a path git couldn't read; the rule is
`waits_on()`'s docstring) holds it: the question's first answer is `yes, build once <numbers>
land`.
An overlap, the same code included, is shown with its measure, and holds nothing unless the
hold is chosen: the landing train absorbs it. The question offers both, and recommends `yes`
(`hold.recommended`), first, for any overlap, the same code included: a resolve takes minutes, a
hold hours. It says which overlap is in the same code, so a real clash (two changes giving one
function different meanings) is still one click to hold, and that hold waits only on the overlaps
in the same code, or on every overlap when none is. The hold's answer approves the run the question's details name (the
gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
those changes land, with no second question. It opens the change, for a seed through `open-seed`
and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>
--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
ledger, and starts no agent yet. The supervisor then runs `hold <NNN> --wait` in the background,
which writes nothing and returns once none of those changes is open. `start` then gives
`released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
(`yes, draft the spec once <numbers> land`) approves only its spec-writer, and its draft is still
shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
the base branch's factory config or gate changed since the yes (the digest differs, and since
454 it also covers each role's effort and the builder's Fable, so a hold approved before that
asks once again instead of starting by itself), when a change
it waited on was dropped, or when a new `depends_on:` wait has appeared (a new overlap is shown
as the run starts: a new overlap stops nothing); `start` spends the yes before that
question (`released.voided`), so its answer is the one that counts, and a cause that clears later
starts nothing. A hold that only still waits on its changes is no such stop: `start` reads it
without spending its yes, and the run still starts by itself once they land. A change being
landed still holds its waiters until its `Close` commit is on the base branch: one whose worktree
is mid-rebase (a train's `stack` or `resolve`), and one the train under way still holds, neither
landed nor ejected, whatever its worktree shows. `hold until <numbers> land, then ask
me`, typed, holds without approving, as a hold made before 303 reads. A landing that closes the
last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`, with
`released_problem` naming each close that couldn't read the holds), and
`/sdlc:status` and the board show what the change waits on, and name `/sdlc-factory:build NNN`
once the last of those has closed: for an approving hold, as starting its approved run with no
question.

A seed whose `After:` seeds are each taken by an open change is opened the same way: `seed` gives
those changes' numbers as `depends_on`, the draft carries them (`start` refuses one that leaves a
number out), and a Tier 2 whose group holds no nit skips the spec-writer. Its question then offers
the hold alone, with `draft the spec now` beside it, and the hold opens the change with no spec, at
`stage: plan`, so its spec is drafted when the hold is released, on that day's base. A seed that
can't be opened is refused with its reason: it waits on `After:` seeds no change has taken (each
named), an open change already takes it, or no entry has the id.

What stays deterministic, and the person's, is manual mode's:

- **The stages.** `factory.py` refuses a step the change's tier and `stage:` don't allow, and
  moves `stage:` only as far as `test`: `shipped` is `sdlc.py ship`'s alone.
- **The artifacts.** The agents write the same `spec.md` and code a person would, in the same
  folder, and `sdlc.py vet` vets them the same way. A `plan.md` is the builder's choice: once a
  builder session is recorded, `vet`, ship and the landing owe none, and the reviewers and the
  approver read it when there is one.
- **The depth of review.** It comes from the diff against the base branch's `[review] sensitive`,
  read by the script, never judged by an agent, so a change can't lighten its own review.
- **The approvals.** The supervisor starts nothing before its one WAIT (the spec and the run; a
  spec alone is `/sdlc:spec`'s), and the run leaves everything uncommitted.
  `/sdlc-factory:land` runs ship's and close's own code for one ready change or a batch, behind
  one approval that approves itself only when no change in it carries a risk signal, the
  factory's rounds standing in for ship's review. A change it refuses is shipped by hand:
  `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
  WAIT and its one commit, and `/sdlc:close` lands it.
  The one exception is autopilot (below): its one WAIT approves a bounded run in which intents
  are opened and specs copied and built on with no person reading them first, each such call
  recorded as autopilot's and counted as review debt, never as yours.
- **The measuring.** Close counts a factory change's rework from the same trailers as one built
  by hand.

The agents fill only the slots where a person would otherwise judge: drafting, building,
reviewing, and deciding whether to escalate.

```
/sdlc:intent ── /sdlc-factory:build, the supervisor ──────────────────────────── /sdlc-factory:land
  a person      spec-writer drafts a Tier 2's spec                              a person, when ready:
  writes why    one WAIT: the spec and the run                                  ship's and close's code,
                builder plans and builds, in its own session                    in order (one WAIT);
                reviewers, in rounds, at the diff's depth                       /sdlc:ship by hand only
                                                                                for what it refuses
                arbiter weighs what they ask for; builder reworks what it keeps
                approver: READY or ESCALATE → "ready to land"
```

- **`/sdlc-factory:build NNN`**, the **supervisor** (Tier 2 at `stage: plan` or `design`, Tier 1
  at `stage: plan`): your own session, usually a long-running one in the main checkout, which you
  hand one change at a time, as many as you like. Every agent runs as a session of its own in the
  change's worktree (`claude -p --agent`), in the background, so the supervisor answers you at once
  and takes the next change while the first builds. For a Tier 2 at `plan`, the `spec-writer`
  drafts `spec.md` first; you read it, and the one approval covers the spec and the run, showing
  the agents, each one's model, the round limit, the permission mode the agents run in and the most
  agent runs it can take. Then the change runs unattended, except to ask you about a blocking
  decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
  the supervisor says it's ready to land. Ask it what's ready, and it lists every such change in
  the order to land them, a change after what it `depends_on`, with the others that touch the same
  paths. The supervisor never ships: you land them.
- **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
  defaults, one at a time, each with its background, the default, the alternatives the agent
  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
  the approver escalated for, naming what to look at and its risk (`- RISK: <critical|high|medium|
  low>: <what breaks>`), with three choices: `accept as built`, `file it` (a seed or a bug the
  landing holds for close to file in the register) or `fix it` (your words, which a patch round
  builds). Its `## Reconsider the approach` note is asked as `restart` (another build from the
  spec, `/sdlc-factory:build NNN`) or `keep as built`. What the approver only shows you asks
  nothing here: a plain note (`- SHOWN:`) is listed under `Approver's notes:` and lets a clear
  landing go ahead without asking, its report and commit keeping it, and a note on what no
  reviewer checked (`- UNCHECKED:`) is listed under `Approver's notes on what went unchecked:` and
  makes the landing ask, its yes recording it as seen; a check only you can run is its
  `- PERSON:` line, among the landing's person's steps. The approver files no look for a published interface you already approved
  in the spec or an answer; it names it for ship instead. After one approval it writes your
  answers into `decisions.md` (`→ decided:`), as the supervisor does, and says what's next: decide
  again, rebuild (an answer the build doesn't follow, or a reviewer's default you confirmed that
  no later builder round says it built, its `- BUILT: D<n>` line, unless it names a builder
  default the build follows), the hand gate (a `gate` reason not yet green on the change as it
  stands), or ship. It reads through `factory.py ask`, which writes nothing, and starts no agent.
- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
  as one line the supervisor picks by, behind one question that shows it as it will be recorded;
  renames, re-ranks or closes one the same way; with no words, lists the open lines (*Your
  instructions about the queue*, below).
- **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
  own that you start (with `claude --effort ultracode` when you want its workflows; nothing in the
  plugin turns it on), never the supervisor's. It settles by trying what no one could settle by
  reading, just before a seed's spec: `factory.py spike <id> --begin` makes a throwaway checkout of
  the base branch, `.claude/worktrees/spike-<id>` on `sdlc-spike/<id>` (names no reader of change
  worktrees takes for a change, nor numbering for a number), the session moves in with
  `EnterWorktree`, and works there with Claude Code's own tools, the suite through
  `spike <id> --check`, which holds a gate's weight in the machine's pool. It commits nothing. Its
  one question shows the `## From a spike, <date>` section exactly as the end appends it to the
  seed's filed notes, under a line saying it is what the spike showed and never your decision; the
  yes appends it, the no throws it away, and either way `--end` records the spike's tokens and
  minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the checkout
  and its branch (`git branch -d` alone: a branch holding a commit is kept, for you to delete).
  The spec-writer reads the section once the seed is built, and close reports the cost as
  `Sdlc-Spike`'s `seed*` keys. Refused on an open change (whose own `stage: spike` serves), a seed
  `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
  `seed` refuses a seed with a spike standing. A seed whose notes mark a question `(needs a
  spike: …)` is offered one by `/sdlc-factory:build <id>`, which writes nothing then, so the
  spike isn't refused for a folder; `--without-spike` builds without it.
- **`/sdlc-factory:land [NNN…]`**, from the main checkout. It lands the ready
  changes as one batch, in that order, each shipped with the impact its approver proposed, or the
  one you give, and
  the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a
  **train**, through `sdlc`'s own `ship` and `close` (`factory.py` runs the `sdlc.py` of its own
  version, beside it, never a copy, and pins its `ship` and `preflight` to it: in the plugin's own
  repo they never hand off to a change's own `scripts/`, so a change to `ship`'s arguments lands
  like any other). The train stacks each change on the one before it, in order, on the base branch;
  a stack that conflicts goes to the `resolver`, an agent of its own given every change's
  spec and diff, which may edit only the conflicted files, and every reviewer at that change's depth
  checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red
  tip is bisected by prefix, and the train patches the change at fault in place (below); in
  autopilot's train it is ejected instead, back to its commit as it was before the train with the
  reason and the gate file in its commit, while the rest land; nothing of it reaches the base
  branch. With two or more changes live, the `marshal`, a read-only agent, rules where a fixed
  rule can't see across changes: it plans the order before anything stacks, and is asked again
  before a change's second patch round, on a failure whose pair (the change patched last, the
  change it hit) the train met before, before a change's conflict is resolved a second time, and
  before a red tip is bisected. It answers `CONTINUE` (the rule's own step), `ORDER <change>, …`
  (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
  `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
  lines of the red output quoted as `EVIDENCE:`, none of them a part of a line or as short as
  `FAIL`, which skips the bisect. The script checks each ruling before it acts on it, records it
  beside the reply, and takes the rule's own step on one it refuses or on no reply. Beside any
  ruling but `STOP`, its `ADD: <change>` lines may name a change that became ready while the train
  ran (604): where `[land] auto` is on, and only in a train you began, the script adds one on top
  only when `land-check`'s own reading finds no signal, its dependencies are in the train or
  closed and `[land] batch` holds; it lands `by=auto joined=mid-train`, never as yours. One with
  a signal is proposed for the next landing instead, in the loop's report and `status`; a change
  you left out at the begin, or one an open instruction names, is never added. A change the
  gate ejected keeps its stack's conflict resolution (`runs/land-resolution`), and its next stack
  replays it with no resolver when the conflict's two sides are the same; one a review or a
  refusal ejected is resolved afresh. A change at least
  `[land] behind` commits behind the base branch is a signal, so you see it before the yes, and the
  yes brings it up to date on the base (as `fresh` does before a build) when the train begins,
  before its first stack, so what git can settle is settled once; one whose conflict git can't
  settle stays in the train as it was, and its first stack meets the conflict, which the landing
  agent resolves and every reviewer at the run's depth reviews again, as any stack's. One that
  `fresh` refuses for another reason is left out of the train, for you to resolve by hand, under
  Needs you with why and the way on (`landing stopped at begin: …`). So is
  what your own `[land] probe` says, when the base branch sets one: `land-check` runs that command
  once for each change, with no prompt, from a fresh checkout of the base branch's tip (so a change
  can't edit its own answer), `{checkout}` the change's worktree and `{base}` its merge base, each
  quoted, within 60 seconds, and reads its last line on exit 0: `SDLC-PROBE: pass` is no signal,
  `SDLC-PROBE: refuse: <reason>` a signal in your words (`Host's probe:` under the change), and
  anything else (a non-zero exit, a timeout, another line) a signal that it didn't read, never a
  pass. It is offline and free by your contract, as `[cases] scope` is, holds no machine slot,
  never ejects, drops or reorders a change, and `land --by auto` runs it again, so a batch it flags
  never approves itself; autopilot holds such a change for you. Then the
  changes close in order, each by close's fast-forward, so the
  base branch's history reads as a one-at-a-time landing. Where the base branch's
  `.sdlc/config.toml` says `[git] land = "pr"` (REFERENCE.md, *Landing through a pull request*),
  `land-check` and `train --begin` first run `sdlc.py pr-check` and refuse while a prerequisite
  isn't `met`, naming it and its way on, but for a local base only behind the remote's:
  `land-check` lets it through and says so, and `train --begin` pulls it first through
  `sdlc.py pull-base` (683), then runs pr-check, whose refusal of a base the pull left carries the
  pull's line. The question says the batch is proposed, not landed. Once
  the tip's gate, acceptance and review have passed, the train proposes the changes one at a
  time, in order, each through `sdlc.py close`'s own pull request into the base branch. Each one
  after the first is proposed only once GitHub has merged the one before and close has finished
  it. `pr-check` runs again before each proposal: a base the remote moved stops the train with
  `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
  change makes the train's next step `wait`. The loop reads its pull request through `close
  --check` every `MERGE_EVERY` (60) seconds for up to `MERGE_WAIT` (3600), writing nothing in its
  worktree, then stops at `wait`, exit 0, for your next `/sdlc-factory:land`. A proposal close
  calls stale is never pushed again here (`/sdlc:close NNN` brings it up to date behind its own
  question). A merge onto a base that moved meanwhile restacks and gates the next change again,
  counted against `[land] moves`. A bug the change fixes that close recorded as `unknown`, its
  register on GitHub issues unread or holding no entry for it, is kept by close with the `Close`
  commit it records (its `PROPOSALS` entry, or the commit's own `Sdlc-Fixes:` line), and named by
  every later run's `fixes_unknown`, the one that finishes the change included, as the loop's exit
  names it for a change landed any way (792). A pull request closed unmerged stops the train
  with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
  named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
  refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
  the base branch also names `[git] pr_checks` (708, `landing.pr_gated()`), those checks on each
  pull request are the landing's gate: the tip runs the leak scan and `[commands] pr_rest` in
  `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;
  pr-check's `required checks` must be `met` first; at `wait`, close's `pr_gate` decides, a merge
  finished only at `passed`; a red check puts the change back `live` with its pull request kept
  (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
  self-approving batch's train patches in place and close itself proposes again to the same pull
  request, while autopilot's, or a halted round, stops, never putting back a change whose pull
  request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
  finished, never once it is proposed. The plugin
  never merges, approves or reviews a pull request, and on the plain `yes` the base branch is never
  pushed. Where the base branch's `[git] direct` names a role your account holds, the question also
  offers `yes, land directly` (686), recommended and first for two or more changes, while the
  plain `yes` is recommended and first for one change, or on a base naming no `[commands] check`
  (779). On `yes, land directly` the train closes each change, but one the marshal adds,
  through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no
  pull request and no `wait`; a push refused or a race lost stops it with nothing landed, and the
  factory still pushes nothing of its own. When the
  base branch moves under the
  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
  times, but past a move that touches only the register it rebases each change as it closes, with
  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
  way, and the board shows each change's place in it. A change on the base whose close stopped
  after its `Close` reached it (a refused `gh` call, a worktree that wouldn't go) is recorded
  landed with its worktree standing, and the train's next step is `finish`, before any other: `land
  <NNN> --close` runs `sdlc.py close <NNN>` again on your yes, which resumes from its own record and
  pushes nothing twice (792). One that stops again stops the train, naming the change, that it
  landed, the steps left and close's refusal; `/sdlc-factory:land` again, or `/sdlc:close <NNN>`,
  finishes it, and `train --stop` leaves it as it is (`left_unfinished`). One whose `Close` the
  base no longer holds, moved back by hand, is refused instead, by the reading and `land --close`
  alike, and never merged or closed again: its way on puts the `Close` back first. After
  your yes the skill runs any skills' cases still unnoted, then `train --begin`, which leaves out a
  change whose cases failed, hit the sandbox, were inconclusive or were skipped after your yes
  (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and
  brings each far-behind change up to date, then the acceptance checks `--begin` names as still to
  run on the tree that will be committed (one not already passed on the build as it stands, the
  build's `precheck`, or a far-behind change's, whose bring-up moved it), each behind its own
  prompt, so each check runs once before the commit, then
  starts `factory.py train --run` in the background and ends its turn: the loop takes every
  step itself and starts the landing's agents, patches in place a change the gate found at fault
  or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
  again as stacked while its `checks.md` is the
  one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
  branch's `[commands] build` once at the tip when a change
  calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
  does by hand), reusing an earlier landing's green build instead when the tip differs from it
  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
  base commit with the same changes in the same order (its build record says `build: reused from
  land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
  build, acceptance checks that ran out of time as stacked, checks changed since your yes that the
  script's read-only list and the approver haven't both cleared, a refused push, a deploy that
  stopped, a command or agent that fails), naming
  why and the way on. When the base branch names `[commands] land_deploy`, each change's
  `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
  change carries a `deploy` signal so the batch never passes itself, and the question's details name
  the command. A deploy that stopped (any exit but 0, a timeout, or one that never ran) stops the
  train with that change landed, never an ejection or an undo: the stop names how it ended and
  its own last line, `sdlc.py status` shows its kept lines, and nothing is read into them. Do
  what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. A
  deploy that exits with a code the base branch's `[commands] land_deploy_handover` lists is
  `waiting` on you instead: it stops the train the same way, the change landed, and the stop
  says `is waiting on you (exit <n>)` with the step it printed as `{"command": …}` (shown, never
  run), else its last line. Do that step, then the same two. Autopilot ends its run at either.
  With the base
  branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
  runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
  Since a close reads what it runs from the config an earlier change in the batch already landed,
  a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`,
  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
  `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes),
  `git.land` (whether a close lands here at all) or `git.direct` (who may land one directly)
  carries
  a `commands` signal naming each key with its value on the base and once it lands
  (`What a close runs, as it sets it:` under the change), measured against where the
  change forked, so a key only the base moved is never its; a config that won't parse is the same
  signal, never an exclusion, but one the base branch's own commit holds refuses the landing,
  since where it lands can't be read. The
  question then says your yes covers what its changes set taking effect, so such a batch never
  passes itself, and autopilot holds the change for you. A
  step that fails on git's lock (another git process holding `index.lock`) is tried again after a
  short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun
  `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step
  in flight, and one loop runs at a time, under a run lock in the git common dir. **The train
  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
  the train opens a patch round on a change the bisection lays a red on, or whose landing round
  stops only because its arbiter kept changes, and the change keeps its place. Its builder
  patches it on its stacked commit (`train --patch NNN`, then the round's steps), its gate and
  the reviewers whose kept lines it builds (and the docs reviewer where it joins, and security on a
  `[review] sensitive` path; none on a round that changes no code, or answers a red alone off a
  sensitive path, 651) run together, its arbiter weighs what they
  ask, and `land
  NNN --patched` amends the done round into its landing commit before anything else in the train
  moves; what is above re-stacks, and the tip is gated again with the whole check. Where the
  marshal's `FAULT` names two changes, each `EVIDENCE:` line proving one of them alone (a red of
  its own folder, or a path only it edits), the two are **paired rounds**: `train --patch` opens
  both, each builder on its own stacked commit, the upper one told which lines of the red are the
  lower's; they take their steps side by side, neither amended until both are done, the lower's
  gated as any round and the upper's only at the tip, gated once. A tip still red with a line of
  that `FAULT` runs the upper change's round again, once, with no bisect. An upper round that
  changed a path the lower's changed too is set aside (`train --aside`, its code put back) and
  runs again on the lower amended in. A `FAULT` naming three changes or one twice is refused and
  bisects; a pair whose upper round would halt, or need a marshal `round` call, takes the
  serial path; a stop, an ejection or `train --stop` ends the pair, each round read alone. Up to
  3 rounds a change, a set-aside one counted. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a
  loop (a red showing a failure an earlier round's `- FIXED:` line said it fixed, a finding kept
  again, a round undoing another's lines); or on a round whose build changes the terms the
  landing showed (a sensitive or irreversible path, what a close runs, a skill's case, an open or
  raised decision). Autopilot's train never patches: it ejects a gate's fault and stops on kept
  lines. A change ejected because its landing review kept changes is built again by
  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
  never clear until a done patch round names them (an `unbuilt` signal). The same holds
  for an answer the build doesn't follow, a fix an earlier landing carried
  (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
  stopped. A train that ejects or stops a
  change puts it back at its commit as it was before the train, its landing records back in its
  folder and the code of each round the train patched carried onto it (where a round's code
  won't apply, `--eject` refuses and `--stop` says so, the branch left where it was, and each
  names the `git -C <worktree> reset --keep <sha>` that puts it back by hand; `--eject`'s then
  names `--eject` again). A running or stopped
  round's edits, and anything else uncommitted outside the change's folder, come back uncommitted
  on that commit, never committed, their tree named in the train's state before the branch moves
  and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
  each path for you to change or discard before running `--eject` again, or, after `--stop`, to
  set aside or discard before that same reset by hand. A done patch round on it is
  amended into that commit (`Patched (patch-<k>): …`) when
  the next train names `commit` for it, before the train records its pre-train commit, so a later
  put-back keeps it. A train state written before this held a fix the landing no longer makes:
  its reading stops, naming it, and `train --stop` carries it for a patch round. A
  landing command's refusal (a stray file, a refused commit) stops the train at that change; a
  rerun after you fix the cause in its worktree goes on at the step that refused, with no
  ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
  ejection, saying so, and leaves the change out. Answer
  `yes, with a change` and name a change and one of `breaking`, `minor`, `patch` or `none`, and it
  ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
  commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
  approver's `impact: breaking` is still a signal, whatever you give. A path changed after
  the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
  One approval covers the batch, and it **passes itself when no change in it carries a risk
  signal** (a sensitive or irreversible path, `impact: breaking`, an ESCALATE, an open or assumed
  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
  has seen, a path no review read, what the build doesn't follow yet (an answer, changes the last
  landing review kept, a carried fix, a running or a stopped patch round), acceptance checks not already
  passed on the build as it stands, a person's step, a change at least `[land] behind` commits
  behind the base branch, skills' cases in
  scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
  that didn't read), your `[land] probe` refusing it or not reading, the base branch's deploy, a
  config of its own that sets what a close runs, undone notes, nits to file, a
  hold autopilot recorded in its `runs/autopilot.md`),
  recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
  its one question shows what your yes approves, for each change: each acceptance check's name
  and command, with a warning under one that names `git merge-base` or greps a phrase in a doc
  line by line (a signal too), each one not already passed (shown as passed otherwise) run then through
  `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
  for the commands your yes showed, or, for one changed since, when every added or edited command
  passes the read-only list and the approver judges it harmless, its
  judgement filed in `build/land-<n>.checks.md`, vouched, so a reply the script didn't file is
  asked for again; the approver's word alone never runs one; a change whose `checks.md` differs,
  as the train begins, from what the question showed (added, edited or removed since) is left out
  with `/sdlc-factory:land <NNN>` as its way on, the rest landing, and a batch that approves
  itself leaves out the same way a change whose checks haven't passed as they stand; a check
  stopped at its time limit, the repo's `[checks] timeout` or its own `Timeout:` line, shown beside
  it, is no failure: the loop stops, ejecting nothing, and its way on is `factory.py accept <NNN>`
  again, which lands the change if it passes, or leaving it out), and the
  skills' cases with their cost cap (a host's own, from its `[cases]` scope, or a scope that
  failed to read), shown `to run after your yes` and run after it through `factory.py cases`,
  behind the same prompt; a case that then fails, hits the sandbox, is inconclusive or is skipped
  (`cases --skip` when you decline the run) leaves its change out of the train, the rest landing,
  and its next landing's question shows each case that failed (with its failing graders and its
  traces), hit the sandbox, or was skipped, a host run that was inconclusive, and a scope that
  didn't read (its cap unknown, left out of the question's total), which that yes approves as
  shown, as ship's `wrong` does; each undone note carried to the
  register as a seed or dropped, as its approver proposed, and a `pre-existing:` one it proposed
  as a bug filed as a `[bug]` with its severity and paths (`filed as a bug, <severity>: <title>
  (<paths>)`), and one it proposed as a nit, a small, local fix on named paths, filed as a `[nit]`
  that the next change on those paths is offered (`filed as a nit, [nit] <title> (<theme>, <cost>,
  <value>; <paths>)`), never counted against the agents' cap; each nit its agents weighed to
  file, as a `[nit]` entry with its theme, paths,
  cost and value (`[nit] <title> (<theme>, <cost>, <value>; <paths>)`); each assumed decision
  confirmed; and the `How to recover:` its commit carries for an irreversible path. A change
  touching an irreversible path its approver proposed no way back for, or with a bug proposed on a
  severity that isn't one of the process doc's words (`sdlc.py bugs`), with no paths or on any other
  item, is left for `/sdlc:ship`, which also stays the way to land a change by hand.

The builder may start read-only `Explore` and `Plan` sub-agents of its own while it plans or
reworks, to read code across the repo; they never write, so it stays the only editor. Each
reviewer runs on sonnet at either depth and tier, but the security reviewer, which runs on opus
like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
sonnet, its runs recorded under its own role, apart from the builder's; the marshal runs on opus,
since a train acts on its rulings with no question, and it is called rarely. The supervisor runs on
whatever model your session does.

Two more skills stand outside any change, each run only when you ask, behind one approval that
states the most agent runs it takes. Both write only under `.sdlc/reports/`, a folder that ignores
itself, so neither ever dirties a checkout.

- **`/sdlc-factory:eval [--limit N]`**: replays the reviewers on the diffs that let real bugs
  through (each `[bug]` with an `Introduced by:`, and each bug a change fixed, from its `Close`
  commit's `Sdlc-Fixes`), as text, read-only, and scores which reviewer raised a `CHANGE:` on each
  bug's paths, against the last eval. Run it before and after changing a reviewer's prompt or
  model: keep the change only if the score holds or rises.
- **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
  touches (your paths; else the `[review] sensitive` paths; else the least recently changed
  files; never a path an open change touches) and writes what they find as proposed `[bug]`
  entries. It files nothing: `/sdlc:bug <report>` files the ones you pick. To run it regularly,
  put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.

A third, **`/sdlc-factory:tune`**, runs no agent: it puts each `.sdlc/factory.toml` setting beside
what the runs show and, behind one approval, edits the file and commits it alone (*Tuning the
settings*, below).

The agents never commit, push or merge, and the run stops if `HEAD` moves; only the landing
commits a change, through `sdlc`'s own ship, and pushes, through its close. **Under the factory,
no plan is read by you in plan mode first**: the builder writes a `plan.md` only if it helps, and
your approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the
build against the spec, and against the plan when there is one.

## Rounds that converge

- **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
  runs `factory.py fresh`, which brings the change's branch up to the base branch through `sdlc`'s
  own `base` (and its `resolve` when the base changed what the change's uncommitted work changes),
  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
  change's own branch moves; never a stash, a merge of the base or a force. A
  real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
  way at `stage: build` is held where it was: its rounds were reviewed on that base, and landing
  rebases and gates it again.
- **Gated by the script, before any reviewer.** After each builder report, `factory.py gate` runs
  the base branch's `[commands] check` in the change's worktree, never the change's own config, and
  records each attempt in `build/round-<N>.gate.md`. An attempt's `Build:` is a digest of every
  path the change can land, as it stands, never its own folder: a passed gate stays current while
  that holds, so a mend, an answer or a direction that rewrites the builder's report but edits no
  code is not gated again, and any edit to a landable path is, snapshotted or not. A red
  attempt's `Build:` is the tree as the gate left it, with the builder's report taken in as well,
  so a fix is always gated again, and an edit the gate made is the builder's to fix (644).
  With `[commands] round_check` set beside `check` on the base branch, a build round runs that
  instead, a narrower check told the round's
  changed paths (`SDLC_CHANGED`) and merge base (`SDLC_FORK`), its attempt marked `Scope: round`;
  a path holding a newline, a list past 16 KB or no merge base runs `check`. With `[commands]
  round_remote` beside `round_check`, that round check run elsewhere runs first when it pays (below),
  told the same, holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
  attempt but for exit 75, it couldn't run: then `round_check` runs here in the same attempt, on a
  gate's share, admitted as any gate is, its `Command:` and `Exit:` the attempt's and both
  outputs in its tail; its rows never teach the gates' measured history. An attempt a remote
  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
  `Remote: bisect_remote` at a landing, below); a fallback's has none, and ends them with
  `Fallback: <why>` instead, the remote's own reason from its output, or `no reason printed`,
  which the output's `why` ends with too (600). Each round attempt
  records the tree it ran on (`Worktree:`) and a round check's the digest of its changed paths
  (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
  since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
  any is, with a `From: check, <seconds>s, ended <UTC time>` line where a gate's `Seconds:` and
  `Waited:` stand, so its time, already the builder's, is counted once. It satisfies a
  `round_check` round too, as a full attempt. Any change since to the code the round's gate judges
  (`build_hash()`, 644) voids it, but nothing in the change's own folder (its `plan.md`, `notes.md`
  and `checks.md` included, 656; a check recorded before 656, by its tree, voids for any path but
  the folder's `build/`, `runs/` and `decisions.md`); so does a file staged since, a later red `check`, a gate run since, or a new `[commands] check` on
  the base branch, and the gate then runs as it would have. What `snapshot` prints says which
  (`gate`). No landing or patch round's gate is ever taken from one. The check ran in the session
  that called it, so a variable that session set reached the host's command; the `From:` line says
  where the pass came from. `factory.py check` runs `check`, but where a round gate would run
  `round_remote` first, so does it when it pays by `check`'s own time (saying so on stderr), one
  agent slot held less its session's own, the remote's
  output printed and its exit returned: a pass is taken as a `Scope: round` attempt naming
  `round_remote`, with its `Changed:` digest, voided too by a new `round_remote`, and on its clean
  exit 75 `check` runs here as it would have. The landing's tip gate runs `check`, but
  for a change alone on the base whose round gate passed on the tree that lands, but for the
  register and its own folder (the base moved by the register alone, no conflict resolved, no
  `[commands] build` due, and no path outside the change folders untracked as the round ran,
  `Untracked:`, which a check reading `git ls-files` couldn't see): its gate is reused, a PASS with `Exit: reused` and a `Reused:` line
  naming the round attempt, and nothing runs, or, where that round ran `round_check` (or passed
  on `round_remote`), the base
  branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
  land_rest`). Without `land_rest`, a round check's gate is never reused. With `[commands]
  land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
  remainder, no bisect, no leak) runs that remote first when it pays, holding one agent slot at the landing's
  place in line, its exit deciding but for 75, on which `check` runs here in the same attempt on a
  gate's share; a `land_remote` pass covers the train as a `check` pass does, and lands
  `gate=full`. A red tip is bisected
  by prefix; with `[commands] bisect_check` on the base branch, each prefix below the red tip that
  no reuse settles runs it in `check`'s place, told the tip's red gate record by absolute path
  (`SDLC_RED_GATE`) and the red attempt (`SDLC_RED_ATTEMPT`); a `bisect_check` that reads failing
  test ids from that record runs the whole check when an id holds `<redacted>`, since run alone a
  half-hidden id matches nothing and would read as a pass; its attempt `Scope: bisect` with a
  `Bisects:` line naming that red from the change folders; with `[commands] bisect_remote` beside
  it, that remote runs first when it pays, told the same, its 75 falling back to `bisect_check`
  here, as `land_remote`'s does to `check`. A remote runs first only when it pays (575): where
  the step's local figure, the 90th percentile of its own command's last 20 `seconds` in the
  machine history by step, level and scope, is under `REMOTE_PAYS` (2) times its remote key's
  overhead, the median of the remote's last 20 runs' seconds less the `SDLC-REMOTE-CHECK:
  <seconds>` its output gave, the remote doesn't run and the local command runs here at once on a
  gate's share (`remote_pays()`), the attempt saying `Weighed: … so here` where `Remote:` would
  stand, with a `why`; a remote the rule chose says `Weighed: … so remote` right before its
  `Remote:` line. With fewer than 5 of either figure, the remote runs first as it would without
  the rule, and no `Weighed:` line is written. A remote's last `SDLC-REMOTE-WARN: <text>` line,
  any host's, is a signal for the person alone (602): `_held_run()` keeps its text, control
  characters dropped and cut to `WARNING_CUT` (300), in `REMOTE_WARNING` in the git common dir,
  which a later remote run ending without one removes (one that timed out leaves it); the gate's
  JSON carries it as `remote_warning`, `check` says it on stderr, and `status` shows it under
  `■ Machine`. It never changes a verdict, an exit or a record line. A bisect's red next to a green ejects
  the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,
  never the tip, a `TIP GATE:` or a `gate=` kind, and the new tip is gated by `check` (or
  `land_remote`). The loop
  says `train: gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a
  `REUSED GATE:` line. Its commit's `Sdlc-Landed:` line says what made the landing ask,
  `signals=<kind>,…|none|unknown` (817): the signal kinds of the reading that decided it, the
  question `land-check --asking` recorded for the person's yes (`LAND_SHOWN`'s `kinds`, which
  `train --begin` copies onto each change's entry) or autopilot's own `land-check`, passed as
  `train --begin --signals`; `none` for `by=auto`; `unknown`, with a fixed why in the body, where
  no reading was kept. Last comes how it was gated,
  `gate=full|reused|rest|train|pr|none`, for the retrospective's `gated` figures, as `signals=`
  is for its `signals` figures. Every landing
  gate, a reused or `land_rest` one too, first scans the folder of each change it covers, in its
  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
  number, a term in the main checkout's `.sdlc/terms.local`, and, in a record of what a command
  printed, a credential or a match of `[evidence] redact`), and every tracked file the landing
  adds or changes outside the folders for a term, read as its commit holds it (a symlink's
  target as git stores it) and as the working tree does, since a remote gate runs where the terms
  aren't: a hit is a red gate with nothing run (`Exit: leak`), naming each file and line, never
  the text. `factory.py defuse NNN` rewrites a folder's lines; a term in the change's code or
  docs is its builder's to take out. A red gate, or one that
  changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
  red gate stops the change for you. Light runs are gated like full ones. The gate's command
  can't be changed by the change, but the script it runs (a `check.sh`) is in the change's tree:
  list it in `[review] sensitive` to have an edit to it reviewed at the full depth and named at
  ship.
- **Records the script vouches for.** Before it writes a gate, build or accept record
  (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
  `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
  no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
  on it, the train stops before copying from it, reuses no round gate or build from it, a hand
  gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
  again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
  a run starts, before any agent runs, and the change's own issue when someone filed it for its
  seed, which `closes:` never names (585): as `open-seed` and autopilot open the change, and for
  one opened by hand at `start` or its first agent run, where `sdlc.py closes` reads it as
  `filed`, or as `filed_unread` because its filer closed it already, so its filer closing it, then
  or later, lifts nothing; what a change closes
  is those records and the intent's `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
  carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
  and Write tools, which work in the change's worktree; it does not protect against a shell
  command that can reach the git common dir, which could append to the ledger itself.
- **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
  explains the model, how to read the board's strip and the waits, and the tuning; the bullets
  here state the rules. Every heavy step the factory starts, from every worktree, takes a weight
  from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
  before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
  three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key
  is no longer read: `[machine] slots` replaces it, and `config` names a line that still sets it); a
  `precheck` or `accept` the same; an agent one slot
  (a UI reviewer two). Agents hold per command by default: an agent's slot is taken by each Bash
  call its session runs, but for a slot-free read or a remote check, for as long as it runs, not by the session while
  it thinks (*Per-command slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
  slot 0, the one gate turn, and takes the rest of its weight from any slot, so a second such gate
  waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents
  hold only the top of the pool, the **agents' room**, the pool less a gate's weight plus one, so a
  `check` an agent runs, which counts the slot its session (or, per command, the command that runs
  it) holds, always finds room. The one exception is the **wide room**, every slot but the gate
  turn (17 of 18): where the base branch names both `[commands] round_check` and `round_remote`,
  so round gates run remotely first and the slots below the agents' room mostly sit idle, an
  agent's `small` command may take it. A `small` command never runs a check inside it, so it never
  waits on one while holding its slot; every other agent hold (a whole session, a `suite`
  command, a remote gate, a UI reviewer's screenshots) keeps the agents' room, and the
  guarantee holds for each hold that may wait. While a gate or an accept waits in the queue, no
  `small` command takes a slot below the agents' room, so a local gate (a fallback, an accept, a
  hand gate) waits only for the commands already running there. `status` and the board's
  legend name both rooms: `agents 6 of 6, small commands 9 of 17`. A full pool never fails a step: it waits its turn, printing
  `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
  its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
  for the retrospective's gate figures, and an agent's cost row and a precheck's ready wait start
  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
  records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the
  train; a `check` exits 1, an agent session (or a UI review's screenshots) reports a problem naming
  the machine's slots, and a `precheck` or `accept` refuses, these three leaving no record. An
  agent's command, per command, is the one exception: it prints nothing of its wait and gives up
  after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
  pool, waiting at most 30 minutes; its ticket says why it waits (`slots` or `memory`), and while
  it runs it keeps a hold in the factory's shape, so the hand gate's hold counts on the board's
  machine strip in `used`, as a factory gate's does. Each step runs with `SDLC_CPUS`, its share of the machine: the
  usable cores times its weight over the pool, at least 1, which a check may read
  (`pytest -n "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore, and which the agents that run
  commands are asked to keep within. A step also waits out memory pressure before it takes its
  slots, printing `NNN-slug: waiting for memory (the machine reports memory pressure)` once, on the
  same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
  and a landing's stops the train naming memory. A machine with no reading never waits.
  Those weights are the ceiling and the fallback; a step is admitted by **measured fit** where it
  can be. Every measured block appends the cores it used (its CPU seconds over its wall seconds) to
  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
  and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
  from a `small` one, `command_kind()`), whether or not the change has a `runs/` (a gate's or
  `check`'s row also keeps its command's own `seconds` and its `scope`, and a remote's its `remote`
  key and `overhead`, which fit never reads: 575, above); a block that held under 2
  seconds (a command that never started, an instant failure) adds none, so it can't pull its
  step's measure down, but for an `accept` or `precheck` whose every check ran and gave an exit,
  passed or failed, so a host's quick checks are admitted by what they use. A step whose step and
  level have
  5 runs there, on a machine that gives a CPU reading (the load average, and on Linux CPU pressure
  from `/proc/pressure/cpu` as a veto), takes only the slots the 90th percentile of its last 20
  runs needs, never more than its fixed weight, and starts once that many cores fit under the
  usable cores beside what the other live steps use (the larger of the load and the cores their
  holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting
  for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)` once, and past it gives up as a slot wait
  does. A step alone in the pool never waits on cores unless a step ahead of it in line is waiting
  for them, nor does a check inside an agent's session (its session, or per command the command that runs
  it, holds a slot for it), and the
  cores a step ahead in line waits for count as in use for every step behind it, so a light step
  never overtakes a heavy one on CPU. A gate admitted by fit takes no turn: its cores already
  bound it, so two gates whose cores fit together run at once; it
  takes the slots past the turns first, as an accept does, and a check inside an agent's session
  keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so a gate
  on its fixed weight never starts ahead of it. A check inside an
  agent's session is the exception: no step ahead that waits for cores holds anything back from it,
  since the session waiting on the check may hold the very cores that step waits for. With no history, too
  little, no reading (Windows has none) or a reading that fails, even mid-wait, it falls back to
  its fixed weight exactly as before; one that falls back mid-wait says so once, with its new slot
  count, where it said it was waiting. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
  given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
  and the hand gate always takes a gate's fixed weight.
- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
  session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
  nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
  Bash tool uses, so a `cd` still carries to the next call. A piped call also has its final
  pipeline's stage exits recorded, by a capture after the command, one line for each captured
  run (its key alone when the capture never ran) in the session's stage file
  (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper and any run's scratch file
  beside it), which changes nothing the command does and sets no shell option (*Shown, not
  said*). A **slot-free read** is the exception: it
  runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
  call whose every simple command is on the read-only list a landing keeps for acceptance checks
  (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
  `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
  `ls`, run in the session's checkout and naming no path outside the folder it runs in but a
  regular file (`_outside_file()`): `cat /tmp/<log> | tail -5` is free, while a path under `/dev`,
  `/proc` or `/sys`, a FIFO, a socket, a directory, a path that doesn't exist or one starting `~`
  outside it holds, and the acceptance checks' list itself stays as strict. One command off the
  list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole call
  holds its slot. It changes no permission: the rules have already decided the call. Anything
  else the harness runs that way
  (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
  nothing while it thinks. So a gate waits only behind commands that are running, never behind a
  session thinking. Admitted by measured fit, a command reserves what commands of its own size have
  used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
  or `-n` above 1) what full runs used, any other command what small ones used, about a core. A
  **remote check** (a `check.sh` given `--remote`, or `factory.py check` where the base branch
  names `round_check` and `round_remote`) runs as a slot-free read does, holding nothing and told
  of no weight (664): `factory.py check` holds its own slot for the remote leg, as a gate's remote
  does, and runs here only under a gate's hold of its own, which declares the cores it uses, and
  `check.sh --remote` runs nothing heavy here, a fallback being the agent's next call. Where
  the base branch's round gates run remotely first, a `small` command, and no other, may take the
  wide room (*One machine budget*, above). Bash permission rules match the agent's own command, not the wrapper, as seen on
  Claude Code 2.1.346: a recorded capture (`tests/fixtures/shell-prefix/permissions.json`) shows
  an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash
  `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
  capture shows. A newer `claude` holds per command on the same reading, and the session audit
  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
  otherwise. Nothing checks the reading on a newer `claude` by itself, so the factory says so:
  each per-command session records the `claude` it ran under in
  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
  while that is newer than the newest one rechecked (`RULES_MATCH_CONFIRMED`, 2.1.346), `start`'s
  `warnings` and `status`, under `■ Machine`, each say so in one line, and `agent`'s `note` says it
  once a version, at the first exit under it (the file's `told`). The holds
  behave as before and nothing is refused. Rechecking is a person's step: in an empty scratch
  folder, run a nested `claude -p --output-format stream-json --verbose --setting-sources ''
  --strict-mcp-config --permission-prompts none --permission-mode <mode>` session, once under
  `default` and once under `bypassPermissions`, its `--settings` holding allow
  `Bash(touch sdlc-allowed:*)`, deny `Bash(touch sdlc-denied:*)` and ask
  `Bash(touch sdlc-asked:*)`, and `CLAUDE_CODE_SHELL_PREFIX` naming a script that appends its
  argument to a log and then runs it; ask it to run `touch sdlc-allowed`, `touch sdlc-denied`,
  `touch sdlc-asked` and `touch sdlc-plain`, one Bash call each. Record, for each mode and
  command, whether its script reached the log (`ran`) and whether the result event's
  `permission_denials` listed it (`refused`), in `tests/fixtures/shell-prefix/permissions.json`
  with the `claude` version and the date. Where the plugin's tests still read it as matching the
  agent's own command, raise `RULES_MATCH_CONFIRMED` to that version in `sdlc`'s
  `scripts/run_records.py`; where they don't, the reading has changed and per-command holds need a
  change of their own. A host's `deny`
  and `ask` Bash rules still hold the session whole, whatever the finding, so a later `claude`
  that matched the wrapper could never unbind one. A Bash call with a heredoc or a `<` of its own
  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
  exits 75, with one line on stderr naming the machine's slots or memory. A reviewer whose every
  command exited so, or one that did and whose reply opens `UNRUN:`, gave no verdict on the
  build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
  its reask) runs under a whole-session hold, waiting for an agent's weight and holding it, so
  none of its commands can be refused for room (419). And the session's Bash
  timeouts (`BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`, the host's own or the tool's
  defaults) are raised by those 5 minutes, so a command never has less time to run. A call's own
  timeout, which the model sets on the call, is raised by the wait too: the session is started
  with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its
  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
  raises the call's `timeout` by those 5 minutes, capped at the raised `BASH_MAX_TIMEOUT_MS`,
  changes nothing else and decides no permission. A UI reviewer
  takes its two slots around its screenshots alone. The session holds its slot whole, as before,
  wherever this can't be relied on: on Windows; where the host set a `CLAUDE_CODE_SHELL_PREFIX` of
  its own, in the environment or in any settings file's `env`; where the base branch's `mode` is
  neither `bypassPermissions` nor `auto`; where any settings file the session reads (the user's,
  the project's, from a linked worktree the main checkout's, or a managed one) holds a Bash
  `deny` or `ask` rule, or has rules that can't be known (no JSON object, or permission lists of
  another shape); with a `claude` older than 2.1.346; or once a session's audit found a Bash call
  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
  `claude` version, and `agent` says so in a `note`. A newer `claude` tries
  again; deleting the file does too. With no pool, neither way holds anything.
  `docs/REFERENCE.md`, *The machine's share*.
- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session or, per
  command, an agent's command, a UI review's screenshots) leaves a
  ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
  and the line is ordered by level first: `land` (every `gate --land`, with or without `--build`, a
  landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
  gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
  may take, up to its weight, so light steps never starve a heavy one, and one that could take none
  of them claims nothing, so no step waits behind one that couldn't start. Within a level, the
  change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
  longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
  steps however many changes wait on them, and still behind every landing's step. Nothing pre-empts
  a step already running, a step gone (its ticket's lock free) is skipped and cleared, and memory
  pressure holds the head of the line as it holds any step; a step behind the head that finds a slot
  of its own free reads memory too, and waits on memory, not on a slot, while the machine reports
  pressure. A waiting step prints its place after its waiting line, and again when the place or the
  level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it;
  waited 40s)`. A waiting step writes why into its ticket each time the reason changes: `slots`
  while the slots it needs aren't free, `memory` while they are but the machine reports pressure,
  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores reserved`). A step
  admitted by fit waits in line at its fit weight; a reading that fails rewrites its ticket to its
  fixed weight. The order is never changed: a step reads the cores where it reads memory.
  Beside its cause each poll writes which wait it is, with its numbers and who holds it up:
  `deciding` before its first check; for the slots, the gates' turn held, `behind` a step ahead
  in line (whatever memory and cores say), the room or the pool full, or too few free; for memory,
  the factory's own, from outside, or whose can't be read; for cores, `cores booked` by other
  holds, CPU busy or stalled, or behind a step waiting for cores. A ticket also names its step
  (a round check, a landing gate, the `fallback` after a remote's exit 75, a review's session …),
  and an `urgent` one says whether the person marked it or it aged.
  `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight, step and which
  wait it is with it, and the board shows it in the Gate queue part of its Machine strip, a row a
  step, and on each waiting change's card. A ticket from an older writer shows its cause's words.
  `MACHINE.md`, *Which wait it is*.
  Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
  and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
  `sdlc-factory-machine-reading.json`, both in the git common dir, with, from a step admitted by
  measured fit, the CPU reading it last took (the 1-minute `load`, the usable `cores` and whether
  CPU PSI said `stalled`; a step admitted by its fixed weight reads and keeps none), and memory
  wanted and has, in bytes, with their parts (`mem_wanted`, `mem_has`, `mem_parts`, and on macOS
  `mem_critical`), which nothing waits on: the Machine part of the board's
  strip shows from them a meter of the pool's slots, each booked cell coloured by the kind of step
  holding it, and how many are in use, by kind of step and by measured fit or fixed weight (each
  hold says how it was admitted, and the cores it declares; `sdlc.py status` prints the same as
  its `Machine` line while any step holds slots), and the last reading as two ratios on one line,
  `cpu <r>× · mem <r>×`, each wanted over has and each only when read, with one bar under the
  meter, as wide as it, filled by whichever binds (`MACHINE.md`, *Reading what you see*). Its
  third part, Waiting on others, lists each change that waits
  on another (`018 waits on 005`, then why: `paused · starts when they land` for a build held on
  an approving yes, `paused · asks when they land` for any other hold, `lands after` for a
  `depends_on:` alone). Only the
  factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
  an agent session or, per command, an agent's command, a UI review's screenshots), in a change
  whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
  slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
  (`memory`), and whether it took its slots (`took`, `false` for a
  wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
  `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
  this changes when a step starts: a record that can't be written is left unwritten.
  Every step with a change folder, whether it waited or not, also adds a row to the change's
  `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: what it used, its children's CPU seconds and
  their peak memory over its wall time, from the operating system's own accounting
  (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
  and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
  bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
  the largest single process's, never a sum across workers, and an agent session's row covers the
  commands it ran. Per command, each Bash call but a slot-free read or a remote check adds a `command` row
  and a UI review's screenshots a
  `shots` row, a remote gate (`round_remote`, `land_remote`, `bisect_remote`) a `remote-gate`
  row (never a `gate` one, so it never
  sizes a gate that runs here), and the session's own `agent` row records weight 0, with the weight its commands
  take as the weight its caller held; its CPU still includes its commands', which their rows count
  again. Where the platform has no such accounting (Windows) no row is written, nor in
  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close
  sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
  used against the share given and the slots held: the evidence for sizing `[machine] slots`.
  Close also leaves the spans of its `gate`, `check` and `remote-gate` rows out of `idle_stall`,
  and reads `runs/held.md`'s `SINCE:` and `RELEASED:` into `idle_hold`.
  To put a change's waiting steps (its gates and agent sessions, or per command its agents'
  commands) ahead of other changes' `normal`
  ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the
  same with `--clear` added to take the mark away:

  ```bash
  uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
  ```

  `<factory>` is this plugin's folder. With the marketplace registered from a clone, it is the
  `Read from:` path on the `sdlc-factory` row of `claude plugin list` (`plugins/factory` in the
  clone). Installed from GitHub, it is `~/.claude/plugins/cache/sdlc/sdlc-factory/<version>/`. The
  mark is kept in the git common dir, never in a tree. It is the
  person's alone, and it is refused under autopilot.
- **Parked on a host resource, with a deadline.** A host whose check needs something one change
  at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
  base branch, and have the check exit with that code, printing any of `SDLC-BUSY-RESOURCE:`,
  `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:` (a UTC time, `YYYY-MM-DDTHH:MM:SSZ`, or whole
  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md` until
  a retry, with a deadline `[park] deadline` minutes after the first busy answer. `verdicts` names
  `parked` until the retry, `gate` from it, and a `stop` whose way is `parked` from the deadline,
  naming the holder; the supervisor waits with `factory.py park NNN --wait` in the background, and
  autopilot waits in the loop, the change keeping its place. A busy answer from a check that
  changed the tree is a red attempt (`Tree: changed`), never a park. Which resources exist and how
  they are locked stay the host's: the plugin learns only "busy, until". A host that never sets
  `[park] exit` sees no change. The retry, the deadline, what ends a park and a busy landing gate
  are `scripts/parking.py`'s docstring.
- **Parked under memory held outside the factory.** When the kernel reports memory pressure, the
  machine's reading also records what the factory's own steps hold and the largest process
  outside them. If freeing everything the factory holds would still leave more wanted than the
  machine has, and that one process holds more than the whole factory, a build step's `agent`
  starts no session: it parks the change (`PARKED: agent`, on `memory held outside the factory`)
  with the base branch's `[park]` retry and deadline, prints `parked` and exits 0, and the run
  resumes through the same `park --wait` and `verdicts`. Pressure the factory's own steps account
  for keeps today's waits. A reviewer whose commands were all refused for memory held outside
  gets one fresh review (`<role> <round> outside` in `runs/mended`) instead of spending its mend.
  `/sdlc:status`'s Machine section and the board's strip name the process and its size while the
  pressure holds; the name stays in the git common dir's reading, never in a committed file.
- **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
  the reviewers read the gate's record rather than run the suite again. A full run an agent still
  wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
  check` in the change's worktree, holding a gate's weight in the machine's pool less what the
  agent's own session (or, per command, the command that runs it) holds, its output and exit the
  command's; where a round gate would run `[commands] round_remote` first, so does it, when it
  pays, holding
  an agent's weight less the same, and runs `check` here only on the remote's clean exit 75.
  Once it ends, the script adds one row to the records ledger: its verdict by the gate's own
  rule, the tree it ran on, the code it ran on (`build_hash()`) and its scope. A green one with
  no code edited since is taken as the round's gate (`From: check`, above), so a run made once the
  code is done costs no second one; and a `check` on code that such a check, or the round's own
  gate, already passed runs nothing, exits 0 and says why on stderr, writing no row (656).
- **Proved before it is handed back.** Before each report the builder breaks the code each new
  requirement's test covers, sees that test fail on its assertion, puts the code back and runs it
  green again, citing only the green run; and it `git grep`s the docs for every count or list its
  diff changed and brings each one in line. A test that couldn't fail, and a doc whose list went
  stale, are found by the builder, not by a review a round later. `agents/builder.md`, *Prove it
  can fail* and *The lists your docs restate*.
- **Weighed before reworked.** After each round with a `CHANGES` verdict, the `arbiter` weighs
  every `- CHANGE:` against the code and keeps or drops it, with why. The builder reworks only what
  it keeps; `/sdlc:ship` shows what it dropped.
- **Checks written to run unattended.** After every builder report, `factory.py snapshot` also
  records the acceptance checks the read-only list refuses, but one naming `"$SDLC_BASE"`, in
  `build/round-<N>.off-list.md`. The loop's `fix` sends them to the builder once a check, before
  the gate, to rewrite in a shape the list passes or say in its report why none can; a check still
  off the list after that is held by the precheck for the person, as before.
- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
  the build left, so a reviewer back for round 2 reads the paths the rework changed and the kept
  changes, never raises a settled point again, and files a problem in code the change didn't
  touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may
  open with its pass (`[correctness]`, `[contract]`, `[cost]` or `[context]`; without one, the
  security reviewer's is contract and every other's correctness), and the code, security and test
  reviewers list their nits as `- NIT:` lines under `## Notes`, never verified, each weighed
  `{<theme> <cost> <value>}` by the process doc's rubric. The script disposes of each by its
  weights: an `S` with `med` value goes to the builder with a rework that runs anyway (never one
  of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
  recorded. Each reviewer back for a later round is named the nits it raised before, to raise
  again word for word any still true, and a role's nits are filed from its last round only: one
  a later round of its review doesn't raise again is taken as fixed (or as reworded, when a later
  nit names its path), whatever its weights. One whose `F<n>` in `findings.md` the person's
  words for a patch round that ended done name is taken as fixed by that round
  (`patch_fixed_nits()`), unless it was carried to `notes.md`. Of what is left, an `S` or `M` of
  `med` value is filed at landing, five a change at most, and one of `low` value is only
  recorded.
- **An answer's round reads what the answer changed.** When `agent --task decided` writes a
  round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
  report's hash, vouched by the records ledger), and adds to it for each answer after. Such a
  round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
  the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
  `[ui] paths`: never security, and each is told the answer and those paths. The run's whole list
  returns, its `why` in `verdicts`' `answered`, whenever the record is missing, unvouched or no
  longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
  `N-1` isn't settled in this run or kept a change, the delta touches a `[review] sensitive`
  path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
  round, a fresh build, is always reviewed in full. The run's depth and rounds never change.
- **At the cap, step back.** When the rounds run out with changes still kept, the approver must
  ESCALATE and say, under `## Reconsider the approach`, what kept coming back.
- **Stop early when a round can't help.** A run goes to the approver with rounds still left when
  the arbiter keeps the same change, word for word, two rounds running (`stuck`; reviewers raise
  an undone kept change again in its own words so the script can tell), or when the builder's
  report says a requirement can't be tested (`- UNTESTABLE: R<n>: <why>`, `untestable`; `none` or
  `n/a` there is no requirement), once its round is reviewed. The approver is told which, and must
  ESCALATE, naming under `## Reconsider the approach` the next step it would take: a requirement to
  rewrite, a model to try, or an approach to change. A restart or an upgrade starts the count
  afresh. A Tier 2 requirement the builder finds untestable in the round it was started for
  escalates nothing yet: it asks you first (the next bullet).
- **A requirement no run can prove is asked, in round 1.** A Tier 2 builder that finds a
  requirement no test the repo can run could show raises a blocking decision whose first option is
  `move R<n> to Verification` and second `keep R<n>`, and writes no `- UNTESTABLE:` line for it.
  If your answer starts `move R<n> to Verification`, `verdicts` names `move`, and `factory.py move`
  makes one fixed edit to `spec.md`: the requirement's text becomes `Moved to Verification by
  D<k>`, its number kept, and its words go to the end of `## Verification` as yours to check. No
  agent edits the approved spec, and autopilot never answers a move. The builder is then resumed
  with your answer. `keep R<n>`, a later round's untestable requirement, and a Tier 1's still go
  to the approver and escalate as above; a `- UNTESTABLE:` line for a requirement already moved
  stops nothing.
- **A step only a person can take waits for the landing.** An upload, a value typed in by hand, an
  approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
  `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
  build`) needs done before it runs, such as an admin-only deploy that makes the tables it reads,
  is marked `- PERSON: [before build] <step>`: `decisions` files it as a blocking line,
  `Before the slow gate: <step>`, its options `done` and `not needed`, so the build stops at
  `decide` and asks you then, not the train at its tip; autopilot never answers it, and a step you
  answer `done` or `not needed` leaves the landing's list and is never an answer the build
  doesn't follow, so it asks for no patch round; one answered in your own words is built as a
  direction. Any other step stops nothing: a round with kept
  changes and rounds left reworks, `verdicts` lists the run's steps as `person` (its builder
  reports since its restart or upgrade, each once), and the approver is told of them. `land-check`
  shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
  and the question's details add `its person's steps run or confirmed by you as shown`: you run or confirm
  each before answering, and `leave one out` covers one you couldn't. A step is a signal, so the
  batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
  the train loop ever runs one. A Tier 2's first-round `move`/`keep` question still comes first.
- **An ESCALATE can go back.** `/sdlc-factory:build NNN` on an escalated change at `stage: test`
  asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart`
  keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets
  `stage: build`. A fresh builder rebuilds from round R told the approver's reasons, and the new
  run is gated, reviewed and decided like any, its round limit and gate fixes counted from R. A
  READY decision never goes back: it is ship's.
- **A Tier 1 that needs a spec is upgraded, once.** When the builder finds a Tier 1 change bigger
  than its Approach, it raises a blocking decision offering `upgrade to Tier 2`. If your answer
  starts with those words, `verdicts` names `upgrade`, and `factory.py upgrade` writes
  `build/round-<P>.upgraded.md` and has `sdlc`'s own `sdlc.py upgrade` set `tier: 2` and `stage:
  plan` and scaffold `spec.md` where it is missing, keeping a plan the builder wrote and scaffolding
  none. `verdicts` then names `spec`: the spec-writer drafts it, told the upgrade and that the build
  so far is in the worktree, and the run asks you to approve it as its WAIT's question does, before
  anything builds on it. The builder that raised it is then resumed for round P and builds to the
  approved spec. Round P is gated, reviewed against the spec and decided like any, its round limit
  counted from P. Nothing is moved by hand. A change is upgraded once and never back, and `fresh`
  holds an upgraded run where it is.
- **Shown, not said.** Working, high-quality code matters more than a step that adds nothing to
  it: proof of a claim is welcome, and never required, since proof is neither necessary nor
  sufficient for working code. So the script shows what ran rather than asking an agent to prove
  it. After each run, `agent` writes every shell call the session ran, from its own stream, into
  the reply's evidence record (`build/round-<N>.evidence.md` and its kin), credentials redacted and
  vouched for in the records ledger: each command, its exit, its pipe's stage exits when recorded,
  and its output's last lines. The record is written for the reviewers and you. A builder report,
  a resolver report and a behaviour check each end with `## Evidence` saying in prose what was run
  and what it showed, which the script never parses; the code and test reviewers and the approver
  read the record beside it, and a claim it contradicts is their finding, never a stop. The record
  stops a report only when it can't be trusted (none written, or one the script didn't write) or
  shows its session ran nothing (`evidence_problems()`): a behaviour check's latest run, or any of
  a builder's runs, must hold a command that started and gave an exit, whatever the exit. The rules
  are `scripts/evidence.py`'s docstring.
  A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
  that tool instead: each agent that runs commands lists both, the record reads both alike, and
  close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
  decision that follows prose is read where it stands (`opening()`). A reply
  whose session ran nothing or whose record can't be trusted, or holding answers the script can't
  read (verdict or decision lines that
  disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
  answers in another shape), goes back to the agent that wrote it once a round, a
  landing round included, and its new reply is written over the old; a second stops the run.
  `agent` files the last of a session's replies that holds its answer, so a background task's
  notice answered after a verdict never replaces it; when none holds it, a builder's or
  resolver's report its session wrote to the target itself, with its `## Evidence`, is filed in
  place of a closing message pointing at it (`own_report()`). The gate
  itself is the script's, so "the gate passes" is never taken on an agent's word.
- **Depth follows risk.** With `[review] sensitive` set in the base branch's
  `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
  one touching any runs the full depth, and a run never lightens. With no list, every run is full.
  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
  either tier, the check a light change's landing runs again, only when the full depth runs it:
  a light round runs the code and behaviour reviewers, and the light depth runs no test reviewer
  at either tier, since it caught nothing there (651). The tier never picks the depth. **The
  builder lays out the panel.** With `[light] reviewers` unset, the run's first builder report
  (a restart's or an upgrade's first round, for its run) may leave out the reviewers added to
  `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
  light rounds then run without them. The script writes the lines into a vouched
  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
  a later report's lines, a run at the full depth, and a skip of `code`, of any reviewer a set
  `[light] reviewers` lists, or of `docs`, `ui` and `ux`, which join by their own rules, change
  nothing, a line whose reason starts with `none` or `n/a` skips nothing, and a list that won't
  read leaves the whole panel. The build question names what can be
  skipped, the board's review step and the landing's question name each skip with its reason,
  and a resolved conflict's landing round runs the panel before skips. A light run whose last
  light round keeps changes only to docs (files the docs
  reviewer reads, from the base branch's `[docs]`) gets one docs-only round, when
  `[light] rounds` is below `rounds`. That round is one more rework, gated as usual and reviewed
  by the docs reviewer alone, and it stays light. A run whose last light round keeps any change
  to code, tests or the change's folder exhausts as before, and so does a run whose docs round
  keeps a change. A docs round that strays past the docs turns the run full, and the full depth
  reviews it. `max_runs` already counts that round.
- **A trial: `/code-review` beside our code reviewer (769), while `[trial] code-review` is on.**
  A change's first review round at the full depth is taken into the trial once, by the first
  `verdicts --record` or `agent --task review` of round 1, never under autopilot, at the light
  depth, in a later round, a landing round or a patch round. There our code reviewer and the
  arbiter run on Opus at `medium`, and once `code.md` is filed `verdicts` names `code-review` in
  `missing`: Claude Code's `/code-review medium` on Opus, in a scratch clone of the change with no
  remote and none of its reviews, its edit tools, `git commit`, `git push` and `gh` denied. The
  round isn't complete until it has replied or been left. A failed attempt is retried once, then
  the round goes on without it; nothing about it stops the change. Its findings join `code`'s,
  sorted so their ids say nothing of who raised them, and the arbiter, its file tools denied the
  files that name the source, marks each `important`, `minor`, `false`, `spec` (true, but against
  the spec) or `same` as another: only `important` is reworked, and `minor` and `spec` go to
  `notes.md`. It writes `runs/trial.md`, `runs/trial-reply.md` and `runs/trial.diff`, and ends by
  itself after 30 counted changes or $150 of its own spend. `factory.py trial` shows each
  reviewer's figures from the records, and its rule's result only then; `trial --sample` prints
  the blind sample to judge first. The blindness is what the arbiter is given, not a wall: a
  shell can read the files, and a writing style can be recognised. You decide what stays.

### The loop's states

Every step `verdicts` can name (`STEPS` in `factory.py`), the stage the change is at, what moves it
on, and what bounds the wait, so no state waits forever. An agent step is bounded by
`AGENT_TIMEOUT` (3 hours a session), or sooner by your `stop` (*Mechanism*); a state that waits on
you shows in Needs you on the board and in `/sdlc:status`.

| Step | Stage | What moves it on | Bound |
| --- | --- | --- | --- |
| `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
| `gate` | `build` | the gate's attempt, green, red, or a busy answer that parks it | `GATE_TIMEOUT` (30 minutes) plus `SLOT_WAIT` (an hour) |
| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop`; it also answers the round's checks off the read-only list, before the gate, once a check | `AGENT_TIMEOUT`, twice a round |
| `review` | `build` | every reviewer's reply for the round | `AGENT_TIMEOUT`, the reviewers together |
| `arbitrate` | `build` | the arbiter's `verified.md` | `AGENT_TIMEOUT` |
| `rework` | `build` | the builder's report for the next round | `AGENT_TIMEOUT`, and the round limit |
| `approve` | `build` | the approver's `decision.md` | `AGENT_TIMEOUT` |
| `decide` | `build` | your answer to a blocking decision, in `decisions.md` | you |
| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
| `amend` | `build` | `factory.py amend`, run on your `add a requirement: <words>` answer, then the builder resumed with it | you |
| `rewrite` | `build` | `factory.py rewrite`, run on your `change R<n> to: <words>` or `drop R<n>` answer, then the builder resumed with it | you |
| `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
| `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again when it edits a landable path | `AGENT_TIMEOUT` |
| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an attempt recorded either way on the build as it stands, one that ran out of time as timed out | each check's own run; the loop names it until an attempt is recorded |
| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `shipped` or `dropped` | the next step taken: the loop names it until it runs |
| `done` | `test` | nothing: the run has handed the change back | terminal |
| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, whose yes asks that agent once more in a fresh session (a paid run); `hand` once the reask is used too, ship it by hand; `parked` past a park's deadline, free what it waits on and rerun; `rerun` otherwise, fix the cause and rerun, or ship it by hand, a session you stopped among them, whose rerun's yes runs that step again | you; a mend or a reask, `AGENT_TIMEOUT`; one mend and one reask a role a round |

A builder report written after the approver's decision is a `stop` too, at `stage: build` or
`stage: test`: it names that `build/round-<N>.md`, which no gate or reviewer has read, and its way
out is `/sdlc:ship <NNN>`, which reviews the change afresh. Never `handback` or `done` on it.

### The patch round

An answer you give at `stage: test`, through `/sdlc-factory:decide`, is one no builder was sent,
and a change its landing review kept changes in, or that carries a fix from an earlier landing,
waits on code no one has written. Each is **unbuilt**: an answer no builder report says
`- BUILT: D<n>` for since it was raised (or, for a run from before that rule, no builder was sent
in the loop), a kept landing line no done patch round has named, a carried fix no done patch round
made, and a settled call you overturned (`  - OVERTURNED:` under it) until a done patch round sent
it says `- BUILT: D<n>`, since the loop's builds followed the approver's call. A default you
answered the other way, whoever raised it, is the same: a `- BUILT: D<n>` line may say the default
was built, so only a builder the record shows had your answer clears it, one the loop sent it to,
a done patch round sent it, or, after a restart whose record names it, a round of the rebuild.
`ask`, `/sdlc:status` and the board name them (`build answers D<n>`, the card's
`Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
holding one never approves itself, and the way on is `/sdlc-factory:build NNN`.

A patch round is `running` from `patch` until `patch-verdicts --record` ends it `done` or
`stopped`, and a change lands clear only with none, or a done one. While it runs the landing's
first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
its session ended`, a wait and never a stop, so no batch holding it approves itself.

On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
always for a READY (with nothing to build, your words are the round's, `yes, <words>`), for an
ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
and at `stage: shipped` for a change a train put back. While a landing train still has the change
to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it
first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
preview name each answer with your words for it, each kept line, a carried fix and the round's gate
and review. After your yes, `patch` records what the round is sent and the tree it opens on,
`build/patch-<k>.ask.md`,
then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
branch's `round_check` gates the round's own paths, and its diff is reviewed only when it touches
a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it
builds (each kept line's role, and the role whose line each answer answers), with the security
reviewer added on a sensitive path while the run's panel holds it, or the run's full panel when
none did (your words alone, a carried fix, a builder's or an approver's question); a round that
changes nothing outside the change folders is never reviewed (651). Then
`patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
stop the round, and the next one offers them as kept. A kept line is offered to every round until
one that names it is done, so the round after one that stopped may find some already built, and
its report says so. No approver runs either: `decision.md`,
`spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
commit takes them in. A reviewed round clears only the paths it changed, and only where it opened
on content a review had read: a path edited by hand, or by an unreviewed round, before it stays
in the signal, since its reviewers read only what it changed. The landing then commits the patch with the rest
of the change, or, for a change a train put back, amends it into the landing commit. A round
done before its first landing goes into that landing's own commit, with its `Patched
(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
the train stacks it next. A round is in the commit only once that commit holds its record, so an
amend git refused, or one cut short, is made by the next `land`. A file untracked outside the change
folders as a round opened, which neither the build nor an earlier round wrote, is refused by name
at the landing, as it is with no patch round. One the round changed is named apart at a first
landing, to be staged with `git add` to land it with the round's edit, where the question names it
changed since its last review, or moved out of the worktree to leave it out; each reviewer's reply counts only for the build it
read, so an edit after it asks for that review again. On a change a train put back, an edit
outside its folder, staged or not, that none of its done rounds made (one there before the round
opened, one made after it ended, or with no round at all) is named by `land-check` and the
landing's question, so the batch never passes itself, named again in the landing's words as a
round opens, and refused by name by `land`, the train's first step for the change and `land
--patched`, before anything is committed, stacked or gated, since an amend commits whatever is
staged. Remove it and the same yes lands the change; an edit meant to land goes in through a patch
round. A file there before a round opened that the round changed is named apart, to be copied
outside the worktree and removed before the next patch round opens, for that round to add it
back, or left out, since removing it alone would throw the round's edit away; a round that opens
with the file still there counts it as there before it too. A first landing answers an edit made after the build or
a round ended otherwise: it takes it in, since its question names it changed since its last
review before the yes. What a round made is read
from its own records, never from the worktree as it stands later: the paths that differ between
the tree it opened on and its end tree, the tree its done record names. A path it changed that
changed after it ended is named with the round and its end tree, to be put back as that round
left it, never removed, which would throw the round's own edit away too; a path two rounds both
changed lands with the later. A round that stopped leaves its edits where they are, and the next
round that opens on them unchanged and ends done takes in the edits still uncommitted, whether
it changed those files or not, so an amend cut short takes in the same edits when it runs again; they land with it, named as changed since its last review, since no review read
them. An edit that changed between the stop and that round's opening, or a stop with no tree, is
refused as any other. A round recorded before its end tree was written reads as it did, from its
opening tree to the worktree now, and a tree git can no longer read leaves the reading unread, so
the batch is never clear: `land-check` names it at a change's first landing as on a put-back.

<!-- patch steps -->

| Step | What moves it on | Bound |
| --- | --- | --- |
| `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
| `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote it (`<role>.build` holds both) | the longer of `GATE_TIMEOUT` plus `SLOT_WAIT` and `AGENT_TIMEOUT` |
| `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
| `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due, each counted only for the build its session read and as `agent` wrote it (`<role>.build`) | `AGENT_TIMEOUT`, the reviewers together |
| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) | `AGENT_TIMEOUT` |
| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given, or of a train round's `verified.md` that won't (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
| `done` | nothing: `patch-verdicts --record` wrote its done record, its snapshot and `DONE-TREE:`, the worktree's tree as it ended, refusing the `done` where git can't write it (a train's round, its arbiter's kept lines too, and a pair's upper round `GATE: tip`, never gated but at the tip) | terminal |
| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, a report still missing a `- BUILT:` line after its mend, an agent's edit of `decisions.md` or `spec.md`, a record the script didn't write, or, a train's round, a loop or a term the landing didn't show; written as `build/patch-<k>.stop.md` with `STOP-TREE:`, the worktree's tree as it stopped, and the round's snapshot, each when it can be taken, for the landing to tell what the round wrote from a file added after it and for the next done round to take its edits in | you |

<!-- patch steps -->

## Decisions that are yours

An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the
options and its recommendation, each option under its line with its pros and cons and why the
agent chose its own:

```
- DECISION: [default] Page the drafts list at 50?
  - OPTION: 50 — one screen's worth; a long list needs a second page
  - OPTION: 100 — fewer pages; a slower first paint
  - WHY: the spec's list view shows 50
```

They're gathered into the change's ledger, `.sdlc/work/NNN-slug/decisions.md`, each with an id
(`D1`, `D2`, …), its alternatives kept under its line.

An agent may say why it asks inside the brackets, `[blocking: spec]` or `[default: policy]`: one
of `spec`, `policy`, `scope` or `version`, any other word filed as `other`. `decisions` files it as
an indented `- REASON: <word>` line, the last under the ledger line. A reason decides nothing (no
stop, hold or landing signal reads it). It is for the retrospective, which splits the questions you
answered by reason, beside the role and round the ledger line already names. A line with none
counts as `unknown`, as every line filed before reasons were kept does.

- **Blocking**: the run pauses, and the session running it, the only one that can talk to you,
  asks you. Your answer is written into the ledger (`- [x] D1 ... → decided: ...`) and the agent is
  resumed with it. Four answers change the change before the agent resumes: `upgrade to Tier 2`
  (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
  requirement to the spec's Verification as yours to check), `add a requirement: <words>`
  (`factory.py amend`, below), and `change R<n> to: <words>` or `drop R<n>` (`factory.py
  rewrite`, below). Approving something kept outside
  the repo (a design, a board, a document), you can give the version you approved, and the line
  records it, `→ decided: approved @ <version>`: one token, the version as your tools name it.
  Every builder prompt of the run names it, the builder's report says which it built from
  (`- VERSION: D<n>: <version>`), and a report naming another, or none, reaches the code reviewer
  as a change to make.
- **Default**: the run goes on with the agent's stated default, marked as assumed. The approver
  weighs each one: one the spec, the code or a round settles, it settles, and the ledger ticks it
  `→ settled by the approver: <reason>`, its call and never your word, still shown to you at the
  landing (a signal of its own, so a batch holding one never passes itself) and at ship; one it
  can't settle but you can weigh from the landing's question, it carries there (`- CONFIRM:`):
  the change can be READY, and the landing shows each one with what the build assumed and why,
  and each default it replaced with who raised that one, its yes confirming them, whatever the
  change touches or closes. One it can't, it escalates to you,
  and the change with it. A default another role raised that the build doesn't follow yet (no
  builder report after it says `- BUILT: D<n>`) is never settled, carried or confirmed: the rework
  prompt names it for the builder, and the landing leaves its change out until you answer it.
  `/sdlc-factory:decide NNN` asks you each open one, one at a time, with the alternatives, and
  lists the settled and carried ones apart, asking none of them: `/sdlc-factory:decide NNN D<n>`
  takes one back to answer now. Overturning a settled call records your answer with the
  approver's reason kept under it (`  - OVERTURNED: <reason>`), and the patch round builds it; a
  settled call the landing showed you is marked `  - SHOWN AT LANDING` once you land it, so the
  retrospective counts how many of the calls you saw you overturned. `/sdlc:ship` shows every
  one, so your approval there confirms it or sends the change back. A later default that replaces
  one names it, `- DECISION: [default] (supersedes D2) ...`, and the ledger ticks D2 `→ superseded
  by D4`: no longer assumed, shown beside the default that replaced it. A decided line can't be
  superseded. A default you answer after the approver's decision never resumes the builder: the
  supervisor writes no answer then, and `/sdlc-factory:decide NNN` records and asks it after
  handback, while an ESCALATE goes back to build instead, with `/sdlc-factory:build NNN`. An
  answer already written stays in the ledger unbuilt, since `agent --task decided` refuses once
  `decision.md` is in, so no build lands that no reviewer read.

A question you already answered is never asked again: a raise from the same role, of the same
kind, with the answered line's words or its options and why, is filed as nothing (`decisions`
lists it in `reraised`), and the builder that raised it is told the answer by the `direct` step.

**Your direction for a running build.** Words you give the supervisor for a change at `stage:
build` that answer no question it asked (*keep the screen in this change*) go into the ledger as
`- [x] R<n> (person, direction): <your words>`, in the `R` ids a revision and a restart's words
use, never a `D` line. The supervisor writes your words to `runs/tell.md` and `factory.py tell
<NNN> --to direction` appends the line. Before it writes, it records a person's-write row in the
records ledger, from the ledger's text it read to the text it wrote. So a direction you give while
a builder session is running never stops the change: the guard that stops a session which changed
`decisions.md` reads a change that chains, row by row, from the text the session started with to
the text now as yours. An agent's own edit before or after it breaks the chain and still stops
the run. When your words lean on what the builder can't see (a rendering shown only in chat, an
earlier `R<n>` they change without naming it), the supervisor may offer a clarified text in
their place, one that stands alone and names what it replaces, and asks you in a dialog showing
the exact lines it would record. On your yes it writes that text to `runs/tell.md` and your own
words to `runs/tell-from.md`, and `tell <NNN> --to direction --clarified` appends the approved
text as the direction, with `  - CLARIFIED FROM: <your words>` on the line under it, in one
person's write. No reader of the ledger's lines matches that indented line, so the builder builds
to the approved text and can read what you said; and since only `tell`, refused in every agent's
session, writes it (or the supervisor's `Edit` of a decision you answered, the same way), a
`CLARIFIED FROM:` line always means the supervisor's wording, approved by you. A finding's answer
can be clarified the same way, `tell <NNN> --to D<n> --clarified`. `tell` refuses inside an
agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every session `agent` starts is given),
at any stage but `build`, with an empty words file or one over a line, and with a `tell-from.md`
that doesn't match `--clarified`: missing, empty, over a line or the same as the clarified text
with it, or still holding words without it. The builder's next step carries every direction its
session hasn't been
sent (a rework, a fix, an answer, a mend), and when no builder step is ahead (a build waiting
for its gate, or one ready for the approver) `verdicts` names `direct`, which resumes it with
them; a review or an arbitration in flight finishes first. The round it went to records it in
`build/round-<N>.directed.md`, and the reviewers, the arbiter and the approver are told each
direction the build followed, as your word and not a finding. A direction that contradicts a
numbered requirement comes back to you as a blocking decision; nothing in the run edits the
approved spec. Autopilot holds a change at `direct` for you.

**Your instructions about the queue.** What you tell the supervisor about the queue rather than one
running change (*hold 431 until we've read 430's design*, *land 430 alone first*, *refactor the
deploy handling*) is kept in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
common dir, beside the train's state, so it never rides a change's branch and outlives the session's
context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer
milestones*), how-to-check words from what the repo has, the rank if you gave one, and the changes
and seeds your words name, then asks one question that shows the line as it will be recorded:
nothing is written before your yes, and `edit it` changes any part. The same skill renames, re-ranks
(`--rank S<n> <n|none>`) or closes (`--close S<n>`) a line, or gives it new how-to-check words or
none, each behind its own question; with no words it lists the open lines and writes nothing. You
can also just tell the supervisor in plain words: it follows the same rules, and asks the same question, in its
own session. An instruction that needs a hold or a direction has that recorded first, by its own
step. The build question offers a hold only when the change already waits on another and no builder
has started on it; otherwise the line is recorded alone, and stops nothing.

On your yes the skill writes your words, free form and of any length, to
`.sdlc/reports/instruction.md` in the main checkout, the how-to-check words to
`.sdlc/reports/instruction-check.md` and the name to `.sdlc/reports/instruction-name.md`, each left
empty when the line has none; then `factory.py instruct [--rank <n>] [--names <ids>]` appends a line
`S<n>`: your words, its rank, its how-to-check words, stored as given and never run by the script,
its name, and the change numbers and seed ids it names, if any. A line with no name shows its words
where the name would go. When your words need clarifying, the question offers a clarified text
beside your own words, and when you choose it your own words go to
`.sdlc/reports/instruction-from.md` too, by `instruct --clarified`: the line's `words` is the
approved text and its `clarified_from` your words, which `/sdlc:status` prints under it as
`clarified from:`. A from-file that is missing, empty or the same words with `--clarified`, or
holding words without it, is refused. A ranked
line (1 at the top) is a focus item, which the supervisor's update leads with; an unranked one is a
standing instruction, applied as written. `instruct --set S<n> --rank <n|none>` re-ranks a line, or,
with the check file or the name file written, gives it new how-to-check words or a new name: a `set`
row, the latest winning, nothing earlier rewritten. `--clear check` or `--clear name`, or both, sets
that part to none, and is refused beside a file that gives it new words. `instruct --close S<n>` ends a line when you say
so, and a line written before ranks whose `until` is `lands:<NNN>` still reads closed once that
change's `Close` commit is on the base branch: read, never written, so the file only grows.
`instruct --list` prints the open lines, ranked first, writing nothing. `/sdlc:status` shows them
under *Your instructions*, each led by its name, the board in a panel of the same name above the
Machine strip, a row a line that opens to the rest, `start` the lines naming its change or seed, and
`land --close`'s `released` the lines naming each change it releases. The ledger records
and reminds, and never acts: a line that should stop a run does it through `hold` or `depends_on:`.
`instruct`, `--set` and `--close` refuse inside an agent's own session, as `tell` does, and never
take your words on their command line.

**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
session reads, not one `factory.py` hands an agent: the build and land skills name it. It holds the
supervisor's goal, the reads that start each update (`status`, `sweep`, `train`, `instruct --list`
and each instruction's how-to-check words), when to give one, and the few facts only the session
knows, such as a background task it started. You get an update after every turn that did work, in the
layout of `/sdlc:status`'s report, which defines it and the order of picks: your ranked
instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so
the one hook in the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's
start after a summary (the `compact` matcher): it prints the file whole, then the open instructions, ranked first, into
the session's context, writes nothing, and prints nothing inside an agent's own session.

**A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
numbered requirement covers is something the reviewers can't check. The builder raises it as a
blocking decision whose first option is `add a requirement: <the requirement, worded to be
checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
before an `upgrade`), and `factory.py amend` makes one fixed edit to `spec.md`. It adds one line
after the last item of `## Requirements`, `R<k>. <your words> (added by D<n>)`, `<k>` the next
number (`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
read as `R<n>`, and a move, a change or a drop keeps its plain number), and edits nothing else and
commits nothing. The `(added by D<n>)` mark is both its record and what a rerun finds, so a rerun adds nothing. The builder is then resumed with your answer, and
the next review checks the new requirement with the rest, since reviewers read `spec.md` as it
stands. Only your answer amends the spec: never an agent, never the supervisor's own reading, and
never autopilot, whose answer of that kind holds the change.

**A direction that contradicts a requirement changes it.** A direction that contradicts a
numbered requirement is raised the same way, a blocking decision whose first option is `change
R<n> to: <the requirement, reworded to the direction and checkable>`, or `drop R<n>` when the
direction removes it, and whose second is `keep R<n>`. When your answer starts `change R<n> to:`
or `drop R<n>`, `verdicts` names `rewrite` (after a `move` and an `amend`, before an `upgrade`),
and `factory.py rewrite` makes one fixed edit to `spec.md`: the requirement's lines become one,
its number and list marker kept, either your words marked `(changed by D<n>)` or its old words
struck through, `~~…~~`, marked `(dropped by D<n>)`, any `(added by D<m>)` kept before the mark.
It edits nothing else and commits nothing, and the mark is what a rerun finds, so a rerun edits
nothing; a later answer on the same requirement wins. A requirement the spec doesn't hold, holds
twice, or shows moved to Verification before your answer stops the run, for you to edit `spec.md`
by hand. The builder is then resumed with your answer, and the next review reads the spec as it
now stands, its struck requirements binding nothing. Only your answer rewrites the spec, and
autopilot never answers such a line: it holds the change.

**A finding reaches you at once.** Something an agent thinks you should know now, but that stops
nothing and asks nothing (the scope is wrong, a premise of the spec doesn't hold), is a
`- FINDING: <what, and why it matters>` line in any reply `decisions` reads: the builder's report,
a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
lines, indented or in one pair of backticks, as a decision is. `decisions` files each once, by its
text, as `- [ ] D<n> (<source>, finding): <text>`, never as a raise asked again; one whose text is
only `none` (in any case, with any punctuation) or nothing says there is none, and files nothing. It is never
pending or assumed and never a reason, so it stops nothing and names no `decide`. `verdicts` lists
the open ones in `findings` beside any step, and the supervisor tells you each the first time it
sees it. It never holds the change in Needs you: the card stays where its work puts it, Building
or Ready, and counts it on its `open finding` line. Only you clear one: at `build`, the
supervisor writes your words with `factory.py tell <NNN> --to D<n>`, which ticks that line alone;
at `test`, `/sdlc-factory:decide` offers it if you want to answer first, `seen` or your words, and
an answer to one sends nothing back to the build. Otherwise the landing lists it under `Findings
to read:`, and your yes ticks it `→ decided: seen at landing` and lists it in the commit under
`Findings seen:`. Autopilot never answers a finding, and holds a change that carries one.

## The agents

| agent | does | can change files |
|---|---|---|
| `spec-writer` | drafts `spec.md`, filed in `runs/` for you to approve, copied after your yes | no |
| `builder` | writes the code, test first, in slices, and a `plan.md` if it helps; reworks | yes |
| `reviewer-code` | correctness against the spec, contract, readability, cost | no |
| `reviewer-security` | trust boundaries, injection, authz, secrets, dependencies | no |
| `reviewer-test` | every requirement proven by a test that can fail; reads `checks.md`, never runs it | no |
| `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
| `reviewer-ux` | how it works for a person: the task, empty, loading and error states, labels, reach | no |
| `reviewer-docs` | whether the docs still tell the truth after the diff, on sonnet; joins on its own when the diff could make a doc false | no |
| `arbiter` | keeps or drops each requested change, checked against the code | no |
| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
| `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
| `approver` | READY or ESCALATE, for the person at ship | no |

Only the builder and the resolver edit, the resolver only the files a conflict names, and the
files the content of a deleted file or the lines moved out of a split one went to, which the
prompt names too: `factory.py resolve --continue` refuses a resolution that changed any other
file. The others
return text, and the skill writes it to the change's folder.

A session that fails (it exits non-zero, ends without its result line, or gives no reply) files
no reply, since a reply cut off mid-way could read as finished, and is reported, never retried.
A failed build is the one way on that keeps its work (643): the next `agent <NNN> --task build`
for the same round, while no `build/round-<N>.md` is filed, resumes that session, on the model and
effort it started on, told that its session ended before its report was filed and to give the
round report again from the worktree as it stands; that clean reply is filed as any build's is.
It resumes once a round, recorded in `runs/failed-builds`: if the resumed session fails too, the
next build starts a fresh session.

**Why each agent is a `claude -p` of the factory's own** (624). Claude Code's background sessions
(`claude --bg`, `claude agents`, `stop`, and a session's `SendMessage`, `ListAgents`, `TaskStop`
and `Monitor`) were weighed against `factory.py agent`, and the factory keeps its own call. A
background session starts and resumes one as the call does, but hands back neither the reply nor
the `stream-json` events that the evidence, the cost and the command audit are read from, nor an
exit to wake on. A spike on claude 2.1.352 (2026-12-27) measured it: `--bg` refuses `--print`
(`--bg and --print conflict`), and without it takes `--output-format stream-json` silently and
prints no stream, `claude logs` giving the terminal's screen; it ignores `--session-id` and picks
its own, so the factory couldn't choose the id it resumes; and its `cost-state` reaches the
transcript only once `claude stop` runs, the session sitting idle or done with a live process
until then. On a short prompt asking for a one-word reply, in the same checkout on the same model,
a `--bg` session read 26% more input tokens and cost 7.6% more than `claude -p`, a single sample,
in which the working directory moved the cost more than `--bg` did. The spike's session ran in the
directory it was started in, with no worktree of its own; `claude rm` deletes a session's worktree
when it has one. The guards around the call (the records ledger, the `HEAD` stop, the machine's
slots, the busy lock) have no counterpart either way.

**Why the loop is a script of the factory's own** (698). Claude Code's `Workflow` tool, a script
that starts agents in parallel or in stages, was weighed against the loop and kept out of it. It
could start a review round's agents at once and hold each reply to a shape, but its script reads
and writes no file, has no call that asks you anything, resumes only in the session that started
it, and bounds only its own agents. The loop's work is there: each step decided by `verdicts` from
the change's files, so any session goes on where the last stopped; each reply filed and vouched by
the script; your questions asked mid-run; every agent in the change's one worktree and in the
machine's pool. A spike's session may use workflows, at your choice, to try a seed's question
several ways at once; the spike adds what the tool doesn't, around the session: the throwaway
checkout, the check in the pool, the one question before its notes are appended, and the cleanup.
Its recorded cost counts a workflow's agents: `sdlc.py branch-figures` reads each run's
transcripts under a session's `subagents/workflows/`, when its launch is on the spike's branch.

**Why autopilot runs here, not on a schedule** (697). Claude Code's `/schedule` runs a prompt on
a timer, unattended, from a fresh clone on Anthropic's machines by default, and was weighed against
autopilot and kept apart from it. A routine's clone holds none of what a run needs: the state, the
lock and the records ledger in the git common dir, the changes' worktrees, the machine's pool, and
the factory's plugins, which load from your own settings, where the docs say a routine doesn't
look. It can't ask you anything, where autopilot's one question, naming the goal and the bounds,
comes before the run, and it pushes to a `claude/` branch rather than landing a train. Use
`/schedule` for a self-contained job a clone can do, and autopilot for a factory run you approve
before you leave. A timer can't begin a run, which needs that yes, but a local timer now resumes a
begun one, through `autopilot --resume` (755): a Claude Desktop scheduled task, set from the lines
`/sdlc-factory:autopilot` prints once the run begins, never a clone. Where the app isn't
installed, the machine's own scheduler (cron, launchd, Task Scheduler) can run the same command;
the plugin installs none, and creates, edits or removes no scheduled task. Autopilot's record so
far: two runs on this repo, $8.72 and $23.76, opened seven changes and landed none, each held for
touching the code it runs or a guarded path, or left mid-build when that code changed under it.

**What each agent is told** for each step is text in `plugins/factory/prompts/`, one file per task
(`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's
`## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an
edit there, not in the script. The prompts are read only from the plugin itself, never from a
host's `.sdlc/`, so every repo's agents read the same text. A file whose parts or placeholders
don't match what the script fills refuses the step, naming the file and the part, before any
session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
(`SESSION_PROMPTS`, *The supervisor keeps you oriented*).

**The UI and UX reviewers** run only in a repo that declares a front end (`[ui]`, below), and only
on a round whose diff touches its `paths`; once one round runs them, the later ones do too. They
never make a run's depth full. Neither has a shell: before each runs, `factory.py agent` starts
the dev server `[ui]` names on a free port (on a new one, up to three tries, when another process
takes it first, each lost try in `shots.json`'s `retries`; only a port that already answers, or
won't bind once the server has exited, is lost, and a server that fails on its own is started
once), takes each page at each width with its screenshot command, stops the process group it
started, and gives the reviewer the images and the changed paths. Each image is removed before
its command runs, so a command that exits 0 and writes nothing fails its shot, whatever stood
there before. A shot that fails refuses that
review, with what the commands printed, so neither judges a page it couldn't see. The images go
under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
server, so a round's two start together. **A review whose page didn't change is left out** (651):
when a change's intent or spec names a path under `[ui] paths`, its first build session first
shoots a base set, once, of every page at every width while its worktree still is the base, under
`.sdlc/reports/shots/<change>/base/` (a failed shot is only its record's, never the builder's
stop), each PNG's hash vouched in the change folder's `build/base-shots.md`; a build round's ui or
ux review whose screenshots match the base's on every page and width, byte for byte, each shot in
that session and hashing to the recorded hash, then starts no session, and `agent` writes the
vouched `build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the
landing question name with its reason. Any byte that differs, a set reused from disk, a base
record missing, failed or unvouched, and a landing round's review run as before.

**The docs reviewer** joins on its own too, at either depth, whatever `reviewers` and `[light]
reviewers` say, so a host whose list names `code` alone still has its docs read: in a round whose
diff touches a doc the base branch's `[docs] context` or `[docs] reviewed` lists, a path one of
them names, a path with a `CLAUDE.md` or `AGENTS.md` above it, or any path outside `tests/`, and
in every round after one that ran it. Its prompt names the docs and their lines that name a path
the diff deletes or renames. It never makes a run's depth full, and `max_runs` counts it in every
round.

### Each agent's effort, and Fable on your word

**Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
a seed's spec-writer, autopilot's planner and intent-writer) gets `claude --effort <level>` from
the base branch's `[effort]` (below), fixed when the session starts: a resumed session keeps the
model and effort it started with, whatever `[models]` or `[effort]` say later, since changing
either clears its cache. The defaults put depth where a miss costs most: `high` for the
spec-writer, the security reviewer, the builder of a Tier 2 change touching `[review] sensitive`
(its diff, or a path its intent or spec names: the `sensitive-builder` key) and any session on
Fable (the `fable` key); `medium`, the models' own default, for every other role,
`autopilot-planner` and `intent-writer`; never `max` unless you set it. A key set to `default`
passes no flag, for a model that takes none. The run's question and preview name each role's
model and effort (`builder opus medium`).

**Fable, only on your word.** Fable draws on your plan's Fable share, then on usage credits,
which a headless session spends without asking, so no factory session runs on it unless you said
so in a question that named it: `/sdlc-factory:build NNN --model fable` (the question and preview
show the builder on Fable), or `yes, on Fable` on a restart's question, which the script
recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
the run stopped as stuck or untestable, or it would be a second restart, and offers without a
recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
agent's session and under autopilot) records it, and only that run's new builder sessions start on
Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
it, and `agent` refuses one under autopilot.

**Nothing of yours fans out.** Every session's environment comes from `child_env()`, which sets
`CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so an ultracode setting of yours starts no workflow agents the
factory neither sees nor counts, and leaves out your `CLAUDE_CODE_EFFORT_LEVEL`, so the flag alone
sets a session's effort.

## What it leaves in the change's folder

```
.sdlc/work/NNN-slug/
  build/round-<N>.md            the builder's reports, each ending with its ## Evidence
  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
                                section a run, each shell call's command, exit and output's tail;
                                build/round-<N>.behaviour.evidence.md and build/land-<n>…
                                likewise for the behaviour check's and the landing's replies,
                                each read only while the records ledger vouches for it
  build/round-<N>.files         what each round's build left, hashed by path
  build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                answers wrote; read only while the records ledger vouches for it
  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
                                skips a run's first report laid out, written beside it by agent
                                --task build alone; read at the light depth, only while the
                                records ledger vouches for it
  build/round-<N>.left-out.md   LEFT-OUT: <reviewer>: <why> lines, the ui or ux review a build
                                round left out and why, written by agent when that session's
                                screenshots match the base set's; read for ui and ux alone, only
                                while the records ledger vouches for it
  build/base-shots.md           SHOT: <png> <sha256> lines, the base set's hashes, written by the
                                first build session that shot it; read only while the records
                                ledger vouches for it
  build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                (D<k>) sent to the builder in round N; read only while the
                                records ledger vouches for it
  build/round-<N>.off-list.md   one JSON line a check the read-only list refuses, its name,
                                command and why, none naming "$SDLC_BASE": written by snapshot,
                                removed when none is; read only while the ledger vouches for it
  build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                read only while the records ledger vouches for it, as every
                                landing gate, build and accept record is
  build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
                                line in the records ledger; read only while it vouches for it
  runs/checks-told              TOLD: <round> <digest> lines, each off-list check a fix told
                                the builder, by its name and command; vouched, and read from the
                                newest restart's round on, so a fresh session is told again
  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                deadline and the attempts: a busy host's park, vouched as a gate
                                record is, removed by the next attempt that isn't busy; or
                                PARKED: agent, an agent step's under memory held outside the
                                factory, removed as its session starts
  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
                                each one's kind, dependency or overlap (none before 650); for
                                a hold whose yes approved the run, APPROVES: build or spec, RUN: its
                                digest and SEEN: every overlap the yes was told the train
                                absorbs, the same code included (a new overlap stops nothing:
                                a release reads only a new depends_on: wait), vouched, and
                                RELEASED: once hold --release spent it,
                                or start did before a stop's question (never for a hold
                                that only still waits);
                                written by hold, read by start, the landing, status and the board
                                at plan or design
  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
                                opened round land-<n>, so the fix's own new files are told from
                                strays; read only while the records ledger vouches for it
  build/land-accept.md          the acceptance checks a landing ran, in a gate record's shape,
                                each check's line ending with its seconds, and
                                with Timed out: <name> (<n>s) under a FAIL that only timeouts made;
                                read only while the records ledger vouches for it
  runs/land-train.md            a train change's record of its train: GATE: <prefix> <verdict>
                                <commit> <file> for each gate it took part in
  runs/land-step.md             the step a landing is at, written by each landing command as it
                                starts; a stop or an eject names the step it stopped after, the
                                patch rounds before it (PATCH-ROUNDS: <k>) and why, for the
                                board's landing track and status: a round numbered above <k>
                                answers the stop
  runs/land-times.jsonl         each landing step's time, a row as the next step replaces it,
                                what the board's typical landing times read
  runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
                                couldn't be written, its stop; read only while the records
                                ledger vouches for it, and one it doesn't is a stop for every
                                reply
  runs/never-ran.jsonl          one JSON line for each citation a mend's stop refused as never
                                ran, in a change built before 642, when citations were judged:
                                no longer written, never vouched, and read only by the
                                retrospective, so it decides nothing
  runs/mended                   the mends and reasks agent filed, <role> <round> for a build's
                                and <role> land-<n> for a landing's: one of each a role a round
  runs/mend-causes              each mend's runs/mended line, then its causes, comma-joined, for
                                the retrospective
  runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
                                reply whose session couldn't run its commands for the machine's
                                room (419), its stop: written by agent from the session's
                                stream; read only while the records ledger vouches for it, and
                                one it doesn't, or one gone after it vouched, is a stop for
                                every reply: one it never vouched for is removed, and one it did
                                is restored from the copy runs/edited.md names, or else shipped
                                by hand; the board shows each reply it lists as unrun
  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,
                                then BY: the
                                role, task and session, WAS: its hash before and COPY: the copy
                                of it as it was, runs/<name>.<session>.before, offered only while
                                it still holds; or TOLD: the ids of your words `tell` wrote into
                                decisions.md during the session, which it removed (412)
                                WAS: a builder or resolver session changed a file that is yours
                                or the script's alone, and the run stops until you restore it and
                                remove the record; vouched as a gate record is. The files are
                                compared before and after each session, which is no sandbox: a
                                process the agent left running can write after the second look
  runs/moved.<session>.md       MOVED: <path> (files, index, or files and index) lines, then
                                DURING: the session of a role that may not edit but has a shell
                                (the arbiter and the code, behaviour, docs, security and test
                                reviewers) while which the worktree's files or index moved
                                outside the change folders, RUNNING: every other session of the
                                change that ran meanwhile, never named as the mover, RAN: each
                                git command its own stream shows, STASH: the stash's new top, a
                                fact only, UNDO: one command a path, HAND: an unmerged entry to
                                restore yourself, and KEPT: the unreferenced tree the UNDO lines
                                read, which git gc prunes after gc.pruneExpire; written by agent,
                                vouched, a stop for the build, a patch round and the landing
                                until you run the UNDO lines and remove it. The script moves
                                nothing back itself
  build/round-<N>.finished      FINISHED: <the reviewers round N was complete against>, written
                                by verdicts --record the first time it reads the round complete,
                                vouched: a reviewer joining the run later leaves the round
                                finished, so carry still files its findings; never read for
                                whether a review may narrow
  reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines
  reviews/round-<N>/verified.md - KEPT: and - DROPPED: lines, one per change asked for, by its id
  decisions.md                  the ledger of the calls that are yours, each one's options under it
  decision.md                   opens DECISION: READY or DECISION: ESCALATE
  decision-<n>.md               an escalated run's decision, kept as it was when it was sent back
  build/round-<N>.restart.md    RESTART: decision-<n>.md, WORDS: R<k> with your words, and an
                                ANSWER: D<k> line for each default you answered the other way
                                by then: round N starts the run again
  build/round-<N>.upgraded.md   UPGRADED: D<k>, the decision your answer upgraded to Tier 2 by:
                                round N is the upgraded run's first
  notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
  findings.md                   every agent finding of every finished round, the landing's too,
                                once, By: its role, as fixed, recorded, wrong (the arbiter's
                                drop; in a trial round, by its mark: minor, intentional for
                                spec, or what a same C<k> joins) or a nit, a nit to file with
                                its Theme:, Cost: and Value::
                                the same record ship writes, counted apart from ship's own
  runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
                                spec.md after your yes
  runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
  runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
                                before it runs, vouched by the records ledger: what a resume of
                                it passes, whatever the config says now; an edited file is read
                                as none, and no new row is added to it until you remove it
  runs/failed-builds            <session> <round> for a build session that failed with no report,
                                and <session> <round> resumed once the next build resumed it,
                                vouched: a resume once a round, never from an edited file
  runs/fable.md                 FABLE: <round>, the first round of a run you put on Fable, written
                                by factory.py fable alone, vouched; its new builder sessions run
                                on Fable
  runs/stopped-by-person.md     ROLE:, TASK:, ROUND:, SESSION: and AT: of a session you stopped
                                with factory.py stop, written by its agent alone, vouched: a stop
                                until RERUN: <stamp>, which factory.py rerun adds after the
                                rerun's yes, then kept as history
  runs/autopilot.md             autopilot's log of what it did in the change, each line it
                                answered as - <stamp> decided by autopilot: D<n> (<kind>): <answer>
  runs/trial.md                 the code-review trial's record of the change (769), vouched:
                                TAKEN: or LEFT: <why>, IDENTITY:, then FILED:, VERSION:, HEAD: and
                                one FINDING: line each, or FAILED: or UNCOUNTED: <why>
  runs/trial-reply.md           /code-review's reply as it gave it, whole
  runs/trial.diff               the diff /code-review was given, the reviews and the trial's files
                                left out
  runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                and model, its effort (null with no flag), model_from (person for
                                Fable on your word, else config), its task, its round (or landing
                                round, land), and its purpose: spec, build, rework, gate-fix,
                                mend, rerun or land; a session you stopped is always a row,
                                "stopped": true, its cost null when it streamed no result
  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
                                handback row, {"mark": "handback", "at": <stamp>}, each time
                                stage <NNN> test hands it back, for close's split of ready_wait
  runs/machine-waits.jsonl      each wait a heavy step made for the machine's slots or memory, by
                                cause, for close's splits and the retrospective
  runs/machine-use.jsonl        what each heavy step used once it held its slots, a row as it let
                                them go, which close reads into its Sdlc-Use lines
  runs/spike.jsonl              each spike run on the change's seeds before it existed, a row
                                open-seed carried from .sdlc/reports/spikes/<id>/: seed, started,
                                ended, kept, base, and figures or why, in fixed words; close
                                reads it into Sdlc-Spike's seed keys
  runs/ejections.jsonl          each time a landing train put the change back, or its begin left
                                it out (a refusal): when (at), its
                                landing round (land), why (cause: gate, review, refusal,
                                stop, patch or marshal) and which train (train, when it began), so the
                                retrospective counts that landing's runs as waste, and its
                                ejections and stops as overrides; a row that can't be written
                                is a problem in the eject's or stop's output, never a refusal
  runs/marshal-<k>.md           the marshal's reply to a train's call k, filed vouched by agent
                                --task marshal: its RULING:, WHY:, EVIDENCE: and ADD: lines
  runs/marshal-<k>.checked.md   the script's reading of that reply, vouched: CALL:, FAILURE:,
                                RULING:, WHY:, EVIDENCE:, an ADD: <change>: <outcome> line
                                for each change it added (joined, proposed for the next
                                landing: <signals>, or refused: <why>, 604) and OUTCOME:
                                acted, or fell back: <why>
  runs/land-fix-carried         R<n>: a fix a landing from before 456 stored, which a train's
                                eject or stop took off the branch, its words read from
                                decisions.md, written vouched; the next build offers it as a
                                patch round's direction, and the landing's unbuilt signal
                                names it until a done patch round does; read only while the
                                ledger vouches for it
  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
                                <role>: <change>, DIRECTION: R<n>, BASE-TREE: <the tree it
                                opened on> and UNTRACKED: <path>, a line each (a name holding
                                a line break is refused, nothing written; a record that won't
                                read is a stop naming it); one of a pair,
                                PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>
  build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
                                and its ## Evidence; build/patch-<k>.evidence.md its record
  build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
                                for each time its red gate went back to the builder
  build/patch-<k>.done.md       DONE, REVIEWED: yes or no and DONE-TREE: <its tree as it ended>,
                                the round's paths to the landing, with build/patch-<k>.snapshot,
                                the round's hashes, and GATE: tip for a pair's upper round; or
                                build/patch-<k>.stop.md, STOP, WHY: and STOP-TREE: <its tree as
                                it stopped>, with the same snapshot, each when it could be taken,
                                which only the landing reads, for what the stopped round wrote
  build/patch-<k>.aside.md      a pair's upper round set aside, vouched: ASIDE, WHY:, SHARED:
                                <path> a line each and ASIDE-TREE: <its tree as set aside>
  build/patch-<k>.amended       the paths a landing took into the change's commit: its first
                                commit, or an amend of a put-back change's
  reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due, with
                                <role>.build, the build it read and the reply's hash
  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                parked or rerun, the NEXT: step in a few words, a longer
                                sentence saying why, each
                                - PROBLEM: as verdicts worded it, and, for a run that had
                                stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
                                the first reading that finds the cause gone
  runs/step.md                  the step the supervisor's last reading named, for the board's
                                track, the depth it reviews at (DEPTH: full or light), a
                                SKIPPED: line for each reviewer the builder's panel left out,
                                and - STUCK: and - UNTESTABLE: lines when the run stopped early;
                                STEP: mend and its ROLE: while agent --task mend runs
  runs/owed.md                  what the supervisor owes the change at stage: build: NEXT: the
                                step, ROUND:, OWED: supervisor, person or wait, BY: the command
                                that wrote it and AT: when, from a fresh reading written by each
                                agent, gate, check, precheck, tell, move, amend, rewrite,
                                upgrade, restart, park and verdicts --record as it ends;
                                advisory, never vouched and never read by the loop, only by
                                sweep, /sdlc:status
                                and the board, which call the change Stalled past ten minutes
                                idle at a supervisor's step with nothing running on it, as they do
                                a run with no such record nothing has touched that long
```

Beside them, in the git common dir and never in a tree, each `agent` about a change, `gate`,
`check` and `precheck` holds a busy lock, `sdlc-factory-busy-<change>.<token>.lock`, for its whole
life, on an open descriptor the OS frees however the process ends: what tells a running step from
one whose exit was missed. Each removes its own file as it exits; `sweep`, `/sdlc:status` and the
board only try them, read-only. `tell`, `decisions` and `answer` hold one lock,
`sdlc-factory-decisions.lock`, from their read of a change's `decisions.md` to their write, so two
of them run at once both keep their lines; one that can't take it within 30 seconds writes
nothing and says so, and `tell` keeps your words in `runs/tell.md` to tell again.

Before a seed's yes, its drafts live in the main checkout, never in a change's folder, ignored by
git, and `open-seed` moves what the change keeps into it:

```
.sdlc/reports/seeds/<id>/
  entry.md                      the register entry, as seed read it
  intent.md                     the supervisor's draft intent, NNN for its number
  notes.md                      the design notes, when there are any: seed starts it from the ones
                                kept when the seeds were filed (.sdlc/reports/notes/<id>.md), and
                                the supervisor adds what was discussed since; read by the
                                spec-writer; open-seed moves them to the worktree's ignored
                                .sdlc/reports/notes.md, never committed, and removes the filed ones
  decisions.md                  - [x] R<n> (person, revise): lines, the words of a revision
  spec.md                       the spec template's scaffold, NNN kept, which the spec-writer fills
  runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
                                change's spec.md frontmatter and its number
  runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
                                its session and figures; each moved into the change as it is
  shown                         the hashes of the drafts start showed, which open-seed checks
  opened                        the change open-seed made, written as soon as new made it, so a
                                rerun finishes the opening and never runs new twice
```

A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its
record outlives its end, until `open-seed` carries it into the change's `runs/spike.jsonl`:

```
.sdlc/reports/spikes/<id>/
  state.json                    the spike: its seed, worktree, branch, base commit and started,
                                and, once an end begins, the answer and the section it appends,
                                so a rerun finishes the same end
  findings.md                   what the session found, which the question shows and the yes
                                appends to .sdlc/reports/notes/<id>.md under ## From a spike
  shown                         the hash of the findings the question showed: the end refuses
                                findings changed since
  records.jsonl                 a row a spike: seed, started, ended, kept, base, and figures (its
                                sessions, minutes and tokens) or why there are none, in fixed
                                words and an exit, never a command's output, which can name paths
```

**What a run cost, while it runs.** Every agent run's result reports its cost and tokens, and
`factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a
prompt or a reply. The hand-back to `stage: test` and `factory.py ready` give each change's total,
split by role and by model, so you can see where the spend goes before you ship and tune
`[models]` or `rounds` from it. It is the API-equivalent figure Claude Code reports; on a
subscription it shows where the spend went, not a bill. A resumed builder's session reports its
total so far, so a session counts once, at its last figure.

All of it is committed with the change, at `/sdlc-factory:land` or `/sdlc:ship`, so history keeps
how the change was made. `findings.md` is written by `factory.py carry` at the approve step, and
rewritten by a rerun, which replaces only the sections a factory role raised; `land --close` adds
its landing rounds' findings the same way, each `Class:` naming its landing round, and commits it
with no `Sdlc-Findings` trailer, so `/sdlc:retro` compares the two ways of building from one
record without counting the agents' review as yours.
Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
paths as marks (`<path-to-clone>`, `<home>`), the change's own folder by its full name, and any
other shape the scan refuses, such as a test fixture's change cited by its bare number in
quoted output, as a placeholder (the number in `<` and `>`). The approver's step stops the change
when its folder still holds such a line (one written by hand, or filed before this rule), naming the
file and line; `factory.py defuse NNN` rewrites it the same way.
`/sdlc:close` counts from it what the run cost in rework (rounds after the first, red gates,
`CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at
ship), so a factory change and one built by hand are measured the same way.

## Configuration: `.sdlc/factory.toml`

Optional. The defaults:

```toml
reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
rounds = 3                                 # review rounds before the approver decides anyway (1-5)
mode = "auto"                              # the permission mode agent sessions run in, read from
                                           # the base branch; one of acceptEdits, auto,
                                           # bypassPermissions, manual, dontAsk, plan

[light]                                    # the depth a diff touching no sensitive path gets
reviewers = ["code"]                       # unset, "behaviour" is added when the full depth
rounds = 2                                 # has it, and the run's first builder report may skip
                                           # it, with a reason; set, it is used as written at
                                           # either tier, its whole list the floor, so nothing is
                                           # skipped

[machine]                                  # the machine's budget, read from the base branch
# slots = 10                               # the pool every heavy step takes its weight from:
                                           # unset, the usable cores; each step gets
                                           # cores * weight / slots in SDLC_CPUS

[park]                                     # a host resource the check waits on, read from the
                                           # base branch
# exit = 75                                # the check's exit code meaning busy: unset, nothing
                                           # parks; 75 (EX_TEMPFAIL) is the one to use; 2-255,
                                           # since 0 is a pass and 1 any red check
deadline = 60                              # minutes a park may last, from its first busy
                                           # answer (1-1440); past it, the run stops for you
retry = 5                                  # minutes to the next try when the host gives no
                                           # SDLC-BUSY-UNTIL (1-1440)

[patch]                                    # a patch round's review, read from the base branch
review_lines = 200                         # reviewed past this many lines added and removed,
                                           # or on a [review] sensitive path; 0: every round

[evidence]                                 # what a committed record never holds, beyond a
                                           # credential, read from the base branch
# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in an evidence
                                           # record's commands, output and whys, the filed
                                           # reply, and every gate's, acceptance check's and
                                           # park's record of what a command printed: text
                                           # your own check refuses in any committed file

[models]                                   # override a role's model (else the rule above),
                                           # read from the base branch
# code = "haiku"

[trial]                                    # the /code-review trial, read from the base branch
# code-review = true                       # off until set: round 1 runs /code-review too

[effort]                                   # each session's --effort: low, medium, high, xhigh,
                                           # max or default (no flag), read from the base branch
# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
# fable = "high"                           # and fable (any session on Fable)

[land]                                     # /sdlc-factory:land, read from the base branch
auto = true                                # a batch with no risk signal lands without asking
batch = 5                                  # the most changes one landing takes
moves = 3                                  # the most times a landing follows the base branch
behind = 20                                # commits behind the base branch before land-check
                                           # signals a change (`behind`)
# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
                                           # question, run from the base branch's tree; it
                                           # prints SDLC-PROBE: pass or SDLC-PROBE: refuse: <why>

[autopilot]                                # /sdlc-factory:autopilot, read from the base branch
# enabled = true                           # off until set: autopilot refuses to begin
parallel = 3                               # the most changes taking a step at once
wait = 30                                  # minutes a batch waits for a nearly ready change
debt = 40                                  # review debt's limit
risk = 30                                  # change risk's limit
# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
                                           # policy and review docs, [review] irreversible and
                                           # [review] sensitive

[autopilot.debt_weights]                   # each call's weight in review debt
default = 1                                # a default taken as assumed
look = 2                                   # unused since autopilot stopped answering looks:
                                           # no call of autopilot's carries it any more
blocking = 3                               # a blocking call answered with its recommendation
spec = 2                                   # a spec copied unseen
intent = 1                                 # an intent opened

[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1,
                                           # and `tune` lists every kind it weighs
sensitive = 3
impact = 3                                 # a breaking impact; any other impact signal is 1
escalated = 3
resolved = 2
unbuilt = 3                                # what the build doesn't follow yet; fixed and kept
                                           # are retired, a warning if set
unreviewed = 2
issue = 2
pushed = 2                                 # times this when its close pushed
stacked = 1.5                              # times this when its train held more than one

[ui]                                       # a front end, read from the base branch; unset, no
                                           # UI review runs
# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
url = "http://127.0.0.1:{port}"            # where it answers
pages = ["/"]                              # the pages to shoot
# paths = ["web/", "src/components/"]      # the paths that count as UI
# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
widths = [[1280, 800], [390, 844]]         # each page at each of these
timeout = 60                               # seconds the server gets to answer
# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
```

`reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
`[land]`, `[autopilot]`, `[ui]` and `[trial]` are read from the base branch's copy of the file,
never a change's own, so a change can't narrow its own review panel at either depth, widen what its agents
may do unasked, give its own steps more of the machine, give its own park a longer deadline, turn
its own records' redaction
off, pick its own agents' models or effort, or choose the command a UI review starts, and a setting
committed on the base branch reaches every open change at once, its worktree made before it or not.
`[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
builder that greps for that pattern would otherwise leave it in its evidence record, which the
change commits and no one may edit, and the landing's gate would go red on it. A pattern that
isn't a regular expression, or
that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
The reply the record sits beside is filed with each match written the same way, as are
autopilot's planner and intent-writer replies and a seed's spec draft, which owe no record (the
draft is committed with the change and copied into its `spec.md`), and `defuse` rewrites a
change's reply filed before the rule.

Every record a change commits of what a command printed is cleaned the same way, with each
credential shape an evidence record hides (a private key, a token, an `Authorization:` or bearer
value, a `NAME=value`, `NAME: value` or `NAME == value` whose name holds a secret's word) written as
`<redacted>` too: a gate's output, a remote's `Fallback:` reason, each acceptance check's output
and problem lines in `build/land-accept.md`, the names of a pull request's red checks, and what a
busy gate says is held, by whom and until when in its park. The whole output is cleaned before it
is cut (`sdlc.py accept`'s own 40 lines, then the record's 80), so a key or a listed block the cut
falls inside is hidden whole, and the kept lines are cleaned again, paths marked, as the landing
reads them, so a record the script writes is never one it refuses. A test id's `::` is never read
as a secret's name, so a failing test keeps its name unless its own parameters hold a secret, and
a text that only names a key's end line keeps what comes before it. The gate and the acceptance
checks are judged by what they really printed; only the record is cleaned, never its own lines. A
landing, and the approver, stop on a record filed before this rule whose output still holds such
text, naming its file and line, never the text; `defuse` cleans that output alone, hiding an
output that starts in a key's body up to the key's end, and a record the ledger vouched for is
vouched for again, so it still counts as the script's. A person's own files, such as the intent,
are never searched for the credential shapes.

`serve`, `shoot` and `paths` must all be set for a UI review; the screenshot command is yours, so
any tool that writes a PNG to `{out}` will do, and Playwright's CLI is one (`npx playwright
install chromium` once, or `uvx --from playwright playwright …` without Node). A page that fills in after it loads needs the
command to wait for it (Playwright's `--wait-for-selector '<css>'`), or the shot shows it empty. A
page that shows only what its data holds needs data holding each state a change could add. Name it
in `fixture`: a file or folder in the checkout, so a change that adds a state adds its data in the
same diff. Before each shot, `shots` copies it afresh to
`.sdlc/reports/shots/<change>/<label>/<role>/fixture/` and puts that copy's path, relative to the
checkout, in `serve`'s `{fixture}`, so a server that writes to its data never touches the
committed fixture or the next shot's. A fixture the checkout lacks refuses the UI review, with no
server started; seeding a database or building a repo from it is `serve`'s job.
An agent session can't answer a tool prompt, so a command its mode doesn't allow is refused, and
the agent reports it.

A run takes at most `2 + rounds × (reviewers + 4)` agent runs at the full depth (26 with the
defaults: each round's reviewers, the arbiter, the builder's rework and its two fixes of a red
gate; two more a round with `[ui]` set), and the build skill shows the number before you approve
it, whatever depth the diff turns out to need.

### Tuning the settings

`/sdlc-factory:tune`, from the main checkout, puts each of these settings beside what the factory's
own run records show, and proposes edits behind one question. `factory.py tune` prints the
figures, read-only: every key once, its value, its default, whether your file sets it, whether
changing it could lighten a review, and each figure with the `n` changes it was taken over, over
the newest `TUNE_WINDOW` (30) closed changes. A figure over fewer than `TUNE_FEW` (5) is `few`,
and the skill proposes nothing from it. The keys with figures today are the panel and its rounds
at each depth (each reviewer's lines the arbiter kept and dropped), each role's model and effort
(its spend per change), `[machine] slots` (the waits and the cores used against the share),
`[land] batch` and `moves`, and `[autopilot] debt`. A proposal that would lighten a review (a key
in `LIGHTENS_REVIEW`, judged by its effect) starts `lightens review:`. After the yes, `tune
--commit` commits `.sdlc/factory.toml` alone through `sdlc.py setup-commit`, under setup's
subject, or through its pull request where `[git] land` is `"pr"`: the base branch's file is the
one every run reads. A seed for code a setting needs, or a gap in the plugin, is a `/sdlc:idea`
or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.
The core keys that most decide how a run goes (`[commands] check`, `round_check` and
`land_rest`, and `[review] sensitive`) are its, not this skill's: `tune` runs `sdlc.py tune` once
to report their figures beside the factory's own, as `core` (null, with `core_why`, when that
run fails), and the skill's report ends naming `/sdlc:setup tune` and each of them with a measured
figure. A retrospective whose counts argue against a `.sdlc/factory.toml` value points here.

## Autopilot

`/sdlc-factory:autopilot` is for when you're away. It asks one WAIT, which names the run's goal and
bounds it: which seeds or themes it may take, a dollar cap, the hours it may run, and the highest
tier it opens, and, when the run takes seeds nobody ranked, the ranking it runs them in. On the
yes it begins the run (`factory.py autopilot --begin`, which fixes the goal, the bounds, the
ranking and the base branch's `[autopilot]` in `sdlc-factory-autopilot.json` in the git common
dir) and starts its loop
in the background (`autopilot --run`, under `sdlc-factory-autopilot-run.lock`). The script is the
scheduler: a closed terminal or a compacted session loses nothing, and a rerun of `--run` resumes
a run that hasn't ended; one that has, a cancelled one included, it refuses, naming `--begin`.

**Resuming after a crash** (755). `autopilot --resume` is safe to call at any time, as often as you
like, which is what a timer needs. It answers in one `said` line, exit 0, with one of five states:
`none` (no run), `ended` (the run's id and why it ended; it never reopens one), `running` (a loop
holds the lock), `working` (the changes a step of the stopped loop still works on), or `resumed`.
On `resumed` it starts `--run` as a process of its own, detached from whatever called it, and
returns without waiting. The loop's output goes to `loop.log` in the run's folder, after one stamped
line a resume. It never writes the run's state, so the resumed loop keeps the goal, cap, hours,
budgets and guards the yes approved, and `--begin` alone starts a run. Each reads the state again
under the lock, so a run a loop ended meanwhile is `ended`, never `resumed` (786). Neither
`--resume` nor `--run` starts a loop while another process holds a live busy lock on a change of
the run that is neither landed nor held: an orphaned builder of the dead loop is left to finish,
and a later tick carries on. A busy file no process holds stops nothing. A cancel file waiting for
the run ends it as cancelled first, the busy lock or not. A start that fails is said in `loop.log`
too. On Windows the loop is started out of its parent's job (`CREATE_BREAKAWAY_FROM_JOB`) where
the job allows it; where it doesn't, it is started without, and `said` adds that it may end with
the task that started it. `--begin` prints a `resume` (the command, the folder, `every: hour` and
a prompt to paste) for a Claude Desktop scheduled task; the skill shows it after the loop starts.
No skill or allow rule of the plugin's grants `--resume`: letting the task run it unasked is your
setting to make.

Each pass of the loop reads the off switch (`autopilot --cancel` writes
`sdlc-factory-autopilot.cancel`, read between steps and as a loop starts, so a cancel sent while a
resume is starting still ends the run; `--begin` removes one left from before), the clock, the dollars spent and both
budgets, and while a train runs it wakes at least every `PARK_SLICE` seconds to read them; takes one step for each change in flight, at most `parallel` at once, each as a
subprocess of `factory.py`: `verdicts`' next step, through the same commands the build skill runs
(`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
`Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner
for the next wave's plan while there is room (`agent --task wave`, its reply checked by the script)
and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the
plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open
outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and
`opened_by: autopilot`; and
lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
running each change's acceptance checks after its train begins, never before it: `factory.py
accept` for each change `--begin` names as still to run, on the tree as brought up, so each runs
once. A change whose checks don't pass there is held in the words a run out of time or a failure
gets, and taken out with `train --eject`, whose fault, where the train names none, is checks still
due before the commit (cause `refusal`, recorded as a change `--begin` leaves out, its way on
`/sdlc-factory:land <NNN>`, which runs them again after its yes); the rest lands. An eject
refused there ends the train with `train --stop`. It waits up to `wait` minutes for a change
nearly ready when landing them together saves a run.
Where the base branch lands through pull requests, its question says it proposes the rest as pull
requests, and a train stopped at `wait` is no stop: each change it proposed is placed `proposed`
with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
begins no other train while it waits. At its end the train is left under way, and the summary
names each proposed change with its pull request and `/sdlc-factory:land` as the way on.
Before it lands a batch it reads the train already under way, if any. The run's own (begun by
autopilot, every change in it one this run opened), standing still as a crash leaves it, is run
again: `land-check` on its live changes first, then its acceptance checks still due, then `train
--run`, their signal kinds counted towards change risk. One `land-check` would now hold, or no
longer lists, stops it with `train --stop` and is held in `land-check`'s words. Any other, or one a `train --run` is
moving, begins nothing and holds nothing: the ready changes wait, the run looks again on a later
pass, sleeping as for a parked change when nothing else runs, and once another's train stands
still with nothing else to do the run ends naming it, `/sdlc-factory:land` the way on. A ready
change whose `Close` commit is already on the base branch is counted landed. `--preview` warns
while a train is under way.

**No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
a blocking call with its raiser's first option (`answer --by autopilot`), each
ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's
`- UNCHECKED:` notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
one, and holds a change with an open look (`a look only the person answers: D<n>`). `--by autopilot` is
refused to any process but the run's own children, which the lock tells (`autopilot_running()`).
That stops a process inheriting the marker by accident (the host's check, a hook, an agent's
session, none of which gets it), not a process running as you that sets it on purpose while the
run holds the lock: no check inside the run can tell that one from the loop's child. What bounds a
misled builder is its own permissions and sandbox (`mode`), so set them as you would for any
unattended run.

**What it runs toward.** One goal (`--goal`), from one of three sources: stated by you (any text);
from the direction doc, a goal `G<n>` or milestone `M<n>` the last retrospective set, read through
`sdlc.py status --json`'s `direction`; or suggested from the register, a theme the open seeds
cluster in (`theme:<name>`). With none stated, `--preview` proposes the first open milestone with
a candidate within the bounds, else the theme with the most, and lists up to three alternatives;
the question and `shown` name the goal, so the yes approves it, and another goal is a new
`--preview`. A milestone's scope is its grouped seeds, a goal's the seeds of the milestones that
serve it, a theme's its seeds; a stated goal narrows nothing and the planner judges what serves it.
The goal only narrows what the run takes, never the bounds, the guards or what it holds.

**How it plans.** The planner is given the goal and the level, reads each candidate's entry and
the code it points at, and returns groups, each a `## <the risk it lowers for the goal>` heading
holding `- WAVE: <seed> — tier <n> — <why this order>` and `- WAITS: <seed> — <why>` lines, with
`- LEAVE: <seed> — fixed|wrong|off-goal — <what shows it>` lines anywhere. The script refuses a
plan that places a candidate nowhere or twice, a line outside a group, a tier past the level, an
empty reason, a fixed or wrong LEAVE citing no path that exists, a seed it didn't give, or more WAVE
lines than the room, and asks once more with the refusal. Under an approved ranking the brief
heads its candidates `in the order the person approved`, each with its priority, its source and
its why, and the script's order check refuses WAVE lines out of that order (`WAVE <b> comes
before <a>, out of the approved order`): the planner holds a seed back only with a WAITS or LEAVE
line saying why, never by reordering silently. A seed left is the person's: the run
never retires, files or edits it, and never offers it again; the register and the direction doc
are only read.

**What it takes.** The register's ready seeds within the bounds and the goal, in `next_up`'s order,
and the named `decide` seeds: an unranked idea (a low one included) is a candidate only when
`--seeds` names it by id, never with no `--seeds`, and then only under a ranking the person
approves. The skill's session drafts that ranking from its reading of the person's instruction, one
order across every candidate, each line `<n>. <seed> — <high|normal|low> — <named|judged> — <why>`,
and writes it to `.sdlc/reports/autopilot-ranking.md` in the main checkout (ignored by the
`.gitignore` `--preview` leaves there when a ranking is needed or `--seeds` names any, the one thing
it writes, and the run's own: never written to the register, so a seed the run leaves unbuilt stays
as unranked as it was). `--preview` reads it into `ranking` and `shown`, which gives the bounds,
budgets and guards first, then the ranking's first 20 seeds and how many more the file holds, with
how many of those the supervisor judged in scope, when any; it asks nothing while a needed ranking
is missing or has a problem, and offers `change the ranking`, which approves nothing;
`--begin --ranking <hash>` fixes the ranking the preview showed into the run's state, refusing one
that changed since, and removes the file. The run builds in that order, and its summary lists the
ranking it ran under. A priority only informs the order and the planner: nothing branches on `low`.
A seed whose `Issue:` line names a public issue only when `--seeds` names it, since its text is an
outsider's and nobody reads it before it is built. Such a seed is opened with the `closes:` line
`/sdlc:intent` writes, less the issue the change took as its own, which the records ledger keeps
and `preflight` names as `filed` (585), so its landing carries the `issue` signal and the issue is
closed; one whose
`Issue:` line can't be read is held before any agent runs.

**What it holds**, unlanded, with nothing that depends on it built: a change touching the code
the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's
`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
later steps would run; a change touching a path in `guards` (unset, the policy and review docs,
`[review] irreversible` and `[review] sensitive`); one any agent's reply says can only
be built by breaking a contract (`- CONTRACT:`) or would be far simpler with one relaxed
(`- RELAX:`), which the spec-writer, builder and approver are asked for only under autopilot; an
approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
excludes or the train stops on; one whose own acceptance checks failed, or ran out of time, which it
never runs again (`its acceptance checks timed out`); one with an acceptance check the read-only
list refuses, or with
skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
read, which only you weigh; one whose own diff sets what a close runs (a `commands` signal), held
as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
answer, kept change or carried fix the build doesn't follow yet, or a running or stopped patch
round), held as
`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
held as `a requirement only the person adds: D<n>`, and a run that names `amend`; a blocking line
recommending `change R<n> to:` or `drop R<n>`, and a run that names `rewrite`, held as `changing or
dropping a requirement is the person's`; and a blocking call with no recommendation, or one
recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
is still handed back at `stage: test`, as the supervisor's own run leaves one, so
`/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
a move the hold couldn't make is retried as the run ends.

**The budgets** are the script's, never a model's: review debt sums its calls' weights
(`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
spent, no agent session starts at all. The dollars are each change's `runs/costs.jsonl`, kept in
the run's state as last read, and once it lands read again from its own commit, its landing agents'
included, so a change whose folder its close removed still counts. A budget, the dollars or the
hours spent while a train runs, or a cancel, sends `train --cancel` once: the train stops after its
step in flight, its unlanded changes put back at `stage: test` and held naming the budget, and the
run never runs it again; where a change in it is already proposed, it is left under way instead,
never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
ways on; `--begin` then works. One that finds the lock taken writes the file, then tries the lock
again for up to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe)
can't leave the cancel unread: it answers `cancelling` only while a loop still holds the run
(786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the
run is cancelled (`CANCEL_DONE`); `nothing cancelled` is said only of a run that ended for another
reason. `--begin` keeps a digest of every file of the code the run runs, wherever the plugin is
read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand,
an edit, a `claude plugin update`): one run never mixes versions.
The run ends then, or when no candidate is left, or on a
cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
it ran and what it cost, the register's count at the start and the end with what was filed and
drained (and "The register grew faster than this run drained it" when more was filed), its goal,
each wave's plan and what waits, what landed, each change with the approver's notes its landing
commit carries (those on what went unchecked first), what is mid-build and where, what is held and why,
the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
it, and the risks to weigh. A call you disagree with is
fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
a session on Fable: `--begin` refuses while the base branch's `[models]` names it. Autopilot never
spends a person's stop either: `factory.py rerun` refuses as its child, so a change whose session
you stopped stays stopped for you.

### Why these defaults

The light depth's reviewers and the reviewers' model were chosen from what four light factory
runs' landings caught that their build rounds had passed, read from each change's records (its
`runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):

| Change | Tier | Build rounds | Ran in the rounds | The landing kept | A build round would have caught it with |
|---|---|---|---|---|---|
| 124 | 1 | 2 | code, ui, ux on haiku | ui: a heading outranking the drawer's title; ux: an unlabelled checkbox | the same ui and ux reviewers, on sonnet |
| 125 | 1 | 1 | code on haiku | behaviour: "no gate configured" said when no base branch was read | the behaviour reviewer, absent from the light depth |
| 129 | 2 | 1 | code, test on sonnet | test: no test for a rule the landing's rebase added | none: the code it named came with the rebase |
| 131 | 1 | 1 | code on haiku | nothing; its landing gate failed on a machine path in a record | none: not a review's miss |

- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
  it after a rebase, so in a build round its catch costs a rework, not a change shipped by hand.
- **The landing's behaviour review runs only where it can catch something** (651): after every
  rebase, but where a full-depth behaviour review passed the run's last round, no patch round is
  done and the gate is green on its first run, no red at landing before it. Its one catch in 81
  landing rounds (556–644) came on a light change, which keeps it; `land-verdicts` names the
  review left out, and why, and the landing question and the board say so.
- **The light depth runs no test reviewer** (651), at either tier: it caught nothing there in the
  window, and its one catch came at the full depth. 129's miss, which once kept it out of a Tier
  1's light rounds alone, came with the landing's rebase, which no build round sees.
- **Every scaled reviewer runs on sonnet**, haiku nowhere unless `[models]` names it: 124's ui and
  ux reviewers were already in its rounds, so only the model could see more.
- **`[light] rounds` stays 2 and `rounds` 3**: each miss came from rounds that passed, not rounds
  that ran out.
- **The builder may skip the added light reviewers, never `code`** (569): reviewers were the
  window's largest cost after the builder (2026-12-24: behaviour 103 runs, test 63 at Tier 2),
  and a diff that only edits prose or a test needs fewer of them. The builder has read the diff it
  wrote, and the landing still runs behaviour on every light change, so a skipped build-round
  behaviour review moves a catch to the landing rather than losing it. The retrospective's escape rate by
  panel (`chosen` against `light` and `full`) is the measure: a rise is the case for setting
  `[light] reviewers`, which makes nothing skippable.

`/sdlc:retro` counts how often this holds, as `Landing catches: k of n factory-reviewed changes`,
so the next change to these defaults can be decided from a window of runs.

## Mechanism

`scripts/factory.py` does what isn't left to a model: which change a session is in and whether its
stage allows the step, where `HEAD` was, what verdict each review holds, the arbiter's
answers, the ledger, the depth the diff calls for, and which step the loop takes next (`build`,
`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,
`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
waited out (`park --wait`) or cleared past its deadline (`park --clear`); a Tier 1 change upgraded
to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
`upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
`build/land-<n>.build.md`), and an agent's full run of the check, one row in the records ledger,
which `snapshot` may take as the round's attempt (`check`, `take_check()`),
through one function (`_run_check()`), the only places it runs a host's command (but for
`open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
`[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base
branch's `[land] probe` for each change from a fresh base tree, read-only and with no prompt,
`landing.run_probe()`), each heavy step holding its weight of
`[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
`resolve`, which first pull the local base from the remote's, 681, as `sdlc`'s `pull-base` does
alone at a train's begin under `land = "pr"`, 683: the factory makes no network call of its own); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
(`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
`cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready
to land and their order (`ready`); each change at `stage: build`, the step its supervisor owes
it, whether anything runs on it and whether it is stalled (`sweep`, read-only, from
`runs/owed.md` and the busy locks, which the build skill reads after a context summary), and
beside them each change's live agent session, its `runs/<agent>.sessions`
newest id matched in one `claude agents --json` a sweep, and a `disagree` line where the lock and
the session differ, shown and never a vote; the landing's batch, its
signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
`--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
pair's upper round aside; `train --run`, the
loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
`agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
`land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
`patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
`patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
each recording its step before the commit; the loop runs `accept` itself only as stacked and
cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
checks cleared before a change leaves its build (`precheck`, run only when every command is on the
read-only list, else held, though most such checks are told to the builder first, `fix`, and
rewritten onto it; an attempt recorded either way and never a landing step, so the
landing's question shows them passed, carries no risk signal for them, and runs them only again as
stacked); for the eval and the
review, which bugs escaped and through which diff
(`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
parsing, pinned by tests. Every reader of the register reads its text through one function,
`register_text()`: the file, or, where `sdlc.py config` says `register.backend` is `issues`, what
`sdlc.py entries` prints, a seed's design notes then read by `entries --notes` (558). A run's
records are the exception: they are read in `sdlc`'s
`scripts/run_records.py` alone, which both scripts load by path, the factory from beside the
`sdlc.py` of its own version (`sdlc_path()`), so a record the factory adds or changes is parsed in
that one module. Every command loads it as it starts, so without the `sdlc` of its own version
beside it, the factory runs no command: it exits 1, saying why in one line. For `fresh`,
`upgrade`, landing, the seed path (`config`, `status --json`, `new` and `sync`) and autopilot
(`new`, `status --json`, `config`) alone it runs that `sdlc.py` (`sdlc-path`: the clone's, or
the cache's), so ship, base, upgrade, new and close have one implementation; another version is
refused.

Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
`scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

Your stop of one running agent session (629) is `stop <NNN> [--role <role>]`, which no skill's
rule grants, so the harness asks you first. Each `agent` writes a session record beside its busy
lock in the git common dir, `sdlc-factory-session-<change>.<token>.json` (its role, task, round,
session, start and, for `--task decided`, the decision it answers), for as long as its `claude`
runs; `stop` writes a stop request for the one live
session it names, `sdlc-factory-stop-<change>.<token>.json`, and waits up to 30 seconds for its
lock to go free. Either file counts only while the same token's busy lock is held, and the next
`_busy()` of the change removes one whose lock is gone. `stop` signals nothing and reads no pid:
the session's own `agent`, polling every second, ends its `claude` (`SIGINT`, then a kill after
10 seconds; `terminate()` on Windows, and past a kill or `terminate()` reads the rest of its
output for at most 5 seconds, then closes its pipes, so a child of its tools holding them open
can't keep the busy lock held; the timeout's kill reads the same way), records the cost so far
in `runs/costs.jsonl` marked `"stopped": true`, and, for a build-loop step at `stage: build`,
leaves the vouched `runs/stopped-by-person.md` (`ROLE:`, `TASK:`, `ROUND:`, `SESSION:`, `AT:`),
which `verdicts` reads as a `stop` whose way is `rerun`, yours. `start --for build` then gives
`stopped`, the question names the step, and after its yes `rerun <NNN>` spends the record with a
vouched `RERUN:` line, so the loop names the step again. A gate, check, precheck, landing or patch
round's session is never stopped this way: a landing's loop has `train --cancel`.

The evidence record (the session's calls read from its stream, the record `agent` writes, its
redaction, a pipe's stage exits, and `evidence_problems()`, the one judgement of it) lives in
`scripts/evidence.py`, loaded and bound the same way. Its docstring is the record's rules: change a
rule there, not here.

The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
rules and what `ready` lists: change a rule there, not here.

What a build waits on (`depends_on:` and the open changes that touch what it names, with each
overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
a rule there, not here.

The settings beside what the runs show (`tune`: the window, each key's figures, `few` and the keys
that can lighten a review) live in `scripts/tuning.py`, loaded and bound the same way, reading
every record through `run_records.py`. Its docstring is tuning's rules: change a rule there, not
here.

The `/code-review` trial (the key, the take-in, the round's models and order, the scratch, the
reader of `/code-review`'s reply, the pooling, the marks, and `trial`'s report, result and sample)
lives in `scripts/trial.py`, loaded and bound the same way, so it can be taken out whole. Its
docstring is the trial's rules: change a rule there, not here.

The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
records they leave, admission by measured fit, and the memory and CPU readings) lives in
`scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
*One machine budget* and `MACHINE.md` say what a person sees of them. Its constants stay in
`factory.py`, but for its records' names, read in `run_records.py`.

The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.

Every host command and agent session the factory starts (the check and the build, the worktree
setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets its environment from one helper,
`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
`SDLC_CPUS` for the check, the build and `claude` alone, and for each Bash call `command-run`
holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
or a remote check keeps the session's `SDLC_CPUS` and is told of no weight); a session's own
`CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept, as is the person's
`CLAUDE_CODE_EFFORT_LEVEL`, and it sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. It starts from `host_env()`, which leaves out the plugin's own virtual
environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

The landing's own code (`land`, `land --close`, `land --patched`, `land-check` and
`land-verdicts`, the one place
the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
binds to a live view of its own names; its docstring says where the line between the two falls.
It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to
`landing.py`; a two-change `FAULT`'s proof and the paired rounds it opens (`_fault_proof()`,
`_pair_step()`, `_set_aside()`) are its too. The patch round's commands (`patch`, `patch-verdicts`)
and their own readers live in
`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
`run_records.py`. Which patch round made each edit outside the change folders, the question a
landing, the train's pairs and a round's opening all ask, has one reading, in
`scripts/round_edits.py`, loaded and bound the same way and listed in this repo's `[review]
sensitive`; it only reads, the commit and every record staying in `landing.py`. The train's
states and each change's in it (`TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE`) and a change's stages
(`STAGE_LIFECYCLE`) are declared in `run_records.py` too, and
`docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
there, not here.

The build loop's one reading, `loop_state()`, which `verdicts` prints and `agent` builds its
prompt from, lives in `scripts/run_state.py`, loaded and bound the same way: what `verdicts`
decides from (the rounds alone, and the few vouched state files it names) and the helpers only it
calls. Its docstring is the reading's rules: change a rule there, not here.

A few rules hold across those modules. A gate, build or accept record is read as a verdict only
while the records ledger in the git common dir vouches for it (`vouched()`, `RECORDS_LEDGER`),
which its writer appends to before it writes, so a record written in a worktree is never one. A
reply's evidence is judged by `evidence_problems()` alone, from the record `agent` writes from
the session's own stream (`build/*.evidence.md`, vouched), never the reply's own lines.
The one stop a run mends is a reply whose session ran nothing or whose record can't be trusted,
one holding verdict or decision lines
that disagree, none of them first, or none at all, a READY decision that leaves an open default it
may not carry to the landing, an ESCALATE with no reason the script reads, or a `verified.md` the
script can't read: mended once a round for each role, a landing round counting as its own
(`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). A reply still unread
after its mend is a `reask` stop, one fresh session of that role a round, the landing's counted
apart, run only behind your yes (`--task reask` or `--task land-reask`, recorded there too), and
after it `hand`, shipped by hand. The builder's sub-agents are `Agent(Explore, Plan)` alone. The
train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and
`--aside` while held.
`Sdlc-Landed: by=auto` is written as a key and value, never a bare word, which the trailers'
parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's
own values over it, so a hook git fires finds your `python`.

### What sdlc reads and writes of the factory's

`factory.py` never imports `sdlc.py`, and `sdlc` never runs `factory.py`. Each reads the other's
files with copies of its parsing (`risk_paths()` and the regexes included), pinned by tests, but
for a run's records: those are read in `scripts/run_records.py` alone, which both scripts load,
the factory through `sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the
landing, needs the `sdlc` of its own version beside it and runs no command without it; and no
other core file names a record (`tests/test_modules.py`). Of the factory's, `sdlc` reads only
these, and writes only the three files the hand gate writes for the factory to read, and the design
notes both keep:

- **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
  `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
  (`run_records.handbacks()`, 518), `runs/builder.sessions`, whose presence makes a Tier 2's
  `plan.md` its builder's choice (`run_records.built_by()`, 597), and, for the hand gate, the base
  branch's `[machine] slots` (never `gate_jobs`, which is no longer read: `[machine] slots`
  replaces it) and the machine slots' lock files (`_machine_at()`, `_hand_slot()`).
- **The base branch's `factory.toml`**, for setup's drift of the keys the factory is dropping or
  has dropped (`FACTORY_KEYS`, `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of
  `key_line()`, pinned).
- **The three files core writes**, their names and readers `run_records.py`'s: the hand gate's
  line in the factory's records ledger in the git common dir (`_vouch()`, its line
  `run_records.ledger_line()`, the factory's own); the hand gate's ticket in the gate queue there
  while it waits, its cause and which wait it is noted (`_note_cause()`, 665); and the hand gate's
  hold there while it holds
  its slots (`_take_hold()`, `_hand_slot()`, 309, 374).
- **The gate queue's tickets and the person's urgent marks**, for the hand gate, `status` and the
  board (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
  (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
  (`machine_use()`, 359, 366).
- **The `claude` version the newest per-command session ran under** (`CLAUDE_SEEN`), for
  `status`'s newer-`claude` note (425).
- **The last warning a remote printed** (`REMOTE_WARNING`, `SDLC-REMOTE-WARN:`), for `status`'s
  `⚠` line under `■ Machine` (`read_remote_warning()`, 602).
- **The owed record each factory command leaves as it ends** (`runs/owed.md`) and the busy locks
  each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried
  read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
  removing one but the hand gate's own. A missing owed record at `stage: build`, a run that ended
  before its first, reads `runs/step.md` for the step it was at (`_stall_reading()`, 524).
- **The session record of a builder acting on your answer** (`SESSION_GLOB`), a `decided` or
  `direct` task's, counted only while its busy lock is held, for the board's track and `next` and
  `status`'s line (`answer_running()`, 638).
- **A run's open defaults in `decisions.md`**, which, at ship's yes alone, it ticks in the
  landing's own form (`cmd_ship()`'s `--confirmed`, 254).
- **The train's run lock**, for the board and `status` (`train_run_held()`); the train state
  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
  (`deploys_of()`, 463), and for `status`'s Train section, each change's state in it
  (`run_records.train_members()`), whether the marshal added it mid-train (`joined`), a live
  one's step read from its `runs/land-step.md` (`train_of()`, 524), and each change the train
  proposed for the next landing, with why (`next`, `run_records.train_next()`, 604); and the
  train log in the git common dir (`TRAIN_LOG`), for close's split
  of `ready_wait` by cause (`_ready_split()`, 308).
- **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
  board's *Your instructions* (`instructions()`, 434).
- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
  `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
  `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
- **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
  (`seed_drafts()`).
- **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
  `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
  and its `open-seed` removes them. With the register on GitHub issues they are a comment on the
  seed's issue instead, which `seed` reads through `sdlc.py entries --notes` and nothing removes.
  A change's, `.sdlc/reports/notes.md` in its worktree, are written by `open-seed` or by core's
  `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
  still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's
  `spike --end` appends its section to the filed ones, never rewriting what is there.
- **A change's spike rows**, `runs/spike.jsonl` on its branch, which close reads through
  `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-figures`,
  which `spike --end` runs for a row's figures, so transcripts are read by `metrics.py` alone.
- **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
  ship's UI review (`_ui_at()`, `_current_shots()`), never the base set in its `base/` folder,
  whose layout no `<label>/<role>/shots.json` glob matches.
- **Its skill folders' names and `factory.py`'s `@command` names**, as text, for the
  retrospective's `surface` (`COMMAND_RE`).

## License

MIT. The agents adapt material from [Agent Skills](https://github.com/addyosmani/agent-skills) by
Addy Osmani, under MIT: see `NOTICE`. The loop's shape is the idea behind zazencodes' "Software
Factory for Claude Code"; no text of it is used, since it carries no license.
