# build

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## first

Build it, test first.

## restart

The approver escalated this change after round ${before}, and the person sent it back for another build: read ${rel}/${archive} and build round ${round} to answer it, test first.

## skip

This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, ${skippable} can be left out where the diff doesn't need its review, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the why saying what in the diff makes that review needless. Only this report's lines are read, only at the light depth; a line naming any other reviewer is refused, and one that won't read leaves the whole panel. When unsure, write nothing: no line runs the reviewer.

## restart-words

The person adds: ${words}

## upgraded

${decision} is decided in decisions.md: ${answer}. So this change is now Tier 2, upgraded before round ${round}, and ${rel}/spec.md is its approved spec. Build round ${round} to the spec, test first. Every other ticked line in decisions.md is settled: build on it.

## autopilot

This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `- CONTRACT: <invariant>: <why>`; if it would be far simpler with one relaxed, `- RELAX: <invariant>: <why>`. Either holds the change for the person: never break or relax one yourself.

## report-again

Your session ended before its report was filed, so nothing of round ${round} reached the factory. Don't build it again: check the worktree as it stands, finish what is left if anything is, and give your round report again, whole, from what you did, as your final reply: everything the report owes, its `- DECISION:` lines and `## Evidence` included.
