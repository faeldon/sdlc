# patch

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what you built in ${rel}/build/patch-${round}.md's reply, and end it with ## Evidence.

## answers

The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered, and give your report one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, never inside a code fence: the round ends only once each answer has one.

## kept

A review kept these changes, each `<round>: <role>: <change>`:${kept}Make each.

## direction

The person's words for this round, ${id}: ${words}

## fix

The gate failed on patch round ${round}: read ${rel}/build/patch-${round}.gate.md, fix what it shows, then report, ending with ## Evidence.

## train

A landing train holding this change found something in it, and the person's yes to the landing covers patch round ${round}, which the train opened on the change as it is stacked: fix what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what you built in ${rel}/build/patch-${round}.md's reply, and end it with ## Evidence.

## gate

The landing gate failed on the stack up to this change: read ${file}, fix what it shows, and name each failure you fixed on a line of its own, `- FIXED: <the failing test or check, as the output names it>`. If nothing in this change causes it, change nothing and say so.

## paired

${change}, below this change in the train, has its own patch round running beside this one, for its own fault in the same red: these lines of the red are its, so leave them alone, and fix only what this change causes:${evidence}This round is gated at the tip of the train, once both rounds are amended in, never by a round gate of its own.

## decide

A fix that needs a requirement changed, another impact, or a call only the person can make is not yours to build here: write it in your report as `- DECISION: [blocking] <the question>`, build none of it, and the train stops for the person.
