# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The build skill reports the landing facts

R17: the build skill's two handbacks report the `landing` that `stage` and `patch-verdicts
--record` print, as facts, the call left to the person; only an edit of the skill's prose could
take it out.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/skills/build/patch-round.md | grep -qF "the \`landing\` the record printed, as facts, as Step 4 of \`SKILL.md\` reports them, the call left to the person"
```

## The docs name the paired rounds

R18: the factory README's paragraph and *Mechanism*, the land skill's `patch` step, `AGENTS.md`'s
line, and the marshal's agent file and prompt describe the pair, its fallbacks and the two-change
`FAULT`; only an edit of that prose could take it out.

```sh
j() { tr -s '[:space:]' ' ' < "$1"; }
j plugins/factory/README.md | grep -qF "the two are **paired rounds**: \`train --patch\` opens both" && j plugins/factory/README.md | grep -qF "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" && j plugins/factory/README.md | grep -qF "the paired rounds it opens (\`_fault_proof()\`, \`_pair_step()\`, \`_set_aside()\`)" && j plugins/factory/skills/land/steps.md | grep -qF "proving two changes pairs their rounds" && j plugins/factory/skills/land/steps.md | grep -qF "\`patch-aside\` (\`train --aside <NNN>\`)" && j AGENTS.md | grep -qF "patches both as paired rounds, gated once at the tip (614)" && j plugins/factory/agents/marshal.md | grep -qF "\`RULING: FAULT <change>, <change>\`, the same, when the red holds two independent faults" && j plugins/factory/agents/marshal.md | grep -qF "Three changes, or one named twice, is refused and bisects" && grep -qF "Where the red holds two independent faults, \`RULING: FAULT <change>, <change>\` names both, at most two" plugins/factory/prompts/marshal.md
```
