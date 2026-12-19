# decided

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

${decided} is decided in decisions.md: ${answer}. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. Once the code follows ${decided}, say so in your report on its own line, `- BUILT: ${decided}: <what you built>`.

## reviews

Round ${round}'s reviews are in ${rel}/reviews/round-${round}/.

## version

${decided} approved version ${version}: build from that version, and name it in your report on a line `- VERSION: ${decided}: <the version you built from>`.

## again

${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again, and once the code follows it, say so in your report, `- BUILT: ${decided}: <what you built>`.
