# spec

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## draft

Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywhere else is never taken in.

## upgraded

It was upgraded from Tier 1 to Tier 2 before round ${round}, on the person's answer to ${decision} (${question}): ${answer}. The build so far, up to round ${before}, is in the worktree: specify the whole change, what is built included.

## seed

This change isn't opened yet: its folder is a private draft, and it gets its number and its worktree only when the person approves the intent and this spec together. Read the code in this checkout, the base branch the change will branch from. Keep the scaffold's frontmatter and its `# NNN` heading as they are; the number is filled in when the change is made.

## nits

These open nits sit on paths this change names: ${nits}. Take in only those of cost S, or of the change's own theme, whose path your design edits; each one taken becomes a requirement and goes on the Nits taken in: line; name in your questions each one you took and each you left.

## revise

Revise your draft, as the person asks: ${words}

## recheck

Your draft is missing one of these: every <...> prompt replaced, the requirements numbered and each checkable, a Contracts touched line for each invariant the change comes near, and every requirement checked by something the factory runs with no person present, a paid run, a deploy, a manual pass or a review's reading going in Verification as the person's. Draft it again with all four.

## autopilot

This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `- CONTRACT: <invariant>: <why>`; if it would be far simpler with one relaxed, `- RELAX: <invariant>: <why>`. Either holds the change for the person: never break or relax one yourself.

## notes

Design notes are at ${path}, written by a supervisor and shown to the person. The line under each heading says whose word that part is: from a discussion with the person, or the supervisor's own reading, which nobody discussed and is a proposal, never the person's decision. Read them as they stand now, after the intent. Each decision in them becomes a requirement, goes under Alternatives rejected, or is named in your questions as not taken, with why. Where the notes and the intent disagree, the intent wins: name the disagreement in your questions. Never copy into the spec a path outside the repo, another repo's name or a pasted document: the spec is committed and public, and the notes never are. Name in your questions, as unread, any image or file they name that you can't read.
