# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The report's layout

R9, R10: the skill's prose, which no test reads, so only an edit that takes the layout out fails it.

```sh
t=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. \*\*FOCUS PRIORITIES\*\*.*With no ranked line, leave the part out.*2\. \*\*WHERE THINGS STAND\*\*.*3\. \*\*NEXT FOR YOU\*\*' && printf '%s' "$t" | grep -qF 'a bold line in capitals, with a `---` rule between parts' && printf '%s' "$t" | grep -qF 'Each leads with the exact command' && printf '%s' "$t" | grep -qE "the groups are the board's columns as .status. printed them, .*empty ones left out, then \*\*Next up\*\*"
```

## The order of picks

R11, R12, R15: the nine places in order, each pick that applies a step, and the landings and the
changes that wait on the person never skipped for being touched just now, in Step 1, Step 3 and the
side file. Prose alone, so only an edit of it fails.

```sh
t=$(sed -n '/^\*\*The order of picks\*\*/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. Anything .vet --strict. .* 2\. Landing\. .* 3\. Every change under .* 4\. A quiet change others .* 5\. .Unpushed. .* 6\. A .Next up. line marked .priority high.* 7\. .Release due. .* 8\. .Retro due. .* 9\. The first .Ready to build. ' && printf '%s' "$t" | grep -qF 'Take every pick that applies, not only the first' && printf '%s' "$t" | grep -qF '3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago' && printf '%s' "$t" | grep -qF "gives no step, but for a landing under pick 2, the side file's among them, and under pick 3" && tr -s '[:space:]' ' ' < skills/status/SKILL.md | grep -qF "unless it is a landing Step 3's pick 2 names, or is under" && tr -s '[:space:]' ' ' < skills/status/factory.md | grep -qF 'a step under pick 2, after a deploy and before a close, though it was touched a moment ago'
```

## A patch round is a wait

R13 (nit 2026-12-22-8): the line's words in the skill, and that it is never a pick. Prose alone.

```sh
t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qF '→ the factory is patching it, in patch round <k>: wait for it …`: say it as the wait it is' && printf '%s' "$t" | grep -qF 'Never a line that says to wait for a patch round'
```

## The side file

R14, R15: the condition stands beside the file's name, and the file holds the four judgments. Prose
alone, so only an edit that takes one out fails.

```sh
t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qE 'Only when .status. printed .■ Factory: enabled.\*\*.{0,60}.factory\.md.' && f=$(tr -s '[:space:]' ' ' < skills/status/factory.md) && printf '%s' "$f" | grep -qF '**In progress**: Planned, Designing, Building and Landing' && printf '%s' "$f" | grep -qF '**Ready**: Ready' && printf '%s' "$f" | grep -qF '**Blocked**: Stalled, Needs you' && printf '%s' "$f" | grep -qF 'how to check:' && printf '%s' "$f" | grep -qF 'Say land now or wait, and why' && printf '%s' "$f" | grep -qF 'Two changes overlap when one would change what the other builds on'
```

## Still one call

R16: the skill's `Bash(...)` rules are the ones it had before this change, it runs `status` once,
and its side file runs nothing.

```sh
rules() { grep -F 'Bash(' ; } && test "$(git show "$SDLC_BASE":skills/status/SKILL.md | rules)" = "$(rules < skills/status/SKILL.md)" && test "$(grep -c '^uv run .*sdlc.py status ' skills/status/SKILL.md)" = 1 && ! grep -qE '^```|uv run|factory\.py' skills/status/factory.md && ! grep -q 'factory\.py' skills/status/SKILL.md
```

## One layout

R17: the orientation prompt points at status's report and describes no layout of its own, and the
hook is as it was.

```sh
t=$(sed -n '/^### The update/,/^### When nothing changed/p' plugins/factory/prompts/orienting.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qF "is \`/sdlc:status\`'s report" && printf '%s' "$t" | grep -qF 'skills/status/SKILL.md' && printf '%s' "$t" | grep -qF 'skills/status/factory.md' && printf '%s' "$t" | grep -qF 'sdlc-path' && ! printf '%s' "$t" | grep -qiE 'heading|capitals|`---`|bullet|status groups|numbered|checkbox' && git diff --quiet "$SDLC_BASE" -- plugins/factory/hooks/hooks.json
```

## The docs

R18: what the docs say of the report, the factory line, the Train section and the wider Stalled
rule. Prose no test reads.

```sh
r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && printf '%s' "$r" | grep -qF '`■ Factory: enabled`, on' && printf '%s' "$r" | grep -qF '`■ Train`, after those states' && printf '%s' "$r" | grep -qF 'A run that ended before it left its first record is stalled too' && ! grep -q 'one thing to do next' README.md && ! grep -q 'one next action' docs/FEATURES.md && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '■ Factory: enabled'
```
