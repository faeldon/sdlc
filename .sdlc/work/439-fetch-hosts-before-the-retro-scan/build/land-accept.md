ACCEPT: PASS

## Attempt 1

Held: Docs name the fetch: `for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qE 'hosts --fetch|read\.at' || { echo "missing in $f"; exit 1; } done ! tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'never a host command, a fetch or a write'` isn't read-only: `<` outside single quotes
Build: 9b4097f04f839869
By: precheck

- held: Docs name the fetch: `for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qE 'hosts --fetch|read\.at' || { echo "missing in $f"; exit 1; } done ! tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'never a host command, a fetch or a write'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 9b4097f04f839869

- Docs name the fetch: exit 0, passed
    (no output)
- Retro names the fetch: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 1994f030e72a834e
By: train

- Docs name the fetch: exit 0, passed
    (no output)
- Retro names the fetch: exit 0, passed
    (no output)
