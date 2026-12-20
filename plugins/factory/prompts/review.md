# review

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Review round ${round}.

## upgraded

This change was upgraded from Tier 1 to Tier 2 before this round (${decision}): review it against spec.md.

## reworked

Reworked: ${reworked}. Kept last round: ${kept}. Settled, never raise again: ${settled}.

## raise-again

Raise again, word for word, any change kept last round that the rework didn't make.

## handed

Nits handed to the builder last round: ${handed}; raise again, word for word with its weights, any the rework didn't make.

## earlier

Nits you raised in round ${before}: ${nits}; raise again, word for word with its weights, any that are still true.

## answered

Round ${round}'s only new work is the answer to ${answers}. It changed, since round ${before}, the last reviewed: ${delta}. Your review covers what that answer changed: read those paths, and the change only as far as they reach. Settled, never raise again: ${settled}.

## versions

The builder's reports don't name the version the person approved: ${mismatches}. Raise a `- CHANGE:` for each: build from the approved version, and name it on a `- VERSION: D<n>: <the version>` line.

## directed

The person directed this build, in words they gave or approved as shown: ${directions}. Each is the person's word, not a finding: judge the build as one that follows it, and never ask to undo what it asked for.
