ACCEPT: PASS

## Attempt 1

Held: depends_on is proposed only for code a change uses: `for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do flat=$(tr -s '[:space:]' ' ' < "$f") printf '%s' "$flat" | grep -qF 'new code, interface or file' || { echo "$f: no rule"; exit 1; } if printf '%s' "$flat" | grep -qF 'it must land after'; then echo "$f: old wording"; exit 1; fi if printf '%s' "$flat" | grep -qF 'Ask too whether it waits on another open change'; then echo "$f: old question"; exit 1 fi done` isn't read-only: `$` outside single quotes
Build: 22ab0a40adf7f747
By: precheck

- held: depends_on is proposed only for code a change uses: `for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do flat=$(tr -s '[:space:]' ' ' < "$f") printf '%s' "$flat" | grep -qF 'new code, interface or file' || { echo "$f: no rule"; exit 1; } if printf '%s' "$flat" | grep -qF 'it must land after'; then echo "$f: old wording"; exit 1; fi if printf '%s' "$flat" | grep -qF 'Ask too whether it waits on another open change'; then echo "$f: old question"; exit 1 fi done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 22ab0a40adf7f747

- depends_on is proposed only for code a change uses: exit 0, passed, 0.0s
    (no output)
- The docs say the overlap rule and the record's kinds: exit 0, passed, 0.0s
    (no output)

## Attempt 3

Verdict: PASS
Build: 3d0abcb65705c773
By: train

- depends_on is proposed only for code a change uses: exit 0, passed, 0.0s
    (no output)
- The docs say the overlap rule and the record's kinds: exit 0, passed, 0.0s
    (no output)
