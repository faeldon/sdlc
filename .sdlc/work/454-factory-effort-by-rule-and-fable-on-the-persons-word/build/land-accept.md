ACCEPT: PASS

## Attempt 1

Held: The build skill takes --model fable and records it after the yes: `f=plugins/factory/skills/build/SKILL.md && grep -q '^argument-hint: .*--model fable' "$f" && grep -qF "'Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py fable *)'" "$f" && grep -qF 'factory.py start <NNN> --for build --model fable' "$f" && grep -qF 'factory.py fable <NNN>' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'record it first, before `restart`, `write-spec`, `stage` or `hold`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never read `on Fable` as direction words' && grep -qF 'yes, on Fable' "$f"` isn't read-only: `$` outside single quotes
Build: 5905b2b5e05114bb
By: precheck

- held: The build skill takes --model fable and records it after the yes: `f=plugins/factory/skills/build/SKILL.md && grep -q '^argument-hint: .*--model fable' "$f" && grep -qF "'Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py fable *)'" "$f" && grep -qF 'factory.py start <NNN> --for build --model fable' "$f" && grep -qF 'factory.py fable <NNN>' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'record it first, before `restart`, `write-spec`, `stage` or `hold`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never read `on Fable` as direction words' && grep -qF 'yes, on Fable' "$f"` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 5905b2b5e05114bb

- The build skill takes --model fable and records it after the yes: exit 0, passed
    (no output)
- The docs name effort and Fable: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 39b08a6975348be4
By: train

- The build skill takes --model fable and records it after the yes: exit 0, passed
    (no output)
- The docs name effort and Fable: exit 0, passed
    (no output)
