ACCEPT: PASS

## Attempt 1

Held: The orienting prompt: `test -f plugins/factory/prompts/orienting.md && grep -qx "## Reading and judging" plugins/factory/prompts/orienting.md && grep -qx "## The person's session" plugins/factory/prompts/orienting.md && tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'keeping the person oriented' && tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the build and land skills' && grep -qF 'prompts/orienting.md' plugins/factory/skills/build/SKILL.md && grep -qF 'prompts/orienting.md' plugins/factory/skills/land/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the first prompt a session reads'` isn't read-only: `<` outside single quotes
Build: cd989ed04ded2983
By: precheck

- held: The orienting prompt: `test -f plugins/factory/prompts/orienting.md && grep -qx "## Reading and judging" plugins/factory/prompts/orienting.md && grep -qx "## The person's session" plugins/factory/prompts/orienting.md && tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'keeping the person oriented' && tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the build and land skills' && grep -qF 'prompts/orienting.md' plugins/factory/skills/build/SKILL.md && grep -qF 'prompts/orienting.md' plugins/factory/skills/land/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the first prompt a session reads'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: cd989ed04ded2983

- The orienting prompt: exit 0, passed
    (no output)
- What to read: exit 0, passed
    (no output)
- Counted and read: exit 0, passed
    (no output)
- The order of picks: exit 0, passed
    (no output)
- Landing now or waiting: exit 0, passed
    (no output)
- Noise to filter: exit 0, passed
    (no output)
- When to update: exit 0, passed
    (no output)
- The update: exit 0, passed
    (no output)
- Standing instructions: exit 0, passed
    (no output)
- How to check: exit 0, passed
    (no output)
- Recording instructions: exit 0, passed
    (no output)
- Claude Code's own features: exit 0, passed
    (no output)
- After a summary: exit 0, passed
    (no output)
- The docs say the new instruct: exit 0, passed
    (no output)
- One change or several: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: b9118f93220e9e9b
By: train

- The orienting prompt: exit 0, passed
    (no output)
- What to read: exit 0, passed
    (no output)
- Counted and read: exit 0, passed
    (no output)
- The order of picks: exit 0, passed
    (no output)
- Landing now or waiting: exit 0, passed
    (no output)
- Noise to filter: exit 0, passed
    (no output)
- When to update: exit 0, passed
    (no output)
- The update: exit 0, passed
    (no output)
- Standing instructions: exit 0, passed
    (no output)
- How to check: exit 0, passed
    (no output)
- Recording instructions: exit 0, passed
    (no output)
- Claude Code's own features: exit 0, passed
    (no output)
- After a summary: exit 0, passed
    (no output)
- The docs say the new instruct: exit 0, passed
    (no output)
- One change or several: exit 0, passed
    (no output)
