# patch

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what you built in ${rel}/build/patch-${round}.md's reply, with one `- BUILT: D<n>: <what you built>` line for each answer below that the code now follows, and end it with ## Evidence.

## answers

The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered.

## kept

A review kept these changes, each `<round>: <role>: <change>`:${kept}Make each.

## direction

The person's words for this round, ${id}: ${words}

## fix

The gate failed on patch round ${round}: read ${rel}/build/patch-${round}.gate.md, fix what it shows, then report, ending with ## Evidence.
