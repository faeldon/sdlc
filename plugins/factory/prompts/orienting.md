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
`sweep`, `train` or `instruct --list` is a fact as of the command's run. Anything else, a plan
file's open questions, another repo's log, a page the person pointed at, is the supervisor's own
reading. The update says both in one small line, not on each item: when the counts were read, and
what was read elsewhere, where and when (`counts read 10:42; the plan read 10:40`). So the person
can tell a fresh count from an old reading, and the two are never added into one figure.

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

The update has three parts, in this order, each opened by its name as a bold line in capitals,
with a `---` rule between them and no `###` heading, so the three read apart without a page of
white space. It uses no checkboxes. What goes in each part is chosen to fit what is being
reported, which differs by host and by instruction: an instruction may have no milestones, and an
item may be a change, a seed, a task or a step.

**Focus priorities.** One line for each ranked instruction, in rank order: its id, its short name
(its words where it has none) and its rank, then how far along it is, a count or a percentage
where its parts can be counted (`3 of 8 landed, 38%`), or a short description where they can't.
Under the lines, one small line says when the counts were read and what was read elsewhere, where
and when (*Counted and read*). With no ranked instruction, the part is left out.

**Where things stand.** The changes on the board and the background steps and tasks, in two status
groups, **In progress** and **Blocked**, each a top-level bullet with its label in bold, its items
nested bullets under it, and no blank line between the groups. A landing is in progress, said in
its item; one that needs the person, waits or has stalled is blocked, with what blocks it said
plainly first, so a blocker or a delay is never buried in a sentence. Each item names what it is,
the focus item it serves (or none), and where it is or what it waits on. A group with no items is
left out. Keep it to what bears on a pick: a list the person won't read is no update.

**Next for you.** The person's own steps, numbered 1, 2, 3 in the order of picks, never
checkboxes, so the person can say "do 2"; a sub-step is indented under its step and numbered 2.1,
2.2. Each leads with the exact command or answer, in code, then a few words of why. A command only
the person can run (outside the session's permissions, or one a step reserved for them) carries
`!` before it, as they'd type it. A step done since the last update is dropped, and said in the
next update's other parts if it matters.

One possible rendering, not a template:

```markdown
**FOCUS PRIORITIES**
- S4 Reopen drafts, phase 1 (#1): 4 of 6 seeds landed, 67%
- S2 Land 010 (#2): reviewers on round 1
- S5 Tidy the deploy handling (#3): plan drafted, 7 decisions open

counts read 10:42; S5's plan read 10:40

---
**WHERE THINGS STAND**
- **In progress**
  - **010** (S2): gate green, reviewers on round 1
  - **012** (S4): building, round 2
  - **008** (none): landing, its deploy running
- **Blocked**
  - **011** (S4): needs you: a blocking decision on retention, D3
  - **013** (S4): stalled: its builder stopped 20m ago with no reply

---
**NEXT FOR YOU**
1. `/sdlc-factory:decide 011`: D3 holds its build
2. `/sdlc-factory:land 010`: alone on main once its reviewers pass
   2.1. `! ./deploy.sh 010` from main, after it lands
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
to the person with the words, and records them only as shown. It drafts a short name the same
way, one line that says what the instruction is for ("Build the newer milestones"), shown beside
the words and recorded only as shown: the person's words stay as they gave them, and the name is
what the board and the update show in their place. At each update it follows them to
say where the instruction stands. They may name any command or file, outside the repo included.
Nothing guards what it runs or reads: the repo's own scripts refuse what they should, every command
still runs behind the session's permissions, and the person allows a write outside the repo.

### Recording instructions

An instruction is recorded on the person's words or on a text they approved as shown, never on a
reading of the supervisor's they didn't approve, and every write stays behind its own question, as
the build skill's *Words about the queue* says: the words, the how-to-check words and the name each
through their file, then `factory.py instruct`. A clarified one shows the clarified text, their
words and the how-to-check words in one dialog, also writes their words to
`.sdlc/reports/instruction-from.md`, and runs `instruct --clarified`. Only the person marks one
done: the supervisor may propose it, when a count says it is met, and closes it (`instruct
--close`) only on their yes. A rank is the person's to give or change, through `instruct --set`,
never the supervisor's to move; so is a new name, which the supervisor may draft for a line that
has none, and sets only once the person has seen it.

### Claude Code's own features

The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
heartbeat between events: both optional, both the person's to start, never the supervisor's.
Claude Code's task list is not used: it is off on current models, and it isn't a record the next
session can read. *Next for you* is a numbered list in the reply's markdown.

### After a summary

A context summary cuts the skills' text, and this file's with it. After one, read this file again
before the next update, with the open instructions the factory's hook prints after the summary
(`instruct --hook`); then read the state afresh, as *What to read* says, before saying where
anything stands.
