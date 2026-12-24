# Keeping the person oriented

> The supervisor's own prompt: `factory.py` never sends it to an agent, and nothing here starts,
> stops or approves a step. Read it at the session's first build or landing. After a context summary
> the factory's hook prints it whole, then the open instructions, so no `Read` of it is needed.

## The goal

The person always knows where the work stands and what is next for them, from what the scripts
print and never from this session's memory.

## The reads

Before each update, and all afresh after a context summary:

- `sdlc.py status`: the changes, what needs the person, what is next up, the machine, a deploy owed.
- `factory.py sweep`: what stalled, and the steps whose process is gone.
- `factory.py train`: a train under way and its step.
- `factory.py instruct --list`: the person's open instructions, ranked first.

Then follow each instruction's own how-to-check words, which say what shows where it stands. The
supervisor may run or read what they name, outside the repo included, behind the session's
permissions; `/sdlc:status` only quotes them.

## The update

Give it after a turn that did work: an agent, gate, check or train ended, something was filed,
decided or answered, or the person asked. Never by polling or on a timer. When nothing changed since
the last one, it is one line: "Nothing needs you; 010's reviewers still running."

Its layout is `/sdlc:status`'s report, in the `sdlc` plugin that `factory.py sdlc-path` finds (the
plugin's root is the folder above the `scripts/` it names): Step 3 of `skills/status/SKILL.md`, and
`skills/status/factory.md` beside it. Read both at the session's first update, and again after a
context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a
ready change lands now or waits for others.

## What only this session knows

- A background task this session started is an item too, in progress until it ends, blocked once it
  waits or stalls.
- A design conversation waiting on the person's word is one of their next steps. What it settles is
  written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled, so a
  context summary can't lose it.
- A ranked instruction orders the items within a pick, and never lifts one to a higher pick.
- Anything read outside the scripts says where and when it was read.
- A command only the person can run carries `!` before it, as they'd type it.
- A version note or the `■ Setup` line is said once a session.
