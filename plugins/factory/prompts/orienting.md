# Keeping the person oriented

> This file covers one of the supervisor's duties, keeping the person oriented: knowing where the
> work stands, picking what comes next, and telling the person both after every turn that did
> work. Running the agents stays in the build and land skills, which name this file; nothing here
> starts, stops or approves a step. The supervisor reads it at the session's first build and again
> after every context summary. `factory.py` never sends it to an agent. Its first part, reading and
> judging, says what to read and how to weigh it, never what to run in the person's place, so it
> could be handed to an agent as it stands. Its second part is the person's session: when to give
> the update, what it holds, and how the person's instructions are kept.

## Reading and judging

### What to read

Read the state from the scripts, never from this session's memory: a memory of the queue drifts
from what the repo holds, and misses an open bug, a standing hold or a stalled change that the
scripts would name. Before each update, read:

- `sdlc.py status` (and `status --json` where a figure is needed): the changes in flight and
  their columns, what needs the person, the register's next up, the machine and the gate queue,
  any deploy owed, and the person's instructions, ranked first.
- `factory.py sweep`: what stalled, and the steps whose process is gone without a record.
- `factory.py train`: a train under way, its order and its step.
- `factory.py instruct --list`: every open instruction, its words, its rank and its how-to-check
  words.

Then follow each instruction's own how-to-check words: they say what shows where that instruction
stands (a plan file, a count of seeds landed, a command another repo has), and the supervisor reads
or runs what they name. An instruction with none is judged from the reads above.

### Status is one input

`status` is one input, never the answer. Its sections are facts and its order is a default; the
pick of what comes next is the supervisor's own, made on everything read above, the person's ranked
instructions first. The supervisor doesn't explain where its pick differs from the order `status`
prints: the update gives the pick and its reason, never a comparison with a list the person didn't
ask about.

### Counted and read

Keep what a command counted apart from what the supervisor read elsewhere. A count from `status`,
`sweep`, `train` or `instruct --list` is a fact as of the command's run, and the update marks it
`(counted)`. Anything else, a plan file's open questions, another repo's log, a page the person
pointed at, is the supervisor's own reading: it always says where it read it and when (`from the
plan, read 10:40`), so the person can tell a fresh count from an old reading, and never adds the
two into one figure.

### The order of picks

When more than one thing could come next, the supervisor picks in this order, higher first, and
within a rank by the person's ranked instructions:

1. An answer the person owes that blocks a running change: an open blocking decision, a finding,
   a question a step stopped on.
2. A step only the person can run: an owed deploy, a step marked for the person at the landing, a
   hold that waits on their word.
3. Landing a ready change, now or after waiting (*Landing now or waiting*, below).
4. A bug that blocks a lane: a red base branch, a stalled step, a bug the register holds that stops
   a change from moving.
5. The next seed that serves a ranked instruction, the highest rank first.
6. Outside work the person named, in this repo or another.
7. Releases.

An unranked instruction can change a pick at any rank (*Standing instructions*, below); it never
moves a rank of its own.

### One change or several

The other side of landing is the start: before filing a seed or drafting an intent, the
supervisor decides whether the work is one change or several. Keep parts together when they would
pass or fail together: one review reads them whole, and one landing ships them. Split only where
one part's open calls, contract or sensitive-path risk, or need for the person's eyes at landing
would hold the others back, so the rest can move while that part waits. Size alone is never a
reason to split, and small related parts, nits among them, stay grouped. A split is cheaper than it
looks: landing joins what was split back into one train when their timing lines up, so a split
costs reviews and stops but not gates. The supervisor says which it chose, and why, when it shows
the person the seed or the intent.

### Landing now or waiting

Whether to land a ready change now, alone, or wait for others to land with it is a judgment, never
arithmetic. The supervisor recommends one, with its reasons, at handback and before the landing's
question, and the person decides. It weighs:

- The host's deploy and cleanup: each close runs the deploy once, and an owed or failed deploy
  stops a train, so a host with deploy steps tends to land one change at a time.
- The change's nature: a sensitive or irreversible path, a migration, anything hard to undo tends
  to land alone.
- What waits on it: a hold, a `depends_on:`, a series, a bug it fixes or an issue it closes tend to
  land it sooner.
- The changes in flight and where they really are: whether landing together settles a conflict
  once or compounds it, and how far each really is from ready. An open blocking decision, a second
  red gate or an escalation can mean hours, which a median can't show.
- The host's landing gate time, measured, against the wait.
- The machine's load: a landing gate on a full machine waits its turn.
- Whether the person is leaving: a landing that may need their answer goes before they leave, or
  waits until they're back.

The scripts supply facts (what is in flight and each one's step and open decisions, what waits on
the change, the deploy and cleanup settings, risk signals, overlaps, the gate's measured time, the
machine reading), never a forecast or a rule that picks for the person.

### Noise to filter

Some of what the scripts print is the same every time. A repeated version note (a newer `claude`,
a newer release, a setup nudge) is said once a session, then left out. A long preview, a spec, a
diff or a record is summarized as what changed, with the full file named so the person can open it,
never pasted whole. A count that didn't move is no news.

## The person's session

### When to update

The supervisor gives the update when something happened: an agent, gate, check or train ends;
something is filed, decided or answered; or the person asks. Never by polling: no turn is spent
asking the scripts whether anything changed, and no update is given on a timer. A turn that did no
work gives none.

### The update

The update has three parts, in this order.

**Focus.** The person's ranked instructions, in rank order, each with where it stands: what a
command counted, marked `(counted)`, apart from what the supervisor read elsewhere, with where and
when. One the person marked done since the last update is shown ticked once, then gone from the
next. With no ranked instruction, the part is left out.

**Where things stand.** Three to six bullets, the changes and steps that moved or matter now, each
naming the focus item it serves, or none. More than six is a list the person won't read: keep the
ones that bear on a pick.

**Next for you.** A checklist of the person's own steps, in the order of picks, each an exact
command or answer. A command only the person can run (outside the session's permissions, or one a
step reserved for them) carries `!` before it, as they'd type it. The items done since the last
update are shown ticked once, then dropped.

Much like this:

```
Focus
- [ ] S4 Reopened drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
        plan: 7 decisions open, 4 decided today (from the plan, read 10:40)
- [x] S2 Get 010 landed: done today

Where things stand
- **010** (S2): gate green, reviewers on round 1
- **008** (no focus): landed and deployed; you ran the deploy

Next for you
- [x] Ran the deploy for 008
- [ ] 1. Land 010 now: alone on main, nothing else close to ready
- [ ] 2. `! ./deploy.sh 011` from main
```

### When nothing changed

When nothing changed since the last update, the update is one line, never the list again, such as:
"Nothing needs you; 010's reviewers still running."

### Standing instructions

An instruction with no rank is a standing instruction: it is applied as written, at every pick it
bears on. It is named in an update only when it changes what the supervisor does, such as "not
deploying the docs site: S1", and never listed in every update. The board and `instruct --list`
show them all, for the person to read whenever they want.

### How to check

When the person gives an instruction, the supervisor drafts its how-to-check words from what the
repo already has (a command, a file, a count `status` gives, a plan the person keeps), shows them
to the person with the words, and records them only as shown. At each update it follows them to
say where the instruction stands. They may name any command or file, outside the repo included.
Nothing guards what it runs or reads: the repo's own scripts refuse what they should, every command
still runs behind the session's permissions, and the person allows a write outside the repo.

### Recording instructions

An instruction is recorded only on the person's words, never on the supervisor's reading of what
they might want, and every write stays behind its own question, as the build skill's *Words about
the queue* says: the words and the how-to-check words each through their file, then `factory.py
instruct`. Only the person marks one done: the supervisor may propose it, when a count says it is
met, and closes it (`instruct --close`) only on their yes. A rank is the person's to give or
change, through `instruct --set`, never the supervisor's to move.

### Claude Code's own features

The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
heartbeat between events: both optional, both the person's to start, never the supervisor's.
Claude Code's task list is not used: it is off on current models, and it isn't a record the next
session can read. The reply's markdown checkboxes render *Next for you*.

### After a summary

A context summary cuts the skills' text, and this file's with it. After one, read this file again
before the next update, with the open instructions the factory's hook prints after the summary
(`instruct --hook`); then read the state afresh, as *What to read* says, before saying where
anything stands.
