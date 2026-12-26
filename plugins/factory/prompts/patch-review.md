# patch-review

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Review patch round ${round}, a build made after the change's decision: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the paths it changed: ${paths}. There is no arbiter: the person weighs each change you ask for before the next round.

## train

Review patch round ${round}, which the landing train opened on this change after the person's yes to its landing: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the paths it changed: ${paths}. It was opened for: ${kept}. Say whether the round fixes it. An arbiter weighs each change you ask for, and a kept one is built in the train's next patch round.
