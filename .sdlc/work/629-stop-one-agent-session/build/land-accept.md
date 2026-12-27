ACCEPT: PASS

## Attempt 1

Held: The build skill runs the person's stop on their word: `set -e d=plugins/factory/skills/build words=$(tr -s '[:space:]' ' ' < "$d/words.md") skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md") step3=$(awk '/^## Step 3/{f=1} f' "$d/rerun.md" | tr -s '[:space:]' ' ') printf '%s' "$words" | grep -qF '## Words to stop a change' printf '%s' "$words" | grep -qF 'run `factory.py stop <NNN> [--role <role>]`' printf '%s' "$words" | grep -qF 'No rule of this skill grants it, so the harness asks the person before it runs' printf '%s' "$words" | grep -qF 'Never run it on your own reading of a session' printf '%s' "$words" | grep -qF 'read the script once (step 2) so the stop is recorded as the person' printf '%s' "$words" | grep -qF 'reaches the stopped role at its next step' awk '/^```/{f=!f; next} f && /factory\.py stop/{bad=1} END{exit bad}' "$d/words.md" printf '%s' "$skill" | grep -qF '`reask`, `stopped` or `fable`,** read `rerun.md`' printf '%s' "$step3" | grep -qF 'gave `stopped`,** the yes approved running the stopped step again: after the yes and before step 2' printf '%s' "$step3" | grep -qF '/scripts/factory.py rerun <NNN> ``` '` isn't read-only: `$` outside single quotes
Build: c162c2fc9ed28696
By: precheck

- held: The build skill runs the person's stop on their word: `set -e d=plugins/factory/skills/build words=$(tr -s '[:space:]' ' ' < "$d/words.md") skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md") step3=$(awk '/^## Step 3/{f=1} f' "$d/rerun.md" | tr -s '[:space:]' ' ') printf '%s' "$words" | grep -qF '## Words to stop a change' printf '%s' "$words" | grep -qF 'run `factory.py stop <NNN> [--role <role>]`' printf '%s' "$words" | grep -qF 'No rule of this skill grants it, so the harness asks the person before it runs' printf '%s' "$words" | grep -qF 'Never run it on your own reading of a session' printf '%s' "$words" | grep -qF 'read the script once (step 2) so the stop is recorded as the person' printf '%s' "$words" | grep -qF 'reaches the stopped role at its next step' awk '/^```/{f=!f; next} f && /factory\.py stop/{bad=1} END{exit bad}' "$d/words.md" printf '%s' "$skill" | grep -qF '`reask`, `stopped` or `fable`,** read `rerun.md`' printf '%s' "$step3" | grep -qF 'gave `stopped`,** the yes approved running the stopped step again: after the yes and before step 2' printf '%s' "$step3" | grep -qF '/scripts/factory.py rerun <NNN> ``` '` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: b08122f25b8a3ec7

- The build skill runs the person's stop on their word: exit 0, passed, 0.0s
    (no output)
- The factory README names the stop: exit 0, passed, 0.0s
    (no output)

## Attempt 3

Verdict: PASS
Build: e0a8fd2e23870671
By: train

- The build skill runs the person's stop on their word: exit 0, passed, 0.1s
    (no output)
- The factory README names the stop: exit 0, passed, 0.0s
    (no output)
