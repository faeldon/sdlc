# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## marshal-goal

R2: the marshal's agent file states its goal and its limits; only an edit taking a sentence out
could fail it.

```sh
f=plugins/factory/agents/marshal.md && t=$(tr -s '[:space:]' ' ' < "$f") && for s in "Land every change the person's yes covers that can land on its terms." "Put back, with why, what can't." "Stop for the person when the call is theirs." "Never land the batch at any cost" "You never edit a file, commit, push or run a step." "checks it before acting on it"; do printf '%s' "$t" | grep -qF "$s" || { echo "missing: $s"; exit 1; }; done
```

## marshal-docs

R21: the factory README's agents table, models paragraph, landing paragraph and *Mechanism* name
the marshal, and the land skill's Step 3, Step 4 and `resume.md` name its step and its cause; only
an edit taking one out could fail it.

```sh
r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && s=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md) && m=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md) && step3=${s#*"## Step 3"} && step3=${step3%%"## Step 4"*} && step4=${s#*"## Step 4"} && for x in '| `marshal` |' 'the marshal runs on opus, since a train acts on its rulings with no question' 'the `marshal`, a read-only agent, rules where a fixed rule' '`agent --task marshal`, the loop'"'"'s step `marshal`' 'runs/marshal-<k>.md' 'runs/marshal-<k>.checked.md'; do printf '%s' "$r" | grep -qF "$x" || { echo "README: $x"; exit 1; }; done && printf '%s' "$step3" | grep -qF '**`marshal`**' && printf '%s' "$step3" | grep -qF '`cause` `marshal`' && printf '%s' "$step4" | grep -qF '`marshal`' && printf '%s' "$m" | grep -qF 'step `marshal`' && printf '%s' "$m" | grep -qF '`cause` `marshal`, which the loop makes itself'
```

## round-diffs-cite-d1

R22: `_round_diffs()`'s docstring says each done round's own diff is carried by 581's D1, in
place of R15's, and why, and no longer cites R15 for that rule; only a revert could fail it.

```sh
f=plugins/factory/scripts/train.py && d=$(awk '/^def _round_diffs\(/{on=1} on{print} on&&/"""$/{exit}' "$f" | tr -s '[:space:]' ' ') && printf '%s' "$d" | grep -qF "by 581's D1, in place of R15's diff from the first train round's \`BASE-TREE\` to the stacked tip" && printf '%s' "$d" | grep -qF "so a change below it, or a move of the base, isn't carried with it" && ! printf '%s' "$d" | grep -qF "(581 R15)"
```
