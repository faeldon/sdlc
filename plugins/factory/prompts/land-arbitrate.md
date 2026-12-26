# land-arbitrate

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

Arbitrate landing round ${round} against its diff: ${diff}

## patch

Arbitrate patch round ${round}, which the landing train opened on this change, against its diff, `git diff ${base}` for tracked files; the paths it changed: ${paths}. Its reviews are in reviews/patch-${round}/.
