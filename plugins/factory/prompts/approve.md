# approve

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Decide.

## upgraded

This change was upgraded from Tier 1 to Tier 2 before round ${round}, on the person's answer to ${decision}: judge it against spec.md.

## stuck

Round ${round} kept again what round ${before} kept: ${stuck}; nothing a further round does will change it.

## untestable

The builder reports these requirements can't be tested: ${untestable}.

## person

The builder names these as steps for a person at the landing, never an agent's: ${person}. Judge the rest of the change as if each is done there; if one stands in for a test the repo could run, ESCALATE and say so.

## next-step

Under `${reconsider}`, name the next step you'd take: a requirement to rewrite, a model to try, or an approach to change.

## exhausted

The rounds ran out with changes still kept: say whether the approach should be reconsidered.

## undone

For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an item starting `pre-existing:` may instead be filed as a bug, `→ bug: <severity>: <path>[, <path>…]: <title>`, its severity one of the words in the Bugs section of the repo's process doc (`[docs] process`, else the plugin's guide), never guessed: with no word that fits, carry it as a seed. Use `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` rather than `→ seed:` for a small, local fix on named paths that a later change on those paths can take in, its cost `S` or `M` and its value `med` or `low`, weighed as a reviewer weighs a nit; anything bigger stays a seed.

## irreversible

The diff touches irreversible paths ([review] irreversible on ${base}): ${touched}. A revert won't undo what they reach: for each, or each group, one `- RECOVER: <path or glob>: <the way back>` line, its command or `fix forward:` and what the follow-up would do.

## autopilot

This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `- CONTRACT: <invariant>: <why>`; if it would be far simpler with one relaxed, `- RELAX: <invariant>: <why>`. Either holds the change for the person: never break or relax one yourself.

## directed

The person directed this build, in words they gave or approved as shown: ${directions}. Each is the person's word, not a finding: weigh the build as one that follows it, never against it.

## checks-base

These acceptance checks can fail once a landing train stacks this change, though the change is right: ${checks}. For each, say whether it should be rewritten to compare against `"$$SDLC_BASE"` before it lands.
