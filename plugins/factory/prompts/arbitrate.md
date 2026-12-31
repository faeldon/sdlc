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

## trial

In this round, mark each `code` change right after its id. Keep only an important one, as `- KEPT: code: C<n>: important: …`. Drop every other with its mark and why: `- DROPPED: code: C<n>: minor: … — why` for a real defect that matters little, `- DROPPED: code: C<n>: false: … — why` for one the code doesn't show, `- DROPPED: code: C<n>: spec: … — why` for one that is true but goes against the spec or a recorded answer, and `- DROPPED: code: C<n>: same C<k>: … — why` for one that describes the same fault as `C<k>`, another `code` change you didn't join to a third. Other roles' changes take no mark.
