# Direction

> Rewritten by `/sdlc:retro` each time it runs; history keeps every earlier version. It says where
> the repo is headed, not what is being built: the changes are in `.sdlc/work/`, the seeds in
> `.sdlc/work/inbox.md`.
>
> Every goal, milestone and proposed intent has an id that carries from one retrospective to the
> next, and ends done, dropped or revised, never silently gone: `sdlc.py retro-commit` refuses a
> doc that drops an open one. The forms, which `sdlc.py retro` reads:
>
> ```
> - G1. No one loses a draft (O1)
> - ~~G2. Drafts shared between accounts~~ Dropped: nobody has asked for it
>
> ### M1. Drafts reopen where they were left
>
> What's true when it's done.
>
> Groups: 006, 2026-10-01-2
> Serves: G1
>
> ### ~~M2. Drafts sync every hour~~ Revised → M3: on every save, not on a timer
>
> ### M3. Drafts sync on every save
>
> Groups: 009
>
> - I1. Drafts survive a crash
> ```
>
> A goal ends with the outcomes in the product doc it answers to, and a milestone's `Serves:` line
> names its goal, outcomes or both: `sdlc.py retro` reports an open one that reaches no open
> outcome, and never refuses it. A struck item stays for one more retrospective, then may go.

## Since the last retrospective

<One line per goal and milestone the previous doc left open, by id: done (with the change or
release that did it), dropped or revised (with the reason, and for revised the new id), or carried
(with what's left). `sdlc.py retro`'s `direction.milestones` says what each grouped seed and change
became. "First retrospective" is an answer.>

## Where we are

<Two or three sentences on the state of the repo as of this retrospective: what the changes since
the last one added up to, what the releases shipped, and what the counts say about how the loops
are running.>

## Goals

<Each goal as `- G<n>. <what it's for>`, stated so a later retrospective can say whether it was
met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
`- ~~G<n>. …~~ Done: …`. Three open at most: a list of ten goals sets no direction.>

## Milestones

<Each milestone as its own `### M<n>. Name` heading: what is true when it's done, then one
`Groups:` line naming the changes (NNN) and inbox entries (by id, or "their title" for one from
before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
outcomes themselves. In the order they should land.>

## Proposed intents

<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
from one retrospective to the next until a retrospective strikes it: `- ~~I<n>. …~~ Done:
<change>` once the change `/sdlc:intent I<n>` opened is scored done, else `Dropped: <reason>` or
`Revised → I<m>: <reason>`. "None proposed" is an answer.>

## Next major release

<What would make the next major release: the new direction, or the body of capability that changes
how the product is used, and the milestones it waits on. A major is a person's decision, never added
up from the changes' impacts. "None planned" is an answer.>

## Dropped findings

<Each finding this retrospective decided not to act on, with its reason: a finding dismissed
without one is one nobody can check later.>
