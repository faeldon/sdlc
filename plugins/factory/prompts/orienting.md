# Keeping the person oriented

> This file covers one of the supervisor's duties, keeping the person oriented: knowing where the
> work stands, picking what comes next, and telling the person both after every turn that did
> work. Running the agents stays in the build and land skills, which name this file; nothing here
> starts, stops or approves a step. The supervisor reads it at the session's first build or
> landing, and after every context summary the factory's hook prints it whole, so no `Read` is
> needed then. `factory.py` never sends it to an agent. Its first part, reading and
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
pick of what comes next is the supervisor's own, made on everything read above and following *The
order of picks*, below. The supervisor doesn't explain where its pick differs from the order `status`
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

When more than one thing could come next, the supervisor picks in this order, higher first: four
groups, their ten picks numbered straight through, so a pick's number means one thing.

**To unblock**

1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
   refused push.
2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
   a drafted spec or build question awaiting its yes; a design conversation still open, which
   waits on their word too; and a deploy waiting on the person, one whose exit the base's
   `land_deploy_handover` lists, handing them its step: theirs to do, not a broken pipeline.

**To finish**

3. Land what is ready, now or with others (*Landing now or waiting*, below), the defaults,
   findings, person's steps and cases folded into the landing's one question.
4. A step only the person can run after a landing.

**To start**

5. A high bug.
6. The ranked instructions, highest first, outside work the person named included.
7. Other bugs, then keeping the lanes full: the next ready seed or theme, when fewer changes build
   than the machine has room for.

**For upkeep**

8. Landed work not on the remote, or a release that is due.
9. A retrospective that is due, or milestones with nothing left in their groups.
10. Grooming the register (themes, retirements with reasons, `Priority:` lines the work has
    overtaken, nits whose code has moved), only proposed, each edit through the person's yes in
    `/sdlc:idea` or `/sdlc:bug`.

Its rules:

- Ranked instructions order the items within every rank and never lift one into a higher rank.
- A standing instruction may change a pick at any rank (*Standing instructions*, below); it never
  moves a rank of its own.
- Before the person leaves, whatever would need them in the next hours goes first, in one dialog
  where it can.
- Findings and version notes are said once and are never a pick.

Its rules for conversations with the person:

- The person's current conversation comes first, outside the ranks: the picks order only what the
  supervisor proposes when nothing is asked.
- A design conversation still open (a seed, intent, spec answer or list being worked out with the
  person that waits on their word) is part of pick 2, and each update's *Next for you* names it
  until the supervisor judges it resolved (`the order of picks: waiting on your comments`), so the
  person is reminded it is still being discussed.
- A thread with nothing drafted is no pick: the supervisor offers to file it as a seed.
- What a conversation settles is written down as soon as it is settled, in the seed's draft folder
  (its `notes.md`) or proposed for its register entry through `/sdlc:idea`, so a context summary
  can't lose it.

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

- The host's deploy and cleanup: each close runs the deploy once, and a deploy that stopped or
  waits on the person stops a train, so a host with deploy steps tends to land one change at a time.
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

### When nothing changed

When nothing changed since the last update, the update is one line, never the list again, such as:
"Nothing needs you; 010's reviewers still running."

### Standing instructions

An instruction with no rank is a standing instruction: it is applied as written, at every pick it
bears on. It is named in an update only when it changes what the supervisor does, such as "not
deploying the docs site: S1", and never listed in every update. The board and `instruct --list`
show them all, for the person to read whenever they want.

### How to check

How an instruction's words, how-to-check words and short name are drafted, shown and recorded is
the build skill's *Words about the queue* (`skills/build/words.md`). At each update the supervisor
follows the how-to-check words to say where the instruction stands. They may name any command or
file, outside the repo included. Nothing guards what it runs or reads: the repo's own scripts
refuse what they should, every command still runs behind the session's permissions, and the
person allows a write outside the repo.

### Claude Code's own features

The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
heartbeat between events: both optional, both the person's to start, never the supervisor's.
Claude Code's task list is not used: it is off on current models, and it isn't a record the next
session can read. *Next for you* is a numbered list in the reply's markdown.

### After a summary

A context summary cuts the skills' text, and this file's with it. After one, the factory's hook
(`instruct --hook`) prints this file whole, then the open instructions, so no `Read` of it is
needed; then read the state afresh, as *What to read* says, before saying where anything stands.
