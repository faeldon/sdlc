ACCEPT: PASS

## Attempt 1

Held: Writes before a WAIT: `tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Ten, each' \ && ! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the factory's \`cases\` (\`cmd_cases()\`)" \ && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the ten above' \ && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'A write before a WAIT, by a named exception: it writes that `Skill evals:` line' \ && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "It runs after \`land\`'s yes"` isn't read-only: `<` outside single quotes
Build: 3ad010cddaa4b20c
By: precheck

- held: Writes before a WAIT: `tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Ten, each' \ && ! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the factory's \`cases\` (\`cmd_cases()\`)" \ && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the ten above' \ && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'A write before a WAIT, by a named exception: it writes that `Skill evals:` line' \ && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "It runs after \`land\`'s yes"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 3ad010cddaa4b20c

- Writes before a WAIT: exit 0, passed, 0.1s
    (no output)
- Landing docs: exit 0, passed, 0.0s
    (no output)

## Attempt 3

Verdict: PASS
Build: 536f86cc2687d40c
By: train

- Writes before a WAIT: exit 0, passed, 0.1s
    (no output)
- Landing docs: exit 0, passed, 0.0s
    (no output)
