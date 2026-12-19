# patch-review

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Review patch round ${round}, a build made after the change's decision: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the paths it changed: ${paths}. There is no arbiter: the person weighs each change you ask for before the next round.
