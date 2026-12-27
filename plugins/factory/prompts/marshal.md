# marshal

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## plan

A landing train of ${count} live changes is about to stack them, and you plan its order, before anything is stacked or gated (call ${call}, filed on ${change}). Put first the changes others overlap, put large or risky ones last, and keep each change after every live change it depends on. Answer `RULING: ORDER <change>, …` with every live change once, or `RULING: CONTINUE` to keep the order below; any other answer is not taken here. After the ruling, an `ADD: <change>` line may name a change below that became ready since the train began: the script adds only one `land-check` reads as clear, on top, where it lands by=auto, and proposes the rest for the next landing.

## ruling

The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same other change before; `resolution`, before the resolver resolves the change's conflicts a second time; `fault`, before it bisects a red tip to find the change at fault. Answer `RULING: CONTINUE` to take the rule's step, `RULING: PUT BACK <change>`, `RULING: STOP` or `RULING: ORDER <change>, …`; on a `fault` call only `RULING: FAULT <change>`, with `WHY:` and `EVIDENCE:` lines, each a whole line of the red output below quoted word for word, never a part of one nor a line as short as `FAIL`, or `RULING: CONTINUE` to bisect. Where the red holds two independent faults, `RULING: FAULT <change>, <change>` names both, at most two, each `EVIDENCE:` line proving one of them alone: a red of its own folder, or a path only it edits; the two are patched side by side and the tip gated once. After any ruling but `STOP`, an `ADD: <change>` line may name a change below that became ready since the train began: the script adds only one `land-check` reads as clear, on top, where it lands by=auto, and proposes the rest for the next landing. ${red}

## records

The train's order, each change's place in it: ${order}.

Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
${changes}

Every earlier call in this train, with its ruling and its outcome: ${calls}.

Every failure the train recorded, with who broke whom (`after` is the change whose patch round was amended most recently before it): ${failures}.

The person's open instructions: ${instructions}.

The changes that became ready since the train began and may join, each its paths since its merge base, its overlaps with the live changes, its dependencies and its sensitive paths:${candidates}

Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line, then any `ADD:` lines.
