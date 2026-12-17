ACCEPT: PASS

## Attempt 1

Held: The resolver keeps a deletion: `tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'` isn't read-only: `<` outside single quotes
Build: 2e4cc56a14cb2f38
By: precheck

- held: The resolver keeps a deletion: `tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2e4cc56a14cb2f38

- The resolver keeps a deletion: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 3fecec3f62cd2a01
By: train

- The resolver keeps a deletion: exit 0, passed
    (no output)
