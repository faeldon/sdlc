ACCEPT: PASS

## Attempt 1

Held: The docs name breaking: `set -e flat() { tr -s '[:space:]' ' ' < "$1"; } for doc in guide/process.md docs/REFERENCE.md; do grep -qF '| `breaking` |' "$doc" if grep -qF '| `major` |' "$doc"; then exit 1; fi test "$(flat "$doc" | grep -oF 'impact: major' | wc -l)" -eq 1 flat "$doc" | grep -qF 'An `impact: major` in history, from before `breaking`, is read as `breaking`' flat "$doc" | grep -qF '/sdlc:release X.0.0' done flat guide/process.md | grep -qF 'never added up from changes' flat docs/REFERENCE.md | grep -qF 'next_major' sed -n '/^## Next major release/,/^## Dropped/p' templates/direction.md | tr -s '[:space:]' ' ' | grep -qF "A major is a person's decision, never added up from the changes' impacts"` isn't read-only: `(` outside single quotes
Build: de05cc52e4f90f61
By: precheck

- held: The docs name breaking: `set -e flat() { tr -s '[:space:]' ' ' < "$1"; } for doc in guide/process.md docs/REFERENCE.md; do grep -qF '| `breaking` |' "$doc" if grep -qF '| `major` |' "$doc"; then exit 1; fi test "$(flat "$doc" | grep -oF 'impact: major' | wc -l)" -eq 1 flat "$doc" | grep -qF 'An `impact: major` in history, from before `breaking`, is read as `breaking`' flat "$doc" | grep -qF '/sdlc:release X.0.0' done flat guide/process.md | grep -qF 'never added up from changes' flat docs/REFERENCE.md | grep -qF 'next_major' sed -n '/^## Next major release/,/^## Dropped/p' templates/direction.md | tr -s '[:space:]' ' ' | grep -qF "A major is a person's decision, never added up from the changes' impacts"` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: de05cc52e4f90f61

- The docs name breaking: exit 0, passed
    (no output)
- No skill offers major: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: cc75ae07447f5c66
By: train

- The docs name breaking: exit 0, passed
    (no output)
- No skill offers major: exit 0, passed
    (no output)
