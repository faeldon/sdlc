# rework

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Round ${round}'s changes are verified in ${rel}/reviews/round-${round}/${verified}. Address every KEPT line, then report. The kept changes, in the reviewers' words:

## handed

Also make these nits, each weighed cheap and worth it:

## docs

This is the docs-only round, the one more rework a light run gets when its last round kept changes to docs alone: edit ${paths} alone, nothing else, and only the docs reviewer reads it.

## defaults

Some defaults another role raised are ones the build doesn't follow yet: no report of yours after each says `- BUILT:` for it. For each, either build it and say `- BUILT: D<n>: <what you built>` in your report, or raise `- DECISION: [default] (supersedes D<n>) <what you built instead>`, saying what you built in its place. The defaults: ${defaults}
