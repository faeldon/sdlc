# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Retro reads the snapshot

The retro skill's prose describing the `harness` part, its evaluate seeds and Step 7's nudge is
text no test reads; only a revert of the skill would take it out (R15).

```sh
f=skills/retro/SKILL.md && tr -s '[:space:]' ' ' < "$f" | grep -qF -- '- `harness`: what Claude Code offers' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'the line `Evaluates: <built_in> against <feature>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never a swap' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'run sdlc.py harness in a terminal (free), or sdlc.py harness --probe (one paid call)' && ! sed -n '1,/^---$/p' "$f" | grep -q 'sdlc.py harness'
```

## The stance is in the guide

The guide's paragraph stating how an overlap is evaluated and ended is prose; only a revert
would remove it (R16).

```sh
f=guide/process.md && tr -s '[:space:]' ' ' < "$f" | grep -qF '**What Claude Code adds.**' && tr -s '[:space:]' ' ' < "$f" | grep -qF '**Adopt** when the built-in passes' && tr -s '[:space:]' ' ' < "$f" | grep -qF '**Wrap** when it passes but availability varies' && tr -s '[:space:]' ' ' < "$f" | grep -qF '**Keep** when it doesn' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never by guessing plan or region' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'The retrospective revisits each wrap'
```

## The docs name harness

REFERENCE's *Retrospectives* paragraphs on `harness` and the two feature-map entries are prose;
only a revert would remove them (R17).

```sh
r=docs/REFERENCE.md && tr -s '[:space:]' ' ' < "$r" | grep -qF "**What Claude Code offers: \`sdlc.py harness\`.**" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'sdlc.py harness --probe' && tr -s '[:space:]' ' ' < "$r" | grep -qF '.sdlc/reports/harness-<YYYY-MM-DD>.json' && tr -s '[:space:]' ' ' < "$r" | grep -qF "\`sdlc.py retro\`'s \`harness\` reads those files alone" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'Overlaps: `<kind>:<name>` (<state>)' && grep -qF -- '- **`harness snapshot`**:' docs/FEATURES.md && grep -qF -- '- **`overlap marker`**:' docs/FEATURES.md && tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'carries an overlap marker just before `Specified:`'
```

## The first overlaps are marked

The first markers sit on the features' own lines; only a revert would take one off (R18).

```sh
f=docs/FEATURES.md && grep -F -- '- **`/sdlc:ship`**:' "$f" | grep -qF 'Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:steward` (unevaluated). Specified:' && grep -F -- '- **`ship-security`**:' "$f" | grep -qF 'Overlaps: `command:security-review` (unevaluated). Specified:' && grep -F -- '- **`cost`**:' "$f" | grep -qF 'Overlaps: `command:simplify` (unevaluated). Specified:' && grep -F -- '- **`factory`**:' "$f" | grep -qF 'Overlaps: `tool:Workflow` (unevaluated). Specified:' && grep -F -- '- **`/sdlc-factory:build`**:' "$f" | grep -qF 'Overlaps: `command:code-review` (unevaluated). Specified:' && grep -F -- '- **`worktree`**:' "$f" | grep -qF 'Overlaps: `flag:--worktree` (unevaluated). Specified:' && grep -F -- '- **`/sdlc:close`**:' "$f" | grep -qF 'Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified:' && grep -F -- '- **`/sdlc-factory:land`**:' "$f" | grep -qF 'Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified:' && grep -F -- '- **`/sdlc-factory:autopilot`**:' "$f" | grep -qF 'Overlaps: `command:schedule` (unevaluated). Specified:'
```
