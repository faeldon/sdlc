# arbitrate

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Arbitrate round ${round}.

## counts

Untouched: ${untouched}. Repeats: ${repeats}. Settled: ${settled}.

## directed

The person directed this build, in words they gave or approved as shown: ${directions}. Each is the person's word, not a finding: drop a change that asks to undo what one asked for.
