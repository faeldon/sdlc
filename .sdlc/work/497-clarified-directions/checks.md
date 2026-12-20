# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The build skill offers a clarified text, asked and recorded

R10: the build skill's prose says when a clarified text is offered, what it holds, how it is asked
and recorded, and which answers it never clarifies; only a revert of that prose could fail it.

```sh
t=$(tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md) && for s in '**A clarified text.**' 'a rendering shown in chat' 'an earlier `R<n>` they change without naming it' 'the tighter version' 'otherwise record their words as given' 'The clarified text stands alone' 'names the `R<n>` or requirement it replaces or builds on' 'says what a rendering it refers to looks like' 'each with the exact lines it records as its `preview`' 'A typed answer is a correction' 'A dismissed or empty answer records nothing' 'factory.py tell <NNN> --to direction --clarified' '.sdlc/work/NNN-slug/runs/tell-from.md' 'tell <NNN> --to <D> --clarified' '**A typed answer that needs clarifying.**' 'last in the line' 'Never clarify an answer the script matches by its words' '`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, an option chosen' 'for `add a requirement:` keep those exact leading words' '- [x] R<n> (person, direction): <their words>' 'Never `Edit` `decisions.md` for a direction'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "missing: $s"; exit 1; }; done
```

## The queue's instructions take an approved wording

R11: the build skill's *Words about the queue* and `orienting.md`'s *Recording instructions* say an
instruction is recorded on the person's words or a text they approved as shown, how a clarified
one is written, and that it is shown in one dialog; only a revert of that prose could fail it.

```sh
q=$(sed -n '/^### Words about the queue/,/^## Step 4/p' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' ') && o=$(sed -n '/^### Recording instructions/,/^### Claude Code/p' plugins/factory/prompts/orienting.md | tr -s '[:space:]' ' ') && for s in 'on the person' 'or on a text they approved as shown' 'never on a reading of yours' '.sdlc/reports/instruction-from.md' 'factory.py instruct --clarified --rank <n> --names <ids>' 'Show the clarified text, their words and the how-to-check words in one `AskUserQuestion` dialog'; do printf '%s' "$q" | grep -qF -- "$s" || { echo "skill missing: $s"; exit 1; }; done && for s in 'on a text they approved as shown' 'never on a reading of the supervisor' '.sdlc/reports/instruction-from.md' 'runs `instruct --clarified`' 'the clarified text, their words and the how-to-check words in one dialog'; do printf '%s' "$o" | grep -qF -- "$s" || { echo "orienting missing: $s"; exit 1; }; done
```

## The docs name the clarified form

R12: the factory README's two sections, REFERENCE's *A factory run's words mid-run*, the builder's
*The person's direction* and FEATURES' `tell` and `instruct` entries name the clarified form, and
none still gives `tell`'s old refusals alone; only a revert of those docs could fail it.

```sh
d=$(awk '/^\*\*Your direction for a running build\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && i=$(awk '/^\*\*Your instructions about the queue\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && r=$(awk '/^\*\*A factory run.s words mid-run\.\*\*/,/^- \*\*Findings\.\*\*/' docs/REFERENCE.md | tr -s '[:space:]' ' ') && b=$(awk '/^\*\*The person.s direction\.\*\*/,/^$/' plugins/factory/agents/builder.md | tr -s '[:space:]' ' ') && f=$(grep -E '^- \*\*`(tell|instruct)`\*\*' docs/FEATURES.md) && printf '%s' "$d" | grep -qF 'CLARIFIED FROM' && printf '%s' "$d" | grep -qF -- '--to direction --clarified' && printf '%s' "$i" | grep -qF 'clarified_from' && printf '%s' "$i" | grep -qF 'instruct --clarified' && printf '%s' "$r" | grep -qF 'CLARIFIED FROM' && printf '%s' "$r" | grep -qF '"clarified_from"' && printf '%s' "$b" | grep -qF 'CLARIFIED FROM' && test "$(printf '%s\n' "$f" | grep -cE 'CLARIFIED FROM|clarified_from')" -eq 2 && ! cat plugins/factory/README.md docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -qF 'with no words or words over more than one line'
```
