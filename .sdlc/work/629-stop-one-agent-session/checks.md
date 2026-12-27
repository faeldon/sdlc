# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The build skill runs the person's stop on their word

R15: the skill's prose is what tells the supervisor how a stop is run and spent; only an edit
that drops it could fail this.

```sh
set -e
d=plugins/factory/skills/build
words=$(tr -s '[:space:]' ' ' < "$d/words.md")
skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md")
step3=$(awk '/^## Step 3/{f=1} f' "$d/rerun.md" | tr -s '[:space:]' ' ')
printf '%s' "$words" | grep -qF '## Words to stop a change'
printf '%s' "$words" | grep -qF 'run `factory.py stop <NNN> [--role <role>]`'
printf '%s' "$words" | grep -qF 'No rule of this skill grants it, so the harness asks the person before it runs'
printf '%s' "$words" | grep -qF 'Never run it on your own reading of a session'
printf '%s' "$words" | grep -qF 'read the script once (step 2) so the stop is recorded as the person'
printf '%s' "$words" | grep -qF 'reaches the stopped role at its next step'
awk '/^```/{f=!f; next} f && /factory\.py stop/{bad=1} END{exit bad}' "$d/words.md"
printf '%s' "$skill" | grep -qF '`reask`, `stopped` or `fable`,** read `rerun.md`'
printf '%s' "$step3" | grep -qF 'gave `stopped`,** the yes approved running the stopped step again: after the yes and before step 2'
printf '%s' "$step3" | grep -qF '/scripts/factory.py rerun <NNN> ``` '
```

## The factory README names the stop

R16: the README's *Mechanism* and *Autopilot* say how the stop works and what autopilot never
does with it; only an edit that drops the lines could fail this.

```sh
set -e
r=plugins/factory/README.md
mech=$(awk '/^## Mechanism/{f=1; next} /^## /{f=0} f' "$r" | tr -s '[:space:]' ' ')
auto=$(awk '/^## Autopilot/{f=1; next} /^## /{f=0} f' "$r" | tr -s '[:space:]' ' ')
printf '%s' "$mech" | grep -qF '`stop <NNN> [--role <role>]`'
printf '%s' "$mech" | grep -qF '`rerun <NNN>` spends the record'
printf '%s' "$mech" | grep -qF 'a session record beside its busy lock in the git common dir'
printf '%s' "$mech" | grep -qF '`sdlc-factory-session-<change>.<token>.json`'
printf '%s' "$mech" | grep -qF '`sdlc-factory-stop-<change>.<token>.json`'
printf '%s' "$mech" | grep -qF '`runs/stopped-by-person.md`'
printf '%s' "$auto" | grep -qF 'Autopilot never spends a person'
```
