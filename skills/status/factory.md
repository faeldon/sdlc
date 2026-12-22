# Status, with the factory enabled

> What `/sdlc:status`'s report adds when `status` printed `■ Factory: enabled`: how to judge what the
> factory's changes need. `SKILL.md`'s Step 3 keeps the layout and the order of picks; this fills
> them in. Every fact here comes from what `status` already printed: run nothing more, and never
> open a change's folder.

## The groups

Fold the columns `status` printed into three groups under WHERE THINGS STAND, in place of the
board's own, an empty one left out. It is a fold of what is printed, never a second reading of where
a change is:

- **In progress**: Planned, Designing, Building and Landing.
- **Ready**: Ready.
- **Blocked**: Stalled, Needs you, and any change whose line says it waits on another. What blocks
  it comes first in its item.

**Next up** still follows them.

## The ranked instructions

Each line under FOCUS PRIORITIES also says how far along it is: a count where its parts can be
counted (`3 of 8 landed`), a few words where they can't. Judge it by the line's own `how to check:`
words, else by what `status` shows of the changes and seeds it names:

- A file those words name, read it with `Read`, `Grep` or `Glob`. Never a change's folder.
- A command they name is never run here: give it as `to check: <command>`.

A line with no rank is a standing instruction: apply it to every step it bears on, and name it only
when it changes one ("not landing 012 yet: S3").

## Landing now, or waiting

A factory change under Ready lands with `/sdlc-factory:land NNN`, a step under pick 2, after a deploy
and before a close, though it was touched a moment ago. Several that are ready are one step,
`/sdlc-factory:land 012 014`, unless one should go alone. Say land now or wait, and why, weighing:

- **What waits on it**: a change or a seed held for it, a bug it fixes, a ranked instruction it moves.
  Each says land it now.
- **What is in flight**: another change nearly ready may land with it in one train. One with an open
  question, a stop or a red gate may be hours away, and isn't worth waiting for.
- **An open deploy**: nothing else closes until it is done, so that step comes first.
- **A train under way**: a second can't begin. While its loop is running, wait for it.
- **The machine**: a landing's gate on a full machine, or behind a long gate queue, waits its turn.

It is a recommendation: the landing asks its own question, and the person decides there.

## A train with no loop

When `■ Train` says no loop runs it, the command on that line is a step under pick 2, ahead of any
other landing: it takes the train on from its last step. Its changes under Needs you for the same
reason are that one step, not one each.

## Two changes that overlap

Two changes overlap when one would change what the other builds on: a rule one rewrites and the other
relies on, a name one removes and the other uses. Say which should land first, and why. A file both
touch is not an overlap by itself: the landing's question lists those, and the train settles them.
